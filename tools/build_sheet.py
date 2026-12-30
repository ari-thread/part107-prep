#!/usr/bin/env python3
"""Build the printable study sheet, finish the SEO pages, and write the 404 page (Dec 30, 2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from seo_common import page, ROOT, ORIGIN, BEACON

def table(head, rows):
    h = "".join(f'<th scope="col">{c}</th>' for c in head)
    b = "".join("<tr>" + "".join((f'<th scope="row">{c}</th>' if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table class="keep-table"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

sheet = f"""
<div class="print-actions no-print"><button class="btn primary" type="button" onclick="window.print()">Print this sheet</button><span class="reviewed">Tip: choose “Save as PDF” in the print dialog to keep a copy.</span></div>
<div class="sheet-grid">
<section><h2>Operating limits (14 CFR 107.51)</h2>
{table(["Item", "Limit"], [
 ["Groundspeed", "No more than 87 knots (100 mph)"],
 ["Altitude", "400 ft AGL, or within 400 ft of a structure and no more than 400 ft above its top"],
 ["Flight visibility", "At least 3 statute miles from the control station"],
 ["Cloud clearance", "At least 500 ft below and 2,000 ft horizontally"],
 ["Small unmanned aircraft", "Less than 55 lb on takeoff, including everything on board or attached (107.3)"],
])}</section>
<section><h2>Pilot rules</h2>
{table(["Item", "Rule"], [
 ["Visual line of sight", "Unaided vision, except corrective lenses (107.31)"],
 ["Right of way", "Yield to all aircraft, airborne vehicles, and launch and reentry vehicles (107.37)"],
 ["Alcohol", "Not within 8 hours after drinking, while impaired, or at 0.04 BAC or more (107.27, 91.17)"],
 ["Safety event report", "Within 10 calendar days: serious injury, loss of consciousness, or property damage over $500 (107.9)"],
 ["Minimum age", "16 years (107.61)"],
 ["Retest after failing", "Wait 14 calendar days (107.71)"],
 ["Recency", "Initial test or recurrent training within the previous 24 calendar months (107.65)"],
])}</section>
<section><h2>Airspace on sectional charts</h2>
{table(["Chart symbol", "Meaning", "ATC authorization?"], [
 ["Solid blue lines", "Class B", "Yes"],
 ["Solid magenta lines", "Class C", "Yes"],
 ["Dashed blue lines", "Class D", "Yes"],
 ["Dashed magenta lines", "Class E surface area for an airport", "Yes"],
 ["Magenta vignette", "Class E from 700 ft AGL", "No, below 700 ft AGL"],
 ["Blue vignette", "Class E from 1,200 ft AGL", "No, below 1,200 ft AGL"],
 ["Blue hatched, R- or P-", "Restricted or prohibited area", "Permission from using or controlling agency (107.45)"],
 ["Magenta hatched", "Military operations area", "Use caution when active"],
])}
<p>Authorization rule: 14 CFR 107.41. In Class G, do not interfere with airport traffic patterns (107.43).</p></section>
<section><h2>Chart numbers</h2>
{table(["Chart item", "Meaning"], [
 ["Obstacle: bold number", "Elevation of the top, ft MSL"],
 ["Obstacle: number in parentheses", "Height of the structure, ft AGL"],
 ["UC next to an obstacle", "Under construction or not verified"],
 ["MEF, e.g. 3<sup>5</sup>", "Highest elevation in the 30-minute quadrant, 3,500 ft MSL"],
 ["Sectional scale", "1:500,000 (1 inch = 6.86 NM)"],
 ["Isogonic lines (broken magenta)", "Lines of equal magnetic variation"],
])}</section>
<section><h2>METAR and TAF codes</h2>
{table(["Code", "Meaning"], [
 ["121755Z", "12th day of the month, 17:55 UTC"],
 ["27010G18KT", "Wind from 270° true at 10 kt, gusting 18 kt"],
 ["1 1/2SM", "Visibility 1 1/2 statute miles"],
 ["-RA / RA / +RA", "Light / moderate / heavy rain"],
 ["BR / FG", "Mist / fog"],
 ["FEW / SCT", "Few / scattered; not a ceiling"],
 ["BKN / OVC / VV", "Broken / overcast / vertical visibility; ceilings"],
 ["BKN025", "Broken clouds at 2,500 ft AGL"],
 ["M03/M05", "Temperature −3°C, dew point −5°C"],
 ["A2992", "Altimeter 29.92 inHg"],
 ["FM131500 (TAF)", "Rapid change from the 13th at 15:00 UTC"],
 ["TEMPO (TAF)", "Temporary fluctuations"],
 ["PROB30 / PROB40 (TAF)", "30% / 40% probability"],
])}</section>
<section><h2>Night and civil twilight (107.29)</h2>
{table(["Item", "Rule"], [
 ["Night", "Remote PIC completed an initial knowledge test or training under 107.65 after April 6, 2021"],
 ["Anti-collision lighting", "Visible for at least 3 statute miles; may be dimmed but not turned off"],
 ["Civil twilight", "30 minutes before sunrise and 30 minutes after sunset, except Alaska; lighting required"],
])}</section>
<section><h2>Operations over people</h2>
{table(["Category", "Main requirement"], [
 ["Category 1", "0.55 lb or less throughout the operation; no exposed rotating parts that would lacerate skin (107.110)"],
 ["Category 2", "Injury no worse than 11 ft-lb of kinetic energy; declaration of compliance and label (107.115, 107.120)"],
 ["Category 3", "Injury no worse than 25 ft-lb; no open-air assemblies (107.125, 107.130)"],
 ["Category 4", "Airworthiness certificate under part 21; operate within approved limitations (107.140)"],
])}</section>
<section><h2>Loading and weather effects</h2>
{table(["Item", "Key point"], [
 ["Load factor", "Load on the structure divided by weight, in Gs; 2 Gs in a 60° level turn"],
 ["Stall speed", "Increases with the square root of the load factor"],
 ["Excess weight", "Reduced climb, higher stall speed, shorter range, reduced maneuverability"],
 ["High density altitude", "High elevation, low pressure, high temperature, high humidity; reduces performance"],
])}</section>
<section><h2>Hazardous attitudes</h2>
{table(["Attitude", "Antidote"], [
 ["Anti-authority", "Follow the rules. They are usually right."],
 ["Impulsivity", "Not so fast. Think first."],
 ["Invulnerability", "It could happen to me."],
 ["Macho", "Taking chances is foolish."],
 ["Resignation", "I'm not helpless. I can make a difference."],
])}</section>
<section><h2>Test format</h2>
{table(["Item", "UAG test"], [
 ["Questions", "60"],
 ["Time", "2.0 hours"],
 ["Passing score", "70"],
])}
<p>Source: FAA Airman Knowledge Testing Matrix.</p></section>
</div>
<p class="reviewed">Free to print and share for study, including in classes. Please link to {ORIGIN}/part-107-printable-study-sheet rather than re-uploading a copy, so readers get corrections. Rules checked against eCFR and FAA sources; always confirm current rules before flying.</p>
"""
html = page("part-107-printable-study-sheet", "Printable Part 107 Study Sheet (Free) | Part 107 Field Prep",
    "Free printable Part 107 study sheet: operating limits, pilot rules, airspace chart symbols, obstacle numbers, METAR and TAF codes, night rules, operations over people, load factor, and hazardous attitudes.",
    "Printable study sheet", "Printable Part 107 study sheet",
    "A free printable summary of the Part 107 facts most often tested: operating limits, airspace symbols on sectional charts, METAR and TAF codes, night rules, operations over people, loading, and hazardous attitudes. Print it or save it as a PDF.",
    sheet, extra_head="")
html = html.replace('<main class="guide" id="main" tabindex="-1">', '<main class="guide sheet" id="main" tabindex="-1">')
(ROOT / "part-107-printable-study-sheet.html").write_text(html)

notfound = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Part 107 Field Prep</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#101214">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/seo.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar"><div class="top-inner" style="padding-bottom:10px"><a class="brand" href="/"><span class="brand-mark">107</span><span>FIELD PREP</span></a></div></header>
<main class="guide" id="main" tabindex="-1">
<p class="kicker">404</p>
<h1>Page not found</h1>
<p class="lede">That address does not exist on this site. It may have been moved or mistyped. Try one of these pages:</p>
<ul>
<li><a href="/">Part 107 Field Prep practice app</a></li>
<li><a href="/part-107-practice-test">Free Part 107 practice test with answers</a></li>
<li><a href="/part-107-study-guide">Part 107 study guide</a></li>
<li><a href="/part-107-airspace-practice-questions">Part 107 airspace practice questions</a></li>
<li><a href="/metar-decoder">METAR and TAF decoder</a></li>
<li><a href="/part-107-printable-study-sheet">Printable Part 107 study sheet</a></li>
</ul>
</main>
<footer class="footer"><p>Independent study material. Not affiliated with or endorsed by the Federal Aviation Administration.</p></footer>
</body>
</html>
"""
(ROOT / "404.html").write_text(notfound)
print("sheet and 404 built")
