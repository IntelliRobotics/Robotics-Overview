"""Validate the rendered bilingual site at the actual GitHub Pages project prefix."""
from __future__ import annotations
from collections import Counter
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from build import Edition, PAGES, SITE, PUBLIC, rows

base = urlsplit(PUBLIC)
problems = []
parsed = {}
external = set()
count = 0


def check(condition, route, message):
    if not condition:
        problems.append(f"{route} · {message}")


def exists(parent, path):
    global count
    count += 1
    url = urlsplit(urljoin(PUBLIC+parent, path))
    if url.netloc != base.netloc:
        if url.scheme in ("https", "http"):
            external.add(path)
        else:
            check(False, parent, f"Unexpected scheme {path}")
        return
    if not url.path.startswith(base.path):
        check(False, parent, f"Escapes repository {path}")
        return
    target = unquote(url.path[len(base.path):])
    if not target or target.endswith("/"):
        target += "index.html"
    check((SITE/target).is_file(), parent, "Missing target "+path)
    if url.fragment:
        key=unquote(url.fragment)
        check(key in parsed.get(target, ()), parent, f"Missing #{key} in {target}")


def run():
    links = []
    for file in SITE.rglob("*.html"):
        route = file.relative_to(SITE).as_posix()
        text = file.read_text(encoding="utf-8")
        doc = BeautifulSoup(text, "html.parser")
        ids = Counter(el["id"] for el in doc.select("[id]"))
        parsed[route] = set(ids)
        check(len(doc.select("article h1")) == 1, route, "Expected one article title")
        check(all(n==1 for n in ids.values()),route,"Duplicate IDs "+str([k for k,n in ids.items() if n>1]))
        check(doc.find("html").get("lang")==("en" if route.startswith("en/") else "zh"),route,"Wrong language")
        check("zensical" in doc.select_one('meta[name="generator"]')["content"].lower(),route,"Missing Zensical")
        article=doc.find("article")
        check(not re.search(r"\[\[|\{\{|(?:TODO|FIXME|undefined)\b|{ #[\w-]+ }", article.get_text()),route,"Unrendered markup")
        check(not article.select("pre"),route,"Unexpected code block")
        if route.endswith("index.html"):
            other=route[3:] if route.startswith("en/") else "en/"+route
            correct=urljoin(PUBLIC, other[:-10])
            href=doc.select_one("#language")["href"]
            check(urljoin(PUBLIC+route,href)==correct, route, "Mismatched translation "+href)
            expected=urljoin(PUBLIC, route[:-10])
            check(doc.select_one('link[rel=canonical]')["href"]==expected, route,"Canonical mismatch")
            if any(k in route for k in ("learn/","systems/","more/")):
                check(len(article.select(".prompt-body"))==1,route,"Missing AI question")
                check(len(article.select("details.answer"))==1,route,"Missing self-check")
                check(len(article.select("h2"))>=3,route,"Missing sections")
                check(len(article.get_text(strip=True))>420,route,"Unusually short chapter")
                check(article.select(".term"),route,"No interactive concepts")
        for element in doc.select("[href], [src]"):
            for key in ("href","src"):
                if element.has_attr(key):
                    links.append((route,element[key]))
        for el in doc.select("img"):
            check(el.has_attr("alt"),route,"Image without an alternative")
    for page,href in links:
        exists(page,href)
    pairs = {}
    for lang in ["zh","en"]:
        prefix="en/" if lang=="en" else ""
        edition = Edition(lang)
        sitemap = ET.parse(SITE/prefix/"sitemap.xml").getroot()
        check(len(sitemap) == len(PAGES)+len(edition.pages), lang, "Incomplete sitemap")
        for entry in sitemap:
            canonical = entry[0].text
            exists("", canonical)
            route = canonical.removeprefix(PUBLIC+prefix)
            siblings = {node.get("hreflang"):node.get("href") for node in entry[1:]}
            check(siblings == {"zh-Hans":PUBLIC+route, "en":PUBLIC+"en/"+route, "x-default":PUBLIC+route},
                  canonical, "Incorrect language alternatives")
            for url in siblings.values():
                exists("", url)
        framework = ET.parse(SITE/prefix/"atlas/framework.svg").getroot()
        targets = [a.get("href") for a in framework.findall(".//{http://www.w3.org/2000/svg}a")]
        check(len(targets)==len(set(targets))==12, lang, "Expected 12 unique system links")
        for url in targets:
            check(url.startswith(PUBLIC+prefix+"systems/"), url, "Wrong edition of the linked system")
            exists("", url)
        index = json.loads((SITE/prefix/"atlas/search.json").read_text(encoding="utf-8"))
        for url,*_ in index:
            exists(prefix,url)
        indexed = {row[0] for row in index}
        for path in [*(f"map/#view-{n}" for n in range(1,6)), "systems/control/#further", "systems/planning/#further"]:
            check(path in indexed, prefix+path, "Missing search target in a collapsible section")
        for key,term in edition.terms.items():
            exists(prefix,term["link"])
            exists(prefix,"glossary/#"+key)
            check(all(term[k] for k in ["name","meaning","example","alt"]),key,"Incomplete concept")
        for lab in edition.labs:
            exists(prefix,"labs/#"+lab)
            check(any(row[0]=="labs/#"+lab for row in index),lab,"Missing experiment in search")
        for key,meta in edition.pages.items():
            path=prefix+meta["route"]+"index.html"
            # Stable ids allow article links to survive switching languages.
            anchors={s for s in parsed.get(path,[]) if not s.startswith("__")}
            if not prefix:
                pairs[key]=anchors
            else:
                check(pairs[key]==anchors,path,"Different heading IDs "+str(pairs[key]^anchors))
            if len(key)==1:
                last={"A":5,"B":5,"C":6,"D":5,"E":6,"F":5,"G":7,"H":6,"I":7,"J":8,"K":6,"L":6}[key]
                for n in range(1,last+1):
                    check(key+str(n) in anchors,path,"Missing source section "+key+str(n))
        check(len(edition.systems)==12,lang,"Incomplete map")
        check(len(edition.lessons)==7,lang,"Incomplete beginner course")
        check(len(edition.steps)==5,lang,"Incomplete feedback diagram")
        check(len(index)>100,lang,"Incomplete search index")
        check(len(edition.terms)>=100,lang,"Glossary lost terms")
        check(len(edition.labs)==10, lang, "Missing labs")
    check(len(parsed)==2*(len(PAGES)+len(list(rows("guide")))+1),"site","Check for stale or missing pages")
    print(f"{len(parsed)} HTML files · {count} links and targets · {len(external)} distinct external links")
    if problems:
        print("\n".join(problems[:60]))
        raise SystemExit(f"{len(problems)} check(s) failed")
    print("Bilingual links, glossary targets, figures, labs, chapter checks and search index passed.")


if __name__ == "__main__":
    run()
