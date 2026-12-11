"""Build The Fathom Line static site from markdown sources.

Usage: python3 build.py src docs
       BASE_PATH=/ python3 build.py src docs   (when using a custom domain)
"""
import html
import os
import pathlib
import re
import shutil
import sys

import markdown

SRC = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
SITE = "The Fathom Line"
TAGLINE = "Below the surface of maritime cybersecurity"


def parse(path):
    raw = path.read_text(encoding="utf8")
    head, body = raw.split("\n---\n", 1)
    meta = {}
    for line in head.splitlines():
        k, v = line.split(": ", 1)
        meta[k.strip()] = v.strip()
    meta["body"] = body
    return meta


def linkify(text):
    # Turn bare URLs into links, keeping trailing punctuation outside.
    def rep(m):
        url = m.group(0).rstrip(".,)")
        tail = m.group(0)[len(url):]
        return f'<a href="{url}">{html.escape(url)}</a>{tail}'
    return re.sub(r"https?://[^\s<]+", rep, text)


def render_body(md_text):
    if "\n## Sources\n" in md_text:
        main, sources = md_text.split("\n## Sources\n", 1)
    else:
        main, sources = md_text, ""
    out = markdown.markdown(main, extensions=["smarty"])
    if sources.strip():
        items = [s.strip() for s in sources.strip().split("\n\n") if s.strip()]
        lis = "\n".join(f"<li>{linkify(html.escape(i, quote=False))}</li>" for i in items)
        out += f'\n<section class="sources" aria-labelledby="sources"><h2 id="sources">Sources</h2>\n<ol>\n{lis}\n</ol></section>'
    return out


def page(title, root, content, description, current=""):
    nav_a = 'aria-current="page"' if current == "articles" else ""
    nav_b = 'aria-current="page"' if current == "about" else ""
    full_title = SITE if title == SITE else f"{title} | {SITE}"
    return f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="stylesheet" href="{root}assets/style.css">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="masthead">
  <div class="wrap masthead-inner">
    <a class="brand" href="{root}index.html">
      <span class="brand-name">The Fathom Line</span>
      <span class="brand-tag">{TAGLINE}</span>
    </a>
    <nav aria-label="Main">
      <a href="{root}index.html" {nav_a}>Articles</a>
      <a href="{root}about/index.html" {nav_b}>About</a>
    </nav>
  </div>
  <div class="soundings" aria-hidden="true"></div>
</header>
<main id="main" class="wrap">
{content}
</main>
<footer class="wrap footer">
  <p>Written in a personal capacity. Views are the author's own. <a href="{root}about/index.html#independence">Independence statement</a>.</p>
</footer>
</body>
</html>
"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in (SRC.parent / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)

    articles = sorted(
        (parse(p) for p in SRC.glob("[0-9]*.md")), key=lambda a: int(a["order"])
    )

    for i, a in enumerate(articles):
        prev_a = articles[i - 1] if i > 0 else None
        next_a = articles[i + 1] if i + 1 < len(articles) else None
        pager = '<nav class="pager" aria-label="More articles">'
        pager += (f'<a class="prev" href="../{prev_a["slug"]}/index.html"><span>Previous</span>{html.escape(prev_a["title"])}</a>'
                  if prev_a else "<span></span>")
        pager += (f'<a class="next" href="../{next_a["slug"]}/index.html"><span>Next</span>{html.escape(next_a["title"])}</a>'
                  if next_a else "<span></span>")
        pager += "</nav>"
        content = f"""<article class="article">
<p class="kicker">Article {a['order']}</p>
<h1>{html.escape(a['title'])}</h1>
<p class="standfirst">{html.escape(a['standfirst'])}</p>
<div class="prose">
{render_body(a['body'])}
</div>
</article>
{pager}"""
        d = OUT / "articles" / a["slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(
            page(a["title"], "../../", content, a["standfirst"], "articles"), encoding="utf8")

    cards = "\n".join(
        f"""<li class="card">
  <span class="card-num" aria-hidden="true">{int(a['order']):02d}</span>
  <div>
    <h2><a href="articles/{a['slug']}/index.html">{html.escape(a['title'])}</a></h2>
    <p>{html.escape(a['standfirst'])}</p>
  </div>
</li>""" for a in articles)
    home = f"""<section class="intro">
<p class="lede">Cyber security applied to maritime systems; AIS and satellite navigation, onboard networks, how boat owners get online, and the fraud that follows boats and berths.</p>
<p class="note">These five articles were first written for The Fathom Line on Substack in 2026 and are kept here as a small archive. Each one carries its sources.</p>
</section>
<ol class="cards" aria-label="Articles">
{cards}
</ol>"""
    (OUT / "index.html").write_text(
        page(SITE, "", home, f"{SITE}. {TAGLINE}.", "articles"), encoding="utf8")

    about = parse(SRC / "about.md")
    body = markdown.markdown(about["body"], extensions=["smarty"])
    body = body.replace("<h2>Independence</h2>", '<h2 id="independence">Independence</h2>')
    content = f"""<article class="article">
<h1>{about['title']}</h1>
<p class="standfirst">{html.escape(about['standfirst'])}</p>
<div class="prose">{body}</div>
</article>"""
    (OUT / "about").mkdir()
    (OUT / "about" / "index.html").write_text(
        page("About", "../", content, about["standfirst"], "about"), encoding="utf8")

    # The 404 page is served at any missing path, so it needs absolute links.
    # BASE_PATH is where the site lives: "/fathom_line/" on github.io, "/" on a custom domain.
    base = os.environ.get("BASE_PATH", "/fathom_line/")
    nf = f'<article class="article"><h1>Page not found</h1><p class="standfirst">That page is not here. <a href="{base}index.html">Return to the articles</a>.</p></article>'
    (OUT / "404.html").write_text(page("Page not found", base, nf, "Page not found"), encoding="utf8")
    (OUT / ".nojekyll").write_text("")


build()
print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))
