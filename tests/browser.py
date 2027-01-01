"""Run with Playwright and Chromium installed. No browser data or accounts are used."""
from __future__ import annotations
import argparse
import functools
import mimetypes
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from threading import Thread
from urllib.parse import urlsplit, urljoin

from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
SITE=ROOT/"site"
PREFIX="/Robotics-Overview/"
mimetypes.add_type("text/javascript",".js")
mimetypes.add_type("text/css",".css")


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def translate_path(self, path):
        if not path.startswith(PREFIX):
            return str(SITE/"outside-the-project")
        return super().translate_path("/"+path[len(PREFIX):])


def listen(page, errors):
    page.on("pageerror",lambda error:errors.add(f"{page.url} {error}"))
    page.on("response",lambda r:errors.add(f"{r.status} {r.url}") if r.status>=400 else None)
    page.set_default_timeout(25000)
    page.set_default_navigation_timeout(45000)


def interactions(browser, base, en, errors):
    root=base+("en/" if en else "")
    other=base+("" if en else "en/")
    context=browser.new_context(viewport={"width":1440,"height":920},permissions=["clipboard-read","clipboard-write"])
    p=context.new_page()
    listen(p,errors)
    loc=p.locator
    p.goto(root)
    assert loc("html").get_attribute("lang")==("en" if en else "zh")
    for key in ("sensor","controller","chassis","motor"):
        loc(".c-"+key+" a").click()
        assert loc("#term-box").is_visible()
        assert loc("#term-name").inner_text()==p.evaluate("k=>robotTerms[k].name",key)
        p.keyboard.press("Escape")
        assert not loc("#term-box").is_visible()
    loc(".c-sensor a").click()
    loc("[data-copy-term]").click()
    p.wait_for_function("document.querySelector('[data-copy-term]').classList.contains('copied')")
    assert loc("#term-name").inner_text() in p.evaluate("navigator.clipboard.readText()")
    loc("#term-more").click()
    assert p.url==root+"learn/sense/"
    loc(".crumbs a").click()
    assert p.url==root+"#start"
    loc('[data-lesson="01"]').click()
    loc(".answer summary").click()
    assert loc(".answer p").is_visible()
    loc("[data-copy]").click()
    p.wait_for_function("document.querySelector('[data-copy]').classList.contains('copied')")
    assert loc(".prompt-body").inner_text().strip()==p.evaluate("navigator.clipboard.readText()")
    loc("[data-mark]").click()
    assert loc("[data-mark]").get_attribute("aria-pressed")=="true"
    loc(".read-next a").last.click()
    assert p.url==root+"learn/sense/"
    p.goto(root+"learn/sense/#count")
    loc("#language").click()
    assert p.url==other+"learn/sense/#count"
    loc(".identity").click()
    assert loc("[data-finished]").inner_text()=="1"
    loc("[data-start]").click()
    assert p.url==other+"learn/sense/"
    p.goto(root)
    p.keyboard.press("/")
    assert loc("#finder").is_visible()
    loc("#finder input").fill("编码器" if en else "encoder")
    loc("#results a").first.wait_for()
    assert loc("#results a").first.get_attribute("href").endswith("glossary/#encoder")
    p.keyboard.press("Enter")
    p.wait_for_url(root+"glossary/#encoder")
    assert loc("#encoder").is_visible()
    loc("#term-filter").fill("encoder")
    assert loc("#encoder").is_visible()
    assert loc(".definition:visible").count()<10
    loc("#category").select_option("A")
    assert loc("#nothing").is_visible()
    loc("#term-filter").fill("")
    assert loc(".definition:visible").count()>=3
    loc("#category").select_option("")
    assert loc(".definition:visible").count()==102
    loc("#filter [data-term]").click()
    assert loc("#term-name").inner_text()==("Filtering" if en else "滤波")
    loc("#term-more").click()
    assert p.url==root+"systems/sensors/#F5"
    loc(".finder-open").click()
    loc("#finder input").fill("doorway" if en else "弯曲")
    loc("#results a[href*='systems/']").first.wait_for()
    p.keyboard.press("Escape")
    p.goto(root+"map/")
    # A search hit in a hidden panel must reveal it even on the same page.
    loc(".finder-open").click()
    loc("#finder input").fill(loc("#view-4 h3").text_content())
    loc("#results a[href$='map/#view-4']").click()
    loc("#view-4").wait_for()
    assert loc("[data-view='4']").get_attribute("aria-pressed")=="true"
    for n in (5,2,4,3,1):
        loc(f'[data-view="{n}"]').click()
        assert loc(f"#view-{n}").is_visible() and loc(".view:visible").count()==1
    loc('[data-view="3"]').click()
    loc("#language").click()
    assert p.url==other+"map/#view-3" and loc("#view-3").is_visible()
    loc(".system-grid a").first.click()
    assert p.url==other+"systems/tasks/"
    p.goto(root+"labs/")
    expectations={
        "stop":"6 cm","wheel":"90 cm","delay":"-7 cm","feedback":"98.438 cm","cycle":"10.8",
        "beam":"1 mm","gear":"0.9 N·m","power":"54 W","drift":"60°","clock":"5 ms"
    }
    for key,sample in expectations.items():
        lab=loc('#'+key)
        read=lab.locator(".readings")
        box=loc(".lab-chapter:has(#"+key+") .prompt")
        question=box.locator(".prompt-body")
        initial_question=question.inner_text()
        assert sample in initial_question or key in ("stop","clock"),(key,initial_question)
        assert sample in read.inner_text(),(key,read.inner_text())
        initial=read.inner_text()
        for knob in lab.locator("input").all():
            knob.press("End")
            assert "NaN" not in lab.inner_text() and "Infinity" not in lab.inner_text()
            high=question.inner_text()
            knob.press("Home")
            assert question.inner_text()!=high
            assert all(w not in text for text in (question.inner_text(),high) for w in ("@","undefined","NaN"))
        box.locator('[data-mode="practice"]').click()
        practice=question.inner_text()
        assert practice!=initial_question
        lab.locator("[data-reset]").click()
        assert read.inner_text()==initial
        assert question.inner_text()==practice
        box.locator('[data-mode="current"]').click()
        assert question.inner_text()==initial_question
    def adjust(key,value,n=0):
        lab=loc("#"+key)
        lab.locator("input").nth(n).evaluate("(el,val)=>{el.value=val;el.dispatchEvent(new Event('input'))}",value)
        return lab.locator(".readings").inner_text()
    for value in (97,98,100,102,103):
        label="On target" if en else "达标"
        adjust("stop",value)
        assert (loc("#stop .readings strong").inner_text()==label)==(98<=value<=102)
    assert "8 mm" in adjust("beam",20)
    assert "337.5 W" in adjust("power",150)
    assert "+13 cm" in adjust("delay",-2)
    assert "60°" in adjust("drift",100,1)
    assert "0 → 200 → 0" in adjust("feedback",200)
    assert "90 cm" in adjust("wheel",5)
    assert "120 rpm" in adjust("gear",5)
    assert "10.8" in adjust("cycle",5)
    assert "5 ms" in adjust("clock",14)
    box=loc(".lab-chapter:has(#power) .prompt")
    box.locator('[data-copy]').click()
    p.wait_for_function("document.querySelector('.lab-chapter:has(#power) [data-copy]').classList.contains('copied')")
    copied=p.evaluate("navigator.clipboard.readText()")
    assert copied==box.locator(".prompt-body").inner_text().strip() and "337.5 W" in copied
    loc("#power [data-term=internal]").click()
    assert loc("#term-name").inner_text()==("Internal resistance" if en else "内阻")
    p.keyboard.press('Escape')
    p.goto(root+"systems/control/")
    loc(".extra summary").click()
    assert "LQR" in loc(".extra").inner_text()
    p.goto(root+"systems/planning/")
    loc(".extra summary").click()
    assert "RRT" in loc(".extra").inner_text()
    loc(".finder-open").click()
    loc("#finder input").fill("LQR")
    loc("#results a[href$='systems/control/#further']").click()
    loc("details#further[open]").wait_for()
    assert "LQR" in loc("#further").inner_text()
    loc("#language").click()
    assert p.url==other+"systems/control/#further"
    loc("details#further[open]").wait_for()
    p.set_viewport_size({"width":390,"height":844})
    p.goto(root)
    loc(".hamburger").click()
    p.wait_for_function("document.querySelector('#__drawer').checked")
    loc(".md-sidebar--primary a[href$='map/']").first.click()
    assert p.url==root+"map/"
    p.goto(root+"learn/mission/")
    p.evaluate("""() => {
        Object.defineProperty(navigator,'clipboard',{value:undefined});
        document.execCommand=()=>false;
    }""")
    loc("[data-copy]").click()
    assert loc("[data-fallback]").is_visible()
    assert p.evaluate("getSelection().toString()")==loc(".prompt-body").text_content()
    context.close()
    print("Interaction checks passed",root,flush=True)


def layouts(browser,base,errors,full):
    p=browser.new_page()
    listen(p,errors)
    routes=sorted(str(f.parent.relative_to(SITE).as_posix()).strip(".") for f in SITE.rglob("index.html"))
    for w in ([320,390,768,1024,1280,1440] if full else [390,1280]):
        p.set_viewport_size({"width":w,"height":850})
        for path in routes:
            p.goto(urljoin(base,path+"/" if path else ""),wait_until="load")
            report=p.evaluate("""()=>{
              let issues=[],vw=document.documentElement.clientWidth;
              if (document.documentElement.scrollWidth > vw+1) issues.push('page overflow '+document.documentElement.scrollWidth+' > '+vw);
              const items=[...document.querySelectorAll('.hero-actions a, .step, .callout a, .md-typeset h1, .utilities, .routes a, .identity, .read-next a, .prompt, .lab-index, .switches, .definition, .source-link, .reading-list>div, .experiment, .gloss-filter, .md-typeset__table, .article-footer, .article-head, .diagram')];
              for (const e of items) {
                const b=e.getBoundingClientRect();
                if (b.width===0 || b.height===0 || e.closest('.md-typeset__scrollwrap')) continue;
                if (b.x < -1 || b.right > vw+1) issues.push('clipped '+e.className+' left=' +b.x.toFixed()+' right='+b.right.toFixed()+' / '+vw);
                if (e.scrollWidth-e.clientWidth>3 && e.matches('h1,.step,.prompt,.experiment,.gloss-filter,.read-next a')) issues.push('inner overflow '+e.className+' '+e.scrollWidth+'>'+e.clientWidth);
              }
              const right=document.querySelector('.routes')?.getBoundingClientRect(),left=document.querySelector('.identity').getBoundingClientRect(),tools=document.querySelector('.utilities').getBoundingClientRect();
              if(right.width && (left.right>right.left || right.right>tools.left)) issues.push('overlapping navigation');
              if([...document.images].some(im=>im.complete && !im.naturalWidth))issues.push('broken image');
              if(document.querySelectorAll('[data-lab]').length!==document.querySelectorAll('.readings').length)issues.push('missing instrument');
              for (const n of document.querySelectorAll('.lab-index b')) {
                if (n.clientHeight>parseFloat(getComputedStyle(n).lineHeight)+2) issues.push('wrap in lab number '+n.textContent);
              }
              return [...new Set(issues)]
            }""")
            if report: errors.add(f"{w}px {path or '/'} {report}")
        print("Layout checks", w,len(routes),flush=True)
    p.close()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--channel",default=os.environ.get("BROWSER_CHANNEL","chromium"))
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--url",help="Check published interactions only, URL with trailing slash")
    args=parser.parse_args()
    errors=set()
    if not args.url:
        server=ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Handler,directory=SITE))
        Thread(target=server.serve_forever,daemon=True).start()
    base=args.url or f"http://127.0.0.1:{server.server_port}"+PREFIX
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(headless=True,channel=args.channel)
            for en in (False,True):
                interactions(browser,base,en,errors)
            if not args.url:
                layouts(browser,base,errors,args.full)
            browser.close()
    finally:
        if not args.url: server.shutdown()
    if errors:
        print("\n".join(sorted(errors)[:80]))
        raise SystemExit(f"{len(errors)} browser issues")
    print("All browser checks passed.")


if __name__=="__main__":
    main()
