"""Shared layout for Part 107 Field Prep study pages (added Dec 30, 2026 SEO pass)."""
import html, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORIGIN = json.loads((ROOT / "site.config.json").read_text())["siteOrigin"].rstrip("/")
REVIEWED = "2026-12-30"
REVIEWED_TEXT = "December 30, 2026"

def esc(s):
    return html.escape(s, quote=True)

NAV = [("./part-107-practice-test.html", "Practice test"), ("./part-107-study-guide.html", "Study guide"),
       ("./part-107-airspace.html", "Airspace"), ("./metar-taf-decoder-guide.html", "METAR/TAF"), ("./index.html", "Study app")]

# Every indexable page, in sitemap order.
SITE_PAGES = [
    ("", "Part 107 Field Prep practice app"),
    ("part-107-practice-test", "Free Part 107 practice test with answers"),
    ("part-107-study-guide", "Part 107 study guide"),
    ("part-107-airspace", "Part 107 airspace and sectional charts"),
    ("part-107-airspace-practice-questions", "Part 107 airspace practice questions"),
    ("how-to-read-a-sectional-chart", "How to read a sectional chart for Part 107"),
    ("sectional-chart-latitude-longitude", "Latitude and longitude on a sectional chart"),
    ("metar-taf-decoder-guide", "METAR and TAF decoder guide"),
    ("metar-taf-practice-questions", "METAR and TAF practice questions"),
    ("metar-decoder", "METAR and TAF decoder tool"),
    ("part-107-weather-minimums", "Part 107 weather minimums"),
    ("part-107-density-altitude", "Density altitude for drone pilots"),
    ("density-altitude-calculator", "Density altitude calculator"),
    ("part-107-load-factor", "Load factor and small UAS loading"),
    ("part-107-night-operations", "Part 107 night operations"),
    ("remote-id-rules", "Remote ID rules for drone pilots"),
    ("part-107-recurrent-training", "Part 107 recurrent training"),
    ("part-107-printable-study-sheet", "Printable Part 107 study sheet"),
    ("sources", "About and sources"),
]

GROUPS = [
    ("Practice", ["part-107-practice-test", "part-107-airspace-practice-questions", "metar-taf-practice-questions"]),
    ("Airspace and charts", ["part-107-airspace", "how-to-read-a-sectional-chart", "sectional-chart-latitude-longitude"]),
    ("Weather", ["metar-taf-decoder-guide", "part-107-weather-minimums", "part-107-density-altitude"]),
    ("Rules and loading", ["part-107-study-guide", "part-107-night-operations", "part-107-load-factor", "remote-id-rules", "part-107-recurrent-training"]),
    ("Tools and reference", ["index", "metar-decoder", "density-altitude-calculator", "part-107-printable-study-sheet", "sources"]),
]
TITLES = dict(SITE_PAGES)
TITLES["index"] = "Part 107 Field Prep practice app"

def more_html(current):
    cols = []
    for name, slugs in GROUPS:
        items = "".join(
            (f'<li aria-current="page">{esc(TITLES[s])}</li>' if s == current else f'<li><a href="./{"" if s == "index" else s + ".html"}">{esc(TITLES[s])}</a></li>')
            for s in slugs)
        cols.append(f'<div><h3>{esc(name)}</h3><ul>{items}</ul></div>')
    return '<nav class="more-pages" aria-label="All Part 107 study pages"><h2>All Part 107 study pages</h2><div class="more-grid">' + "".join(cols) + "</div></nav>"

def faq_html(faqs):
    if not faqs:
        return ""
    return '<section class="faq"><h2>Frequently asked questions</h2>' + "".join(
        f"<details><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs) + "</section>"

_bank = None
def bank():
    global _bank
    if _bank is None:
        out = subprocess.run(["node", "-e", "console.log(JSON.stringify(require('./questions.js')))"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        _bank = {q["id"]: q for q in json.loads(out)}
    return _bank

def bank_q(qid):
    q = bank()[qid]
    if not q["free"]:
        raise SystemExit(f"{qid} is not a free question; refusing to publish it")
    return {"q": q["question"], "choices": q["choices"], "answer": q["answerIndex"], "why": q["explanation"], "cite": q["citation"], "bank": qid}

def quiz_html(items, heading, intro=""):
    blocks = []
    for i, it in enumerate(items, 1):
        name = f"qq{i}"
        opts = "".join(
            f'<li><label><input type="radio" name="{name}" value="{j}"> <span>{esc(c)}</span></label></li>'
            for j, c in enumerate(it["choices"]))
        letter = "ABCD"[it["answer"]]
        src = f' <span class="q-src">From the free practice set ({esc(it["bank"])}).</span>' if it.get("bank") else ""
        blocks.append(
            f'<div class="practice-q" data-answer="{it["answer"]}"><fieldset><legend><strong>{i}. {esc(it["q"])}</strong></legend>'
            f'<ol class="choices">{opts}</ol></fieldset>\n'
            f'<details><summary>Show answer</summary><p><b>Answer: {letter}. {esc(it["choices"][it["answer"]])}</b></p><p>{esc(it["why"])}</p>'
            f'<p class="citation">{esc(it["cite"])}{src}</p></details><p class="quiz-feedback" aria-live="polite"></p></div>')
    return (f'<section class="quiz"><h2>{esc(heading)}</h2>' + (f"<p>{intro}</p>" if intro else "") +
            '<p class="quiz-hint no-print">Pick an answer to check it right away, or open “Show answer” to read the explanation and its source.</p>\n' +
            "\n".join(blocks) + '<p class="quiz-score no-print" aria-live="polite"></p></section>')

BEACON = """  <!-- Cloudflare Web Analytics -->
  <script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "f214527b45974b1ab347b07a97c5fcac", "send": {"to": "https://608fieldprep.com/cdn-cgi/rum?"}}' crossorigin="anonymous"></script>
  <!-- End Cloudflare Web Analytics -->"""

def page(slug, title, desc, kicker, h1, lede, body, faqs=(), scripts=(), kind="Article", extra_head="", published=REVIEWED):
    url = ORIGIN + "/" + slug
    graph = [{
        "@type": kind, "headline": h1, "name": h1, "description": desc, "mainEntityOfPage": url, "url": url,
        "datePublished": published, "dateModified": REVIEWED, "inLanguage": "en",
        "author": {"@type": "Person", "name": "Ari", "url": ORIGIN + "/sources"},
        "publisher": {"@type": "Organization", "name": "Part 107 Field Prep", "url": ORIGIN + "/"},
        "isPartOf": {"@type": "WebSite", "name": "Part 107 Field Prep", "url": ORIGIN + "/"}}]
    if kind == "WebApplication":
        graph[0].update({"applicationCategory": "EducationalApplication", "operatingSystem": "Any",
                         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
        for k in ("headline", "author"):
            graph[0].pop(k, None)
        graph[0]["creator"] = {"@type": "Person", "name": "Ari", "url": ORIGIN + "/sources"}
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    script_tags = "".join(f'\n<script src="./{s}" defer></script>' for s in scripts)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#101214">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:site_name" content="Part 107 Field Prep">
<link rel="icon" href="./favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="./styles.css">
<link rel="stylesheet" href="./pt.css">
<link rel="stylesheet" href="./seo.css">
<script type="application/ld+json">
{ld}
</script>
{extra_head}<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar"><div class="top-inner" style="padding-bottom:10px"><a class="brand" href="./index.html"><span class="brand-mark">107</span><span>FIELD PREP</span></a><nav class="main-nav" aria-label="Part 107 pages">{nav}</nav></div></header>
<main class="guide" id="main" tabindex="-1">
<p class="kicker">{esc(kicker)}</p>
<h1>{esc(h1)}</h1>
<p class="reviewed">By <a href="./sources.html">Ari</a> · Reviewed against FAA and eCFR sources on <time datetime="{REVIEWED}">{REVIEWED_TEXT}</time></p>
<p class="lede">{lede}</p>
{body}
{faq_html(faqs)}
{more_html(slug)}
</main>
<footer class="footer"><p>Independent study material. Not affiliated with or endorsed by the Federal Aviation Administration. <a href="./sources.html">About and sources</a></p></footer>{script_tags}
<script>if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("./sw.js").catch(function () {{}});</script>
{BEACON}
</body>
</html>
"""
