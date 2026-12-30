import html, json

def esc(s):
    return html.escape(s, quote=True)

NAV = [("./part-107-practice-test.html", "Practice test"), ("./part-107-study-guide.html", "Study guide"),
       ("./part-107-airspace.html", "Airspace"), ("./metar-taf-decoder-guide.html", "METAR/TAF"), ("./index.html", "Study app")]

MORE = """<section><h2>More Part 107 study pages</h2><ul>
<li><a href="./index.html">Part 107 Field Prep practice app</a></li>
<li><a href="./part-107-practice-test.html">Free Part 107 practice test with answers</a></li>
<li><a href="./part-107-study-guide.html">Part 107 study guide</a></li>
<li><a href="./part-107-airspace.html">Part 107 airspace and sectional charts</a></li>
<li><a href="./metar-taf-decoder-guide.html">METAR and TAF decoder guide</a></li>
<li><a href="./remote-id-rules.html">Remote ID rules for drone pilots</a></li>
<li><a href="./part-107-recurrent-training.html">Part 107 recurrent training</a></li>
<li><a href="./sources.html">Sources</a></li>
</ul></section>"""

def faq_html(faqs):
    if not faqs:
        return ""
    return '<section class="faq"><h2>Frequently asked questions</h2>' + "".join(
        f"<details open><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs) + "</section>"

def strip_tags(s):
    import re
    return html.unescape(re.sub("<[^>]+>", "", s))

def page(slug, title, desc, kicker, h1, lede, body, faqs=()):
    url = "{{ORIGIN}}/" + slug
    graph = [{
        "@type": "Article", "headline": h1, "description": desc, "mainEntityOfPage": url, "url": url,
        "datePublished": "2026-12-29", "dateModified": "2026-12-29", "inLanguage": "en",
        "author": {"@type": "Organization", "name": "Part 107 Field Prep", "url": "{{ORIGIN}}/"},
        "publisher": {"@type": "Organization", "name": "Part 107 Field Prep", "url": "{{ORIGIN}}/"}}]
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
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
<script type="application/ld+json">
{ld}
</script>
<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">
</head>
<body>
<header class="topbar"><div class="top-inner" style="padding-bottom:10px"><a class="brand" href="./index.html"><span class="brand-mark">107</span><span>FIELD PREP</span></a><nav class="main-nav" aria-label="Part 107 pages">{nav}</nav></div></header>
<main class="guide">
<p class="kicker">{esc(kicker)}</p>
<h1>{esc(h1)}</h1>
<p class="lede">{lede}</p>
{body}
{faq_html(faqs)}
{MORE}
</main>
<footer class="footer"><p>Independent study material. Not affiliated with or endorsed by the Federal Aviation Administration.</p></footer>
  <!-- Cloudflare Web Analytics -->
  <script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "f214527b45974b1ab347b07a97c5fcac", "send": {{"to": "https://608fieldprep.com/cdn-cgi/rum?"}}}}' crossorigin="anonymous"></script>
  <!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
