#!/usr/bin/env python3
"""One-time improvements to existing pages (Dec 30, 2026): skip links, reviewed dates, FAQ JSON-LD removal,
page index, About/sources content, sitemap, llms.txt, service worker. Safe to re-run."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from seo_common import ROOT, ORIGIN, more_html, SITE_PAGES, REVIEWED, REVIEWED_TEXT

EXISTING = ["part-107-practice-test", "part-107-study-guide", "part-107-airspace", "metar-taf-decoder-guide",
            "remote-id-rules", "part-107-recurrent-training", "sources"]

def drop_faq(s):
    def fix(m):
        data = json.loads(m.group(1))
        if "@graph" in data:
            data["@graph"] = [n for n in data["@graph"] if n.get("@type") != "FAQPage"]
        elif data.get("@type") == "FAQPage":
            return ""
        return '<script type="application/ld+json">\n' + json.dumps(data, indent=1, ensure_ascii=False).replace("</", "<\/") + "\n</script>"
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)

REVIEWED_HTML = f'<p class="reviewed">By <a href="./sources.html">Ari</a> · Reviewed against FAA and eCFR sources on <time datetime="{REVIEWED}">{REVIEWED_TEXT}</time></p>'

for slug in EXISTING:
    f = ROOT / (slug + ".html")
    s = f.read_text()
    s = drop_faq(s)
    if 'href="./seo.css"' not in s:
        s = s.replace('<link rel="stylesheet" href="./pt.css">', '<link rel="stylesheet" href="./pt.css">\n<link rel="stylesheet" href="./seo.css">', 1)
    if 'class="skip"' not in s:
        s = s.replace("<body>\n", '<body>\n<a class="skip" href="#main">Skip to content</a>\n', 1)
    s = s.replace('<main class="guide">', '<main class="guide" id="main" tabindex="-1">', 1)
    if 'class="reviewed"' not in s:
        s = re.sub(r'(<h1>.*?</h1>\n)', r"\1" + REVIEWED_HTML + "\n", s, count=1, flags=re.S)
    # Replace the old flat "More" list with the grouped page index.
    s = re.sub(r'<section><h2>More Part 107 study pages</h2>.*?</section>', lambda m: more_html(slug), s, count=1, flags=re.S)
    s = s.replace('<footer class="footer"><p>Independent study material. Not affiliated with or endorsed by the Federal Aviation Administration.</p></footer>',
                  '<footer class="footer"><p>Independent study material. Not affiliated with or endorsed by the Federal Aviation Administration. <a href="./sources.html">About and sources</a></p></footer>')
    if "serviceWorker" not in s:
        s = s.replace('  <!-- Cloudflare Web Analytics -->', '<script>if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("./sw.js").catch(function () {});</script>\n  <!-- Cloudflare Web Analytics -->', 1)
    f.write_text(s)

# Contextual links from existing pages to the new pages.
LINKS = {
 "part-107-airspace": ('<section><h2>Frequently asked questions</h2>',
    '<section><h2>Practice and chart reading</h2><ul><li><a href="./part-107-airspace-practice-questions.html">Part 107 airspace practice questions</a> with explained answers</li><li><a href="./how-to-read-a-sectional-chart.html">How to read a sectional chart</a>: obstacle numbers, Maximum Elevation Figures, and terrain</li><li><a href="./sectional-chart-latitude-longitude.html">Latitude and longitude on a sectional chart</a></li></ul></section>\n'),
 "metar-taf-decoder-guide": ('<section><h2>Frequently asked questions</h2>',
    '<section><h2>Practice decoding</h2><ul><li><a href="./metar-decoder.html">METAR and TAF decoder tool</a>: paste a report and see each group explained</li><li><a href="./metar-taf-practice-questions.html">METAR and TAF practice questions</a></li><li><a href="./part-107-weather-minimums.html">Part 107 weather minimums</a>: 3 statute miles visibility and cloud clearance</li><li><a href="./part-107-density-altitude.html">Density altitude</a> and the <a href="./density-altitude-calculator.html">density altitude calculator</a></li></ul></section>\n'),
 "part-107-study-guide": ('<section><h2>Frequently asked questions</h2>',
    '<section><h2>More study pages and tools</h2><ul><li><a href="./part-107-night-operations.html">Part 107 night operations and civil twilight</a></li><li><a href="./part-107-load-factor.html">Load factor and small UAS loading</a></li><li><a href="./part-107-weather-minimums.html">Part 107 weather minimums</a></li><li><a href="./part-107-printable-study-sheet.html">Printable Part 107 study sheet</a></li></ul></section>\n'),
 "part-107-practice-test": ('<section><h2>Frequently asked questions</h2>',
    '<section><h2>Practice by topic</h2><ul><li><a href="./part-107-airspace-practice-questions.html">Part 107 airspace practice questions</a></li><li><a href="./metar-taf-practice-questions.html">METAR and TAF practice questions</a></li><li><a href="./how-to-read-a-sectional-chart.html">How to read a sectional chart</a></li><li><a href="./part-107-printable-study-sheet.html">Printable Part 107 study sheet</a></li></ul></section>\n'),
}
for slug, (marker, block) in LINKS.items():
    f = ROOT / (slug + ".html")
    s = f.read_text()
    if block not in s and marker in s:
        s = s.replace(marker, block + marker, 1)
    f.write_text(s)

# Titles and descriptions: keep accurate, add the terms people search.
META = {
 "sources": ("About and Sources | Part 107 Field Prep", "About Part 107 Field Prep, maintained by Ari: how the practice questions and study pages are written and checked, and the FAA and federal sources used."),
}
for slug, (title, desc) in META.items():
    f = ROOT / (slug + ".html")
    s = f.read_text()
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{title}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{desc}">', s, count=1)
    f.write_text(s)

# About and sources page.
f = ROOT / "sources.html"
s = f.read_text()
if "About this site" not in s:
    s = s.replace("<h1>Sources</h1>", "<h1>About Part 107 Field Prep and its sources</h1>", 1)
    about = """<section><h2>About this site</h2>
<p>Part 107 Field Prep is an independent study site for the FAA Part 107 Remote Pilot knowledge test (Unmanned Aircraft General – Small, UAG), maintained by Ari. It offers free practice questions with explanations, study guides, a printable study sheet, and free tools such as a METAR and TAF decoder and a density altitude calculator. An optional one-time Pro unlock adds the full question bank and timed practice exams.</p>
<p>All practice questions are original and written from the regulations and FAA study materials listed below. The FAA does not publish its knowledge test questions. Each explanation names the rule or FAA publication it is based on, so you can check it yourself. Pages show the date they were last reviewed against those sources.</p>
<p>This site is not affiliated with or endorsed by the FAA, and it does not issue certificates or schedule tests. Corrections are welcome at <a href="mailto:ari.thread1@gmail.com">ari.thread1@gmail.com</a>.</p></section>
"""
    s = s.replace('<p class="lede">', about + '<p class="lede">', 1) if '<section><h2>About this site' not in s else s
    # Move about above the lede? Keep order: h1, reviewed, lede, about. Fine.
    s = s.replace('<h2>More', '<h2>More', 1)
f.write_text(s)

# Index footer links and leftover wording from another site's template.
f = ROOT / "index.html"
s = f.read_text()
if "part-107-printable-study-sheet.html" not in s:
    s = s.replace('<a href="./sources.html">Sources</a>', '<a href="./part-107-airspace-practice-questions.html">Airspace practice questions</a>\n      <a href="./metar-decoder.html">METAR and TAF decoder</a>\n      <a href="./density-altitude-calculator.html">Density altitude calculator</a>\n      <a href="./part-107-printable-study-sheet.html">Printable study sheet</a>\n      <a href="./sources.html">About and sources</a>', 1)
f.write_text(s)
f = ROOT / "app.js"
s = f.read_text()
s = s.replace("Equipment standards, fittings, purity limits, sales rules, and recordkeeping on one printable reference.",
              "Operating limits, airspace chart symbols, METAR and TAF codes, night rules, and hazardous attitudes on one printable reference.")
f.write_text(s)

# Sitemap, llms.txt, service worker.
slugs = [s for s, _ in SITE_PAGES]
entries = "\n".join(f"  <url><loc>{ORIGIN}/{s}</loc><lastmod>{REVIEWED if s not in EXISTING or s == 'sources' else '2026-12-30'}</lastmod></url>" for s in slugs)
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + "\n</urlset>\n")

llms = ROOT / "llms.txt"
t = llms.read_text()
if "part-107-printable-study-sheet" not in t:
    add = "\n".join(f"- [{name}]({ORIGIN}/{s})" for s, name in SITE_PAGES if s and s not in EXISTING)
    t = t.replace("\n## For AI agents", add + "\n\n## For AI agents", 1)
    t = t.replace("- [Sources](", "- [About and sources](")
    llms.write_text(t)

sw = ROOT / "sw.js"
w = sw.read_text()
w = re.sub(r'const CACHE = "part107-v\d+";', 'const CACHE = "part107-v7";', w)
assets = ["./", "./index.html", "./styles.css", "./pt.css", "./seo.css", "./config.js", "./questions.js", "./reference.js", "./core.js", "./license.js",
          "./unlock.html", "./unlock.js", "./app.js", "./favicon.svg", "./manifest.webmanifest", "./quiz.js", "./metar-decoder.js", "./density-altitude.js", "./404.html"]
assets += [f"./{s}.html" for s in slugs if s]
w = re.sub(r"const ASSETS = \[.*?\];", "const ASSETS = [\n  " + ", ".join(json.dumps(a) for a in assets) + "\n];", w, flags=re.S)
sw.write_text(w)
print("existing pages updated")
