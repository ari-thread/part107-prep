#!/usr/bin/env python3
"""Build tool pages, the printable study sheet, the embed page, and the 404 page (Dec 30, 2026)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from seo_common import page, ROOT, ORIGIN, more_html, BEACON, REVIEWED, REVIEWED_TEXT

SAMPLES = [
    ("METAR with gusts and snow", "METAR KXYZ 081553Z 31014G25KT 6SM -SN BR SCT020 BKN035 OVC060 M02/M06 A3005"),
    ("METAR with low visibility", "METAR KABC 121755Z 00000KT 1 1/2SM RA BR VV003 18/17 A2992"),
    ("TAF with FM and TEMPO", "TAF KXYZ 081730Z 0818/0918 24010KT P6SM SCT040 FM090200 27015G25KT 4SM -RA BR BKN025 TEMPO 0904/0908 2SM RA BR OVC012 FM091200 30010KT P6SM SCT030"),
]

def decoder_widget(embed=False):
    btns = "".join(f'<button type="button" data-sample="{s}">{label}</button>' for label, s in SAMPLES)
    return f"""<div class="tool">
<label for="metar-input">Paste a METAR or TAF</label>
<textarea id="metar-input" spellcheck="false" autocomplete="off" placeholder="METAR KXYZ 081553Z 31014G25KT 6SM -SN BR SCT020 BKN035 OVC060 M02/M06 A3005">{SAMPLES[0][1]}</textarea>
<div class="samples" aria-label="Example reports">{btns}<button type="button" id="metar-clear">Clear</button></div>
<div class="decode-out" id="decode-out" aria-live="polite"></div>
<noscript><p>The decoder needs JavaScript. The <a href="/metar-taf-decoder-guide">METAR and TAF decoder guide</a> explains every group with tables.</p></noscript>
</div>"""

EMBED = f'<iframe src="{ORIGIN}/embed/metar-decoder" width="100%" height="640" style="border:1px solid #ccc;border-radius:4px" title="METAR and TAF decoder" loading="lazy"></iframe>\n<p><a href="{ORIGIN}/metar-decoder">METAR and TAF decoder</a> by Part 107 Field Prep</p>'

decoder_body = f"""
<section>{decoder_widget()}
<p class="reviewed">Decoding runs in your browser. Nothing you paste is sent to a server. Remarks (after RMK) are shown but not decoded, and unusual groups are marked as not recognized.</p></section>

<section><h2>How to use the decoder</h2>
<ol>
<li>Copy a METAR or TAF from an official source such as <a href="https://aviationweather.gov/" rel="noopener noreferrer" target="_blank">aviationweather.gov</a>.</li>
<li>Paste it into the box. Each group is listed with its meaning in the order it appears.</li>
<li>For a METAR, the note above the table compares the reported visibility and ceiling with the Part 107 limits: at least 3 statute miles of flight visibility, and at least 500 ft below clouds (14 CFR 107.51(c) and (d)).</li>
<li>For a TAF, change groups such as FM, TEMPO, BECMG, and PROB30 start a new section so you can see which conditions belong to which period.</li>
</ol>
<p>Learn the codes in the <a href="/metar-taf-decoder-guide">METAR and TAF decoder guide</a>, then test yourself with <a href="./metar-taf-practice-questions.html">METAR and TAF practice questions</a>.</p></section>

<section><h2>For instructors: embed this decoder</h2>
<p>Teachers and trainers may embed the decoder on their own pages for free. Copy this code:</p>
<div class="tool embed-box"><label for="embed-code">Embed code</label><textarea id="embed-code" readonly>{EMBED.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")}</textarea></div>
<p>The embedded version shows only the decoder and a link back to this page. Please keep the link.</p></section>
"""
(ROOT / "metar-decoder.html").write_text(page(
    "metar-decoder", "METAR and TAF Decoder: Free Tool for Drone Pilots | Part 107 Field Prep",
    "Free METAR and TAF decoder: paste an aviation weather report or forecast and see each group explained, with a note on Part 107 visibility and cloud clearance. Embeddable for instructors.",
    "Free tool", "METAR and TAF decoder",
    "Paste a METAR or TAF and this free decoder explains each group in plain language: time, wind and gusts, visibility, weather, clouds and ceilings, temperature and dew point, and altimeter setting. For METARs it also compares visibility and ceiling with the Part 107 weather minimums.",
    decoder_body, scripts=["metar-decoder.js"], kind="WebApplication"))

# Embed page (noindex)
embed_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>METAR and TAF Decoder | Part 107 Field Prep</title>
<meta name="robots" content="noindex, follow">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../styles.css">
<link rel="stylesheet" href="../seo.css">
<link rel="canonical" href="{ORIGIN}/metar-decoder">
</head>
<body class="embed">
<main>
<h1 style="font-size:1.2rem">METAR and TAF decoder</h1>
{decoder_widget(True)}
<p class="embed-credit"><a href="{ORIGIN}/metar-decoder" target="_blank" rel="noopener">METAR and TAF decoder</a> by Part 107 Field Prep · <a href="{ORIGIN}/metar-taf-decoder-guide" target="_blank" rel="noopener">Decoding guide</a></p>
</main>
<script src="../metar-decoder.js" defer></script>
</body>
</html>
"""
(ROOT / "embed").mkdir(exist_ok=True)
(ROOT / "embed" / "metar-decoder.html").write_text(embed_html)

DA_EMBED = f'<iframe src="{ORIGIN}/embed/density-altitude-calculator" width="100%" height="560" style="border:1px solid #ccc;border-radius:4px" title="Density altitude calculator" loading="lazy"></iframe>\n<p><a href="{ORIGIN}/density-altitude-calculator">Density altitude calculator</a> by Part 107 Field Prep</p>'

def da_widget():
    return """<form class="tool" id="da-form">
<div class="tool-grid cols-3">
<div><label for="da-elev">Field elevation (ft MSL)</label><input type="number" id="da-elev" value="2000" step="1" inputmode="decimal"></div>
<div><label for="da-altim">Altimeter setting (inHg)</label><input type="number" id="da-altim" value="29.82" step="0.01" inputmode="decimal"></div>
<div><label for="da-temp">Temperature</label><div style="display:flex;gap:6px"><input type="number" id="da-temp" value="30" step="0.1" inputmode="decimal"><select id="da-unit" aria-label="Temperature unit"><option value="C">°C</option><option value="F">°F</option></select></div></div>
</div>
<div class="decode-out" id="da-out" aria-live="polite"></div>
<noscript><p>The calculator needs JavaScript. The formula is explained below.</p></noscript>
</form>"""

da_body = f"""
<section>{da_widget()}</section>
<section><h2>How density altitude is calculated</h2>
<ol>
<li><strong>Pressure altitude</strong> = field elevation + (29.92 − altimeter setting) × 1,000. Pressure changes the indicated altitude by about 1,000 ft per inch of mercury.</li>
<li><strong>Standard temperature</strong> at that pressure altitude = 15°C − 2°C × (pressure altitude ÷ 1,000). The standard temperature lapse rate is approximately 2°C per 1,000 ft.</li>
<li><strong>Density altitude</strong> ≈ pressure altitude + 120 × (outside temperature − standard temperature).</li>
</ol>
<div class="example"><p><strong>Worked example.</strong> Elevation 2,000 ft, altimeter 29.82 inHg, temperature 30°C.</p>
<p>Pressure altitude = 2,000 + (29.92 − 29.82) × 1,000 = 2,100 ft. Standard temperature = 15 − 2 × 2.1 = 10.8°C. Density altitude ≈ 2,100 + 120 × (30 − 10.8) = 4,404 ft.</p></div>
<p>This is a common approximation that does not account for humidity, which also raises density altitude. Use it for planning and study, and follow the aircraft manufacturer's limits. Read more in <a href="./part-107-density-altitude.html">density altitude and drone performance</a>.</p></section>
<section><h2>For instructors: embed this calculator</h2>
<p>Teachers and trainers may embed the calculator on their own pages for free. Copy this code:</p>
<div class="tool embed-box"><label for="embed-code">Embed code</label><textarea id="embed-code" readonly>{DA_EMBED.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")}</textarea></div>
</section>
"""
(ROOT / "density-altitude-calculator.html").write_text(page(
    "density-altitude-calculator", "Density Altitude Calculator for Drone Pilots | Part 107 Field Prep",
    "Free density altitude calculator: enter field elevation, altimeter setting, and temperature to estimate pressure altitude and density altitude, with the formula and a worked example.",
    "Free tool", "Density altitude calculator",
    "Enter the field elevation, the altimeter setting, and the temperature to estimate pressure altitude and density altitude. High density altitude means thinner air and reduced aircraft performance. The calculator uses the standard approximation and does not include humidity.",
    da_body, scripts=["density-altitude.js"], kind="WebApplication"))

da_embed_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Density Altitude Calculator | Part 107 Field Prep</title>
<meta name="robots" content="noindex, follow">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../styles.css">
<link rel="stylesheet" href="../seo.css">
<link rel="canonical" href="{ORIGIN}/density-altitude-calculator">
</head>
<body class="embed">
<main>
<h1 style="font-size:1.2rem">Density altitude calculator</h1>
{da_widget()}
<p class="embed-credit">Approximation without humidity. <a href="{ORIGIN}/density-altitude-calculator" target="_blank" rel="noopener">Density altitude calculator</a> by Part 107 Field Prep</p>
</main>
<script src="../density-altitude.js" defer></script>
</body>
</html>
"""
(ROOT / "embed" / "density-altitude-calculator.html").write_text(da_embed_html)
print("tools built")
