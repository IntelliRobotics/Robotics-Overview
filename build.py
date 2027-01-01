"""Render the two editions with the same chapter identifiers and Zensical UI."""
from __future__ import annotations

import argparse
import csv
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
STAGE = ROOT / ".stage"
CONTENT = ROOT / "content"
TEMPLATES = Environment(loader=FileSystemLoader("components"), autoescape=True,
                        trim_blocks=True, lstrip_blocks=True, undefined=StrictUndefined)
SITE = ROOT / "site"
PUBLIC = "https://intellirobotics.github.io/Robotics-Overview/"
REPO = "https://github.com/IntelliRobotics/Robotics-Overview"
PAGES = {
    "": ("机器人是怎么动起来的？", "How does a robot move?",
         "从一辆小车出发，用七节入门课和可交互的学科地图，读懂机器人。",
         "Start with one rover. See how a robot works in seven short lessons and an interactive map."),
    "map": ("学科地图", "Subject map", "跟着一次停车，理清十二个系统怎样配合。", "Trace one stop through twelve connected systems."),
    "labs": ("互动实验", "Interactive lab", "改变一个条件，看看结果为什么跟着变。", "Change one condition and see how it affects the outcome."),
    "glossary": ("概念词典", "Glossary", "用中文或英文查词，配合实例回到正文。", "Look up a word in either language and read it in context."),
    "resources": ("拓展阅读", "Further reading", "不同的机器人、大学课程、战队训练和十套教学资料。", "Robot designs, university courses, team training and ten reading guides."),
}


def rows(name):
    with (CONTENT / f"{name}.tsv").open(encoding="utf-8-sig") as f:
        for r in csv.reader(f, delimiter="|", quoting=csv.QUOTE_NONE):
            if r and not r[0].startswith("#"):
                yield [s.strip() for s in r]


def write(dest, text):
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8", newline="\n")


def pack(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def icon(key, size=20):
    """Inline the same Lucide symbols as the Zensical theme."""
    import zensical_ui
    path = Path(zensical_ui.__file__).parent / "templates" / ".icons" / "lucide" / f"{key}.svg"
    svg = path.read_text(encoding="utf-8").strip()
    svg = re.sub(r'\s(?:width|height)="[^"]+"', "", svg)
    return Markup(svg.replace("<svg ", f'<svg aria-hidden="true" width="{size}" height="{size}" '))


class Edition:
    def __init__(self, lang):
        self.lang = lang
        self.en = lang == "en"
        self.docs = STAGE / lang
        self.target = STAGE / "en-site" if self.en else SITE
        self.config = "zensical.en.toml" if self.en else "zensical.toml"
        i = int(self.en)
        self.pages = {}
        for r in rows("guide"):
            assert len(r) == 10, r
            key, route = r[:2]
            self.pages[key] = dict(key=key, route=route + "/", short=r[2+i],
                                   title=r[4+i], desc=r[6+i], source=r[8], related=r[9].split())
        self.lessons = [d for k, d in self.pages.items() if k.isdigit()]
        self.systems = [d for k, d in self.pages.items() if len(k) == 1]
        self.steps = [dict(key=r[0], label=r[1+i], question=r[3+i], answer=r[5+i])
                      for r in rows("steps")]
        self.terms = {}
        for r in rows("terms"):
            assert len(r) == 8 and r[0] not in self.terms, r
            page, _, anchor = r[1].partition("#")
            self.terms[r[0]] = dict(name=r[2+i], alt=r[3-i], meaning=r[4+i], example=r[6+i],
                                   group=page, link=self.pages[page]["route"] + ("#" + anchor if anchor else ""))
        self.labs = {}
        for r in rows("labs"):
            assert len(r) == 12, r
            self.labs[r[0]] = dict(key=r[0], source=r[1], title=r[2+i], intro=r[4+i],
                                  note=r[6+i], prompt=r[8+i], current=r[10+i])
        self.sources = {}
        for r in rows("reading"):
            assert len(r) == 7, r
            self.sources[r[0]] = dict(key=r[0], group=r[1].split(), url=r[2], name=r[3+i], task=r[5+i])
        self.base = "./"

    def tr(self, zh, en):
        return en if self.en else zh

    def render(self, name, **data):
        return TEMPLATES.get_template(name+".html").render(
            en=self.en, tr=self.tr, base=self.base, pages=self.pages, lessons=self.lessons,
            systems=self.systems, steps=self.steps, terms=self.terms, labs=self.labs,
            sources=self.sources, rows=rows, icon=icon, lab_text=self.lab_text, **data).strip()

    def lab_text(self, text):
        # The source is plain text. Only the known [[concept]] markers become links.
        def linked(match):
            key = match.group(1)
            label = self.terms[key]["name"]
            if self.en:
                label = label.lower()
            return self.term_link(key, label)
        return Markup(re.sub(r"\[\[([a-z0-9-]+)\]\]", linked, html.escape(text)))

    def term(self, match):
        return self.term_link(*match.groups())

    def term_link(self, key, text):
        term = self.terms[key]
        label = html.escape(text or term["name"])
        return (f'<a class="term" href="{self.base}glossary/#{key}" data-term="{key}" '
                f'aria-haspopup="dialog">{label}</a>')

    def block(self, match):
        kind, key = match.groups()
        if kind == "lab":
            return self.render("experiment", lab=self.labs[key], standalone=False)
        if kind == "diagram":
            return self.render("diagrams", diagram=key)
        if kind == "flow":
            return self.render("loop", current=key)
        raise ValueError(match.group(0))

    def write_page(self, route, title, desc, section, body):
        slug = route.rstrip("/") or "index"
        meta = dict(title=title, description=desc, section=section)
        front = "\n".join(f"{k}: {pack(v)}" for k, v in meta.items())
        write(self.docs / f"{slug}.md", f"---\n{front}\n---\n\n{body}\n")

    def article(self, key, item):
        section = "learn" if key.isdigit() else "map" if len(key)==1 else "resources"
        source = (CONTENT / self.lang / f"{key}.md").read_text(encoding="utf-8").strip()
        main, check = source.split("\n---\n")
        fields = [s.strip() for s in check.split("\n") if s.strip()]
        if len(fields) != 3:
            raise ValueError(f"{key}: expected question, answer and AI prompt")
        q, answer, prompt = fields
        main = re.sub(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]", self.term, main)
        main = re.sub(r"\{\{(\w+):([\w-]+)\}\}", self.block, main)
        order = list(self.pages)
        idx = order.index(key)
        prev = self.pages[order[idx-1]] if idx else None
        next_ = self.pages[order[idx+1]] if idx+1 < len(order) else None
        before = self.render("article-start", item=item, kind=section)
        after = self.render("article-end", item=item, q=q, answer=answer, prompt=prompt,
                            previous=prev, following=next_, kind=section)
        self.write_page(item["route"], item["title"], item["desc"], section,
                        f"{before}\n\n{main}\n\n{after}")

    def prepare(self):
        self.docs.mkdir(parents=True, exist_ok=True)
        shutil.copytree(ROOT / "assets", self.docs / "atlas", dirs_exist_ok=True)
        write(self.docs / "atlas" / "terms.js", "window.robotTerms="+pack(self.terms)+";\n")
        drawings = [(ROOT / "assets" / f"step-{n}.svg").read_text(encoding="utf-8")
                     .replace("<svg ", '<svg x="60" y="10" width="84" height="68" ', 1)
                    for n in range(1, 6)]
        write(self.docs / "atlas/framework.svg", self.render("framework", drawings=drawings))
        i = int(self.en)
        for route, titles in PAGES.items():
            self.base = "" if route else "./"  # Zensical resolves these from the Markdown file, not the HTML folder.
            name = route or "home"
            body = self.render(name, title=titles[i], desc=titles[2+i])
            self.write_page(route, titles[i], titles[2+i], name, body)
        for key, item in self.pages.items():
            self.base = "../" * (item["route"].count("/") - 1)
            self.article(key, item)

    def build(self):
        self.prepare()
        subprocess.run([sys.executable, "-m", "zensical", "build", "--clean", "--strict",
                        "--config-file", self.config], check=True)
        # Index rendered prose. The small, local index supports literal CJK substrings.
        index = []
        routes = [s+"/" if s else "" for s in PAGES] + [p["route"] for p in self.pages.values()]
        for route in routes:
            path = self.target / route / "index.html"
            soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
            article = soup.select_one("article")
            assert article and len(article.select("h1")) == 1, route
            title = soup.select_one("title").get_text().split(" - ")[0].strip()
            if not route:
                title = PAGES[""][int(self.en)]
            desc = soup.select_one('meta[name="description"]')["content"]
            index.append([route, title, desc, ""])
            if route == "glossary/":
                continue
            # Preview cards duplicate titles and descriptions on the destination pages.
            for el in article.select(".prompt, .read-next, .book-loop, svg, .article-footer, .chapter-list, .two-more, .system-grid"):
                el.decompose()
            anchor, heading, chunk = "", "", []
            def finish():
                if chunk or heading:
                    index.append([route + ("#" + anchor if anchor else ""), title,
                                  " ".join(chunk), heading])
            for el in article.select("h2, h3, p, tr, li, summary"):
                if el.name in ["h2","h3"] or (el.name == "summary" and el.parent.has_attr("id")):
                    finish()
                    parent = el.find_parent(["div", "section", "details"], id=True)
                    anchor = el.get("id") or (parent.get("id") if parent else "") or ""
                    if anchor.startswith("__"):
                        anchor = ""
                    heading, chunk = el.get_text(" ",strip=True), []
                elif not el.find(["p","li","h2","h3"]):
                    chunk.append(el.get_text(" ",strip=True))
            finish()
        write(self.target / "atlas/search.json", pack(index))
        print(f"{self.lang}: {len(routes)} pages / {len(self.terms)} terms / {len(self.labs)} experiments")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", action="store_true", help="Stage Markdown for zensical serve")
    args = parser.parse_args()
    for lang in ("zh", "en"):
        edition = Edition(lang)
        if args.prepare:
            edition.prepare()
        else:
            edition.build()
    if not args.prepare:
        shutil.copytree(STAGE / "en-site", SITE / "en", dirs_exist_ok=True)
        write(SITE / ".nojekyll", "")
        write(SITE / "robots.txt", f"User-agent: *\nAllow: /\nSitemap: {PUBLIC}sitemap.xml\nSitemap: {PUBLIC}en/sitemap.xml\n")


if __name__ == "__main__":
    main()
