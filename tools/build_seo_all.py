#!/usr/bin/env python3
"""Build the study pages added on Dec 30, 2026. Run from the repo root: python3 tools/build_seo_pages.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from seo_common import page, quiz_html, bank_q, esc, ROOT

def Q(q, choices, answer, why, cite):
    return {"q": q, "choices": choices, "answer": answer, "why": why, "cite": cite}

def table(head, rows, caption=None):
    h = "".join(f"<th scope=\"col\">{c}</th>" for c in head)
    b = "".join("<tr>" + "".join((f"<th scope=\"row\">{c}</th>" if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    cap = f"<caption>{caption}</caption>" if caption else ""
    return f'<div class="table-wrap"><table class="keep-table">{cap}<thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

PAGES = {}

# ---------------------------------------------------------------- 1. Airspace practice questions
airspace_qs = [
    bank_q("AIR-001"), bank_q("AIR-002"), bank_q("AIR-008"), bank_q("AIR-012"), bank_q("AIR-026"), bank_q("REG-033"),
    Q("You plan to fly at 300 ft AGL over a field that lies inside the magenta shaded band (vignette) around an airport, but outside any dashed magenta lines. What airspace are you in, and do you need ATC authorization?",
      ["Class E from the surface; authorization required", "Class G, because Class E begins at 700 ft AGL there; no authorization required", "Class D; authorization required", "Class B; authorization required"],
      1, "A magenta vignette marks where Class E airspace begins at 700 ft AGL. Below 700 ft AGL the airspace is Class G, and Class G does not require ATC authorization under 107.41. You must still avoid interfering with airport traffic.",
      "14 CFR 107.41, 107.43; FAA Remote Pilot Study Guide, ch. 2"),
    Q("On a sectional chart, an airport is surrounded by a dashed blue line, and a dashed blue box next to it reads [32]. What does the [32] mean?",
      ["The airport elevation is 3,200 ft MSL", "The floor of Class D airspace is 3,200 ft MSL", "The ceiling of the Class D airspace is 3,200 ft MSL", "The ceiling of Class D airspace is 3,200 ft AGL"],
      2, "A dashed blue line marks Class D airspace, and the number in the dashed blue box is the ceiling of that Class D airspace in hundreds of feet MSL. [32] means 3,200 ft MSL.",
      "FAA Remote Pilot Study Guide, ch. 2; FAA Chart Users' Guide"),
    Q("A remote pilot wants to fly inside a restricted area shown as R-2501 on the sectional chart. What is required?",
      ["Nothing, because restricted areas are only for military aircraft", "Permission from the using or controlling agency", "Only a LAANC authorization", "A Remote ID broadcast module"],
      1, "No person may operate a small unmanned aircraft in a prohibited or restricted area unless that person has permission from the using or controlling agency, as appropriate.",
      "14 CFR 107.45"),
    Q("Which chart symbol marks Class C airspace?",
      ["Solid blue lines", "Dashed blue lines", "Solid magenta lines", "Dashed magenta lines"],
      2, "Class C airspace is shown with solid magenta lines. Solid blue lines mark Class B, dashed blue lines mark Class D, and dashed magenta lines mark a Class E surface area designated for an airport.",
      "FAA Remote Pilot Study Guide, ch. 2"),
]
PAGES["part-107-airspace-practice-questions"] = dict(
    title="Part 107 Airspace Practice Questions with Answers | Part 107 Field Prep",
    desc="Free Part 107 airspace practice questions with explained answers: controlled airspace, Class B, C, D, E and G chart symbols, restricted areas, and when ATC authorization is needed.",
    kicker="Part 107 airspace practice", h1="Part 107 airspace practice questions",
    lede="These free Part 107 airspace practice questions cover the airspace facts the Remote Pilot (UAG) test asks about most: which airspace needs ATC authorization, what each chart line and shading means, and how to decide from a location and altitude. Pick an answer to check it, then read the explanation and the rule it comes from.",
    body=f"""
<section><h2>What airspace questions test</h2>
<p>Airspace questions on the Part 107 test usually ask one of three things: whether a flight needs prior ATC authorization, what a chart symbol means, or what kind of airspace is found at a given place and altitude. The rule behind most of them is short. Under <a href="https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-B/section-107.41" rel="noopener noreferrer" target="_blank">14 CFR 107.41</a>, a small unmanned aircraft may not be flown in Class B, Class C, or Class D airspace, or within the lateral boundaries of the surface area of Class E airspace designated for an airport, without prior authorization from ATC.</p>
{table(["If the chart shows…", "Airspace", "ATC authorization needed?"], [
 ["Solid blue lines", "Class B", "Yes"],
 ["Solid magenta lines", "Class C", "Yes"],
 ["Dashed blue lines", "Class D", "Yes"],
 ["Dashed magenta lines", "Class E surface area for an airport", "Yes, within its lateral boundaries"],
 ["Magenta vignette (shading)", "Class E begins at 700 ft AGL; Class G below", "No, when flying below 700 ft AGL"],
 ["Blue vignette (shading)", "Class E begins at 1,200 ft AGL; Class G below", "No, when flying below 1,200 ft AGL"],
 ["No boundary or shading", "Class G", "No"],
])}
<p>For the full explanation of each class, special use airspace, and LAANC, see the <a href="./part-107-airspace.html">Part 107 airspace guide</a>.</p></section>

<section><h2>Worked examples</h2>
<div class="example"><p><strong>Example 1.</strong> A launch site is inside a dashed magenta line around an airport. The planned altitude is 150 ft AGL.</p>
<p><em>Answer:</em> A dashed magenta line marks Class E airspace that starts at the surface and is designated for an airport. The rule applies within the lateral boundaries of that surface area, at any altitude, so prior ATC authorization is required.</p></div>
<div class="example"><p><strong>Example 2.</strong> A launch site is under a blue vignette, outside any surface area lines. The planned altitude is 400 ft AGL.</p>
<p><em>Answer:</em> A blue vignette means Class E begins at 1,200 ft AGL. At 400 ft AGL the aircraft is in Class G, so no ATC authorization is needed.</p></div>
<div class="example"><p><strong>Example 3.</strong> A site is in Class G airspace, 1 NM from a small non-towered airport.</p>
<p><em>Answer:</em> No ATC authorization is required in Class G, but 14 CFR 107.43 says the remote pilot may not operate in a manner that interferes with operations and traffic patterns at any airport, heliport, or seaplane base. Plan to stay clear of the traffic pattern.</p></div>
</section>
""" + quiz_html(airspace_qs, "Airspace practice questions", "Questions 1 to 6 come from this site's free practice set; questions 7 to 10 are written for this page. All are original practice questions, not FAA test questions."),
    faqs=[
      ("Which airspace requires ATC authorization for Part 107?", "Class B, Class C, Class D, and the lateral boundaries of the surface area of Class E airspace designated for an airport (14 CFR 107.41)."),
      ("Do I need authorization to fly under a magenta vignette?", "Not if you stay below 700 ft AGL, because the airspace below the magenta vignette is Class G. The vignette marks where Class E begins at 700 ft AGL."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 2. How to read a sectional chart
sectional_qs = [
    Q("A sectional chart shows an obstacle labeled 1,549 with (310) underneath. How tall is the obstacle above the ground?",
      ["1,549 ft", "310 ft", "1,859 ft", "1,239 ft"],
      1, "The bold number is the elevation of the top of the obstacle above mean sea level (MSL). The number in parentheses below it is the height of the structure above ground level (AGL). So the obstacle is 310 ft tall and its top is 1,549 ft MSL.",
      "FAA Chart Users' Guide, Land Features and Obstructions"),
    Q("A Maximum Elevation Figure (MEF) on a sectional chart is shown as 3<sup>5</sup>. What does it mean?",
      ["The highest obstacle in the quadrant is 35 ft AGL", "The highest elevation in the quadrant, terrain or obstacle, is 3,500 ft MSL", "The minimum safe altitude is 350 ft AGL", "The ground elevation is 3,500 ft AGL"],
      1, "The MEF is the highest elevation in a quadrant, including terrain and vertical obstacles. It is rounded up to the nearest 100 ft and the last two digits are not shown, so 3 followed by a raised 5 means 3,500 ft MSL.",
      "FAA Chart Users' Guide, Maximum Elevation Figures"),
    Q("What is the scale of a sectional chart?",
      ["1:250,000", "1:500,000", "1:1,000,000", "1:100,000"],
      1, "Sectional charts have a scale of 1:500,000, which is 1 inch = 6.86 nautical miles or approximately 8 statute miles.",
      "FAA Remote Pilot Study Guide, ch. 11"),
    Q("Broken magenta lines on a sectional chart that connect points of equal magnetic variation are called:",
      ["Contour lines", "Isogonic lines", "Victor airways", "Military training routes"],
      1, "Isogonic lines are broken magenta lines connecting points of equal magnetic variation. The line connecting points where variation is zero is the agonic line.",
      "FAA Remote Pilot Study Guide, ch. 11"),
    Q("An obstacle symbol on a chart has the letters UC next to it. What does UC mean?",
      ["Uncontrolled airspace", "Under construction, or reported but not verified", "Used by civil aircraft only", "Unlighted"],
      1, "When the FAA cannot verify the position or elevation of an obstacle, it is marked UC, meaning under construction or reported but not verified.",
      "FAA Chart Users' Guide, Land Features and Obstructions"),
]
PAGES["how-to-read-a-sectional-chart"] = dict(
    title="How to Read a Sectional Chart for Part 107 | Part 107 Field Prep",
    desc="How to read a sectional chart for the Part 107 test: chart scale, obstacle numbers (MSL and AGL), Maximum Elevation Figures, contour lines, isogonic lines, and a step-by-step method with worked examples.",
    kicker="Sectional charts", h1="How to read a sectional chart for Part 107",
    lede="To read a sectional chart, start with the legend, find your location, then read the numbers next to each symbol: obstacle tops are shown in feet MSL with the height AGL in parentheses, and the large numbers in each 30-minute quadrant are Maximum Elevation Figures. Airspace is shown by line color and style. This page walks through each part with worked examples.",
    body=f"""
<section><h2>What a sectional chart shows</h2>
<p>The FAA Remote Pilot Study Guide describes sectional charts as the most common charts used by pilots. They have a scale of 1:500,000 (1 inch = 6.86 nautical miles, or approximately 8 statute miles) and show airport data, navigational aids, airspace, and topography. They are revised semiannually, except for some areas outside the conterminous United States, where they are revised annually. Most of the information can be interpreted by referring to the chart legend.</p>
<p>On the Part 107 knowledge test, chart questions use excerpts from the Airman Knowledge Testing Supplement (FAA-CT-8080-2H). This page explains the symbols in words; it does not reproduce supplement figures.</p></section>

<section><h2>Obstacles and their numbers</h2>
<p>Obstacle symbols show man-made vertical features such as towers, antennas, smokestacks, and wind turbines. Sectional charts typically show man-made obstacles extending more than 200 ft AGL, or more than 299 ft AGL in areas tinted yellow for cities. Read the numbers like this:</p>
<ul>
<li>The <strong>bold number</strong> is the elevation of the top of the obstacle above mean sea level (MSL).</li>
<li>The <strong>number in parentheses</strong> below it is the height of the structure above ground level (AGL), when known.</li>
<li><strong>UC</strong> next to an obstacle means it is under construction or has been reported but not verified.</li>
<li>In high-density areas, a group obstacle symbol may show only the highest obstacle.</li>
</ul>
<div class="example"><p><strong>Worked example.</strong> A tower is labeled 2,049 with (1,030) below it. What is the ground elevation at the base of the tower?</p>
<p><em>Answer:</em> The top is 2,049 ft MSL and the tower is 1,030 ft tall, so the ground is about 2,049 − 1,030 = 1,019 ft MSL. For a drone pilot, the AGL figure also matters directly: a 1,030 ft tower is far above the 400 ft AGL limit, but Part 107 allows flight within 400 ft of a structure and up to 400 ft above its top (14 CFR 107.51(b)).</p></div>
<p>The study guide also warns that guy wires supporting skeletal towers can extend about 1,500 ft horizontally from the structure, and that new towers may not appear on your current chart.</p></section>

<section><h2>Maximum Elevation Figures (MEF)</h2>
<p>The Maximum Elevation Figure is the highest elevation within a quadrant, including terrain and other vertical obstacles such as towers and trees. On sectionals, a quadrant is the area bounded by ticked lines dividing each 30 minutes of latitude and each 30 minutes of longitude. MEF figures are rounded up to the nearest 100 ft, and the last two digits are not shown.</p>
<div class="example"><p><strong>Worked example.</strong> A quadrant shows an MEF of 4<sup>7</sup>. What is the highest elevation in that quadrant?</p>
<p><em>Answer:</em> Add the missing two zeros: 4,700 ft MSL. Because MEFs are rounded up, the actual highest point could be a little lower than 4,700 ft, but it is not higher.</p></div></section>

<section><h2>Terrain: contour lines, shading, and colors</h2>
<ul>
<li><strong>Contour lines</strong> join points of equal elevation. On sectionals, basic contours are spaced at 500 ft intervals, with intermediate contours typically at 250 ft. Closely spaced contours mean steep slopes.</li>
<li><strong>Shaded relief</strong> shows how terrain may appear from the air, with shadows drawn as if light comes from the northwest.</li>
<li><strong>Color tints</strong> show bands of elevation relative to sea level, from light green for lower elevations to dark brown for higher elevations.</li>
</ul></section>

<section><h2>Airspace lines and shading</h2>
<p>Airspace is the other half of reading a sectional. In brief: solid blue lines are Class B, solid magenta lines are Class C, dashed blue lines are Class D, dashed magenta lines are a Class E surface area for an airport, and magenta or blue shading (vignettes) shows where Class E begins at 700 or 1,200 ft AGL. The <a href="./part-107-airspace.html">Part 107 airspace guide</a> explains each one and when ATC authorization is needed, and the <a href="./part-107-airspace-practice-questions.html">airspace practice questions</a> let you test yourself.</p></section>

<section><h2>Magnetic variation</h2>
<p>Variation is the angle between true north and magnetic north. On most aeronautical charts it is shown by broken magenta lines called isogonic lines, which connect points of equal magnetic variation. The line connecting points with no variation is the agonic line.</p></section>

<section><h2>A step-by-step method for chart questions</h2>
<ol>
<li>Read what the question asks: airspace, an obstacle height, a location, or a frequency.</li>
<li>Find the location on the chart excerpt and note the lines and shading around it.</li>
<li>Read obstacle numbers carefully: bold is MSL, parentheses is AGL.</li>
<li>Check whether the question uses MSL or AGL, and convert using ground elevation if needed.</li>
<li>If the question gives coordinates, use the <a href="./sectional-chart-latitude-longitude.html">latitude and longitude</a> scales on the chart.</li>
<li>Use the legend for any symbol you do not recognize.</li>
</ol></section>
""" + quiz_html(sectional_qs, "Sectional chart practice questions", "Five original questions on obstacle numbers, MEFs, scale, and chart symbols."),
    faqs=[
      ("What do the numbers next to a tower on a sectional chart mean?", "The bold number is the elevation of the top of the tower in feet MSL, and the number in parentheses below it is the tower's height above the ground in feet AGL."),
      ("How often are sectional charts revised?", "The FAA Remote Pilot Study Guide says sectional charts are revised semiannually, except for some areas outside the conterminous United States, where they are revised annually."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 3. Latitude and longitude
latlon_qs = [
    Q("Lines of latitude run:", ["North and south, and measure distance east or west of the Prime Meridian", "East and west, and measure distance north or south of the equator", "From the North Pole to the South Pole", "Only along the Prime Meridian"],
      1, "Parallels of latitude are circles parallel to the equator, running east and west. They measure degrees of latitude north or south of the equator.",
      "FAA Remote Pilot Study Guide, ch. 11"),
    Q("One degree of latitude or longitude is divided into:", ["10 minutes", "100 minutes", "60 minutes", "360 minutes"],
      2, "A degree is divided into 60 minutes, written with the ′ symbol. For example, 30 minutes is half a degree.",
      "Standard geographic notation; FAA Remote Pilot Study Guide, ch. 11"),
    Q("A point is 15 minutes of latitude north of the 40°00′ N line. What is its latitude?",
      ["40°15′ N", "40°00′15″ N", "41°15′ N", "39°45′ N"],
      0, "Moving north from 40°00′ N by 15 minutes gives 40°15′ N.",
      "FAA Remote Pilot Study Guide, ch. 11"),
    Q("In the contiguous United States, longitude is measured:", ["East of the Prime Meridian", "West of the Prime Meridian", "North of the equator", "From the International Date Line eastward"],
      1, "Longitude is measured east or west from the Prime Meridian, which passes through Greenwich, England. The Remote Pilot Study Guide notes that the 48 conterminous states lie between 67° and 125° W longitude.",
      "FAA Remote Pilot Study Guide, ch. 11"),
    Q("On a sectional chart, the quadrants used for Maximum Elevation Figures are bounded by ticked lines spaced every:",
      ["1 degree of latitude and longitude", "30 minutes of latitude and longitude", "10 minutes of latitude and longitude", "5 degrees of latitude and longitude"],
      1, "A quadrant on sectionals is the area bounded by ticked lines dividing each 30 minutes of latitude and each 30 minutes of longitude.",
      "FAA Chart Users' Guide, Maximum Elevation Figures"),
]
PAGES["sectional-chart-latitude-longitude"] = dict(
    title="Latitude and Longitude on a Sectional Chart: Part 107 | Part 107 Field Prep",
    desc="How to read latitude and longitude on a sectional chart for Part 107: parallels and meridians, degrees and minutes, which way the numbers increase, and worked examples of finding coordinates.",
    kicker="Sectional charts", h1="Latitude and longitude on a sectional chart",
    lede="Latitude lines (parallels) run east to west and tell you how far north or south of the equator a point is. Longitude lines (meridians) run north to south and tell you how far east or west of the Prime Meridian it is. To find a point on a sectional chart, read latitude first, then longitude, counting in degrees and minutes from the nearest labeled line.",
    body=f"""
<section><h2>Parallels and meridians</h2>
<p>The FAA Remote Pilot Study Guide explains the grid this way:</p>
<ul>
<li><strong>Parallels of latitude</strong> are circles parallel to the equator, running east and west. They measure degrees of latitude north (N) or south (S) of the equator. From the equator to a pole is 90°.</li>
<li><strong>Meridians of longitude</strong> run from the North Pole to the South Pole, at right angles to the equator. They measure degrees east (E) or west (W) of the Prime Meridian, which passes through Greenwich, England, up to 180°.</li>
<li>The 48 conterminous states lie between 25° and 49° N latitude and between 67° and 125° W longitude. So in the contiguous United States, latitude numbers increase toward the north and longitude numbers increase toward the west.</li>
</ul>
<p>The study guide gives Washington, D.C., as approximately 39° N latitude, 77° W longitude, and Chicago as approximately 42° N latitude, 88° W longitude. Any point can be located by its latitude and longitude.</p></section>

<section><h2>Degrees and minutes</h2>
<p>Each degree is divided into 60 minutes (′), and each minute into 60 seconds (″). A coordinate such as 40°30′ N means 40 degrees and 30 minutes north of the equator, which is halfway between 40° N and 41° N. On sectionals, the quadrants used for Maximum Elevation Figures are bounded by ticked lines dividing each 30 minutes of latitude and each 30 minutes of longitude, so the labeled 30-minute lines are useful starting points.</p></section>

<section><h2>How to find a point, step by step</h2>
<ol>
<li><strong>Latitude first.</strong> Find the nearest labeled line of latitude. Latitude lines run left to right across the chart.</li>
<li>Decide which direction the point lies from that line. North of the line, the latitude is higher; south of it, lower.</li>
<li>Count along the minute marks on the longitude line (which runs up and down) to measure how many minutes north or south the point is.</li>
<li><strong>Then longitude.</strong> Find the nearest labeled line of longitude, which runs top to bottom.</li>
<li>In the contiguous U.S., a point west of that line has a higher longitude number, and a point east of it has a lower one.</li>
<li>Count along the minute marks on the latitude line to measure minutes east or west.</li>
<li>Write the answer as latitude then longitude, for example 40°15′ N, 88°30′ W.</li>
</ol>
<p>Always check the labels printed on the chart itself, because they tell you which lines are whole degrees and which are half degrees.</p></section>

<section><h2>Worked examples</h2>
<div class="example"><p><strong>Example 1.</strong> A tower is 10 minutes of latitude north of the 35°30′ N line and 20 minutes of longitude west of the 97°00′ W line.</p>
<p><em>Answer:</em> Latitude: 35°30′ + 10′ = 35°40′ N. Longitude: west of 97°00′ W means a larger number, 97°00′ + 20′ = 97°20′ W. The tower is at 35°40′ N, 97°20′ W.</p></div>
<div class="example"><p><strong>Example 2.</strong> A launch site is 12 minutes south of the 42°00′ N line and 25 minutes east of the 88°30′ W line.</p>
<p><em>Answer:</em> Latitude: 42°00′ − 12′ = 41°48′ N (borrowing 60 minutes from the degree, 41°60′ − 12′ = 41°48′). Longitude: east of 88°30′ W means a smaller number, 88°30′ − 25′ = 88°05′ W. The site is at 41°48′ N, 88°05′ W.</p></div>
<div class="example"><p><strong>Example 3.</strong> Which is farther north: 39°45′ N or 40°05′ N?</p>
<p><em>Answer:</em> 40°05′ N. Compare degrees first, then minutes. 40° is north of 39°, even though 45 is larger than 05.</p></div>
</section>

<section><h2>Common mistakes</h2>
<ul>
<li>Swapping latitude and longitude. Latitude comes first, and in the U.S. it is the smaller number (25° to 49° N, versus 67° to 125° W).</li>
<li>Forgetting that west longitude increases toward the west, the opposite of the way numbers grow on a number line drawn left to right.</li>
<li>Treating minutes like decimals. 30 minutes is half a degree, not 30% of a degree, and 45 minutes is three quarters of a degree.</li>
</ul>
<p>For obstacle numbers, MEFs, and terrain, see <a href="./how-to-read-a-sectional-chart.html">how to read a sectional chart</a>.</p></section>
""" + quiz_html(latlon_qs, "Latitude and longitude practice questions"),
    faqs=[
      ("Which comes first in coordinates, latitude or longitude?", "Latitude comes first, then longitude, for example 39° N, 77° W for Washington, D.C."),
      ("How many minutes are in one degree?", "60 minutes."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 4. METAR and TAF practice
metar_qs = [
    bank_q("WX-001"), bank_q("WX-003"), bank_q("WX-009"), bank_q("WX-014"),
    Q("In the METAR group 18012G22KT, what does G22 mean?",
      ["The wind is gusting to 22 knots", "The wind is gusting to 22 mph", "The wind direction varies by 22 degrees", "The temperature is 22°C"],
      0, "In a wind group, G followed by a number is the gust speed in knots. 18012G22KT means wind from 180° true at 12 knots, gusting to 22 knots.",
      "FAA METAR/TAF decoding conventions; FAA testing supplement FAA-CT-8080-2H, Figure 12"),
    Q("A METAR shows SCT015 BKN030 OVC050. What is the ceiling?",
      ["1,500 ft AGL", "3,000 ft AGL", "5,000 ft AGL", "There is no ceiling"],
      1, "The ceiling is the height above the earth's surface of the lowest layer reported as broken, overcast, or obscuration, not classified as thin or partial. SCT015 is only scattered, so the lowest broken or overcast layer is BKN030, a ceiling of 3,000 ft AGL.",
      "14 CFR 1.1 (ceiling); FAA METAR conventions"),
    Q("In a METAR, the temperature and dew point group M03/M05 means:",
      ["3°C and 5°C", "Minus 3°C and minus 5°C", "Mist and 3 to 5 miles visibility", "The temperature dropped 3 degrees in 5 minutes"],
      1, "An M prefix on a temperature or dew point means below zero. M03/M05 means a temperature of −3°C and a dew point of −5°C.",
      "FAA METAR conventions"),
    Q("In a TAF, FM131500 indicates:",
      ["Fog and mist expected at 13:15", "A rapid change in conditions beginning on the 13th day at 15:00 UTC", "A forecast issued at 13:15", "Temporary fluctuations from the 13th to the 15th"],
      1, "FM (from) marks a rapid change to new conditions beginning at the day and UTC time that follows. FM131500 means the change begins on the 13th at 15:00 UTC.",
      "FAA TAF conventions; FAA testing supplement FAA-CT-8080-2H, Figure 15"),
    Q("In a TAF, TEMPO 1218/1222 means:",
      ["A permanent change between 18:00 and 22:00 UTC on the 12th", "Temporary fluctuations in conditions between 18:00 and 22:00 UTC on the 12th", "The forecast is valid for 12 hours", "A 12% to 22% chance of precipitation"],
      1, "TEMPO introduces temporary fluctuations expected between the start and end of the period given. TEMPO 1218/1222 covers 18:00 to 22:00 UTC on the 12th.",
      "FAA TAF conventions"),
    Q("In a TAF, PROB30 1312/1316 1SM +TSRA means:",
      ["A 30% probability of thunderstorms with heavy rain between 12:00 and 16:00 UTC on the 13th", "A 30-minute thunderstorm", "Thunderstorms are certain on the 30th", "Visibility of 30 statute miles"],
      0, "PROB30 or PROB40 gives a 30% or 40% probability of thunderstorms or precipitation events and associated conditions during the period that follows.",
      "FAA TAF conventions"),
]
PAGES["metar-taf-practice-questions"] = dict(
    title="METAR and TAF Practice Questions for Part 107 | Part 107 Field Prep",
    desc="Free METAR and TAF practice questions for the Part 107 test, with worked decoding examples and explained answers: wind, gusts, visibility, ceilings, temperature, and FM, TEMPO, and PROB groups.",
    kicker="METAR and TAF practice", h1="METAR and TAF practice questions",
    lede="METAR and TAF questions on the Part 107 test ask you to decode a line of coded weather and pick out one fact, such as the wind, the ceiling, or when a change begins. The method is to split the report into groups and read each group in order. Below are two fully worked examples, followed by practice questions with explanations.",
    body="""
<section><h2>Worked METAR example</h2>
<div class="example"><p><strong>METAR KXYZ 081553Z 31014G25KT 6SM -SN BR SCT020 BKN035 OVC060 M02/M06 A3005</strong> (example station)</p>
<ul>
<li><strong>KXYZ</strong>: the station.</li>
<li><strong>081553Z</strong>: the 8th day of the month at 15:53 UTC.</li>
<li><strong>31014G25KT</strong>: wind from 310° true at 14 knots, gusting to 25 knots.</li>
<li><strong>6SM</strong>: visibility 6 statute miles. This meets the Part 107 minimum of 3 statute miles.</li>
<li><strong>-SN BR</strong>: light snow and mist.</li>
<li><strong>SCT020 BKN035 OVC060</strong>: scattered clouds at 2,000 ft, broken at 3,500 ft, overcast at 6,000 ft AGL. Scattered is not a ceiling, so the ceiling is the broken layer at 3,500 ft AGL.</li>
<li><strong>M02/M06</strong>: temperature −2°C, dew point −6°C. With snow and temperatures below freezing, icing on propellers is a concern.</li>
<li><strong>A3005</strong>: altimeter setting 30.05 inHg.</li>
</ul></div></section>

<section><h2>Worked TAF example</h2>
<div class="example"><p><strong>TAF KXYZ 081730Z 0818/0918 24010KT P6SM SCT040<br>
FM090200 27015G25KT 4SM -RA BR BKN025<br>
TEMPO 0904/0908 2SM RA BR OVC012<br>
FM091200 30010KT P6SM SCT030</strong></p>
<ul>
<li><strong>081730Z</strong>: issued on the 8th at 17:30 UTC.</li>
<li><strong>0818/0918</strong>: valid from the 8th at 18:00 UTC to the 9th at 18:00 UTC.</li>
<li><strong>First period</strong>: wind from 240° at 10 knots, visibility greater than 6 statute miles, scattered clouds at 4,000 ft.</li>
<li><strong>FM090200</strong>: from the 9th at 02:00 UTC, conditions change to wind from 270° at 15 knots gusting 25, visibility 4 statute miles, light rain and mist, broken clouds at 2,500 ft.</li>
<li><strong>TEMPO 0904/0908</strong>: temporary fluctuations between 04:00 and 08:00 UTC on the 9th, with visibility 2 statute miles in rain and mist and overcast at 1,200 ft. A visibility of 2 statute miles is below the Part 107 minimum of 3 statute miles, so a flight during those fluctuations would not meet 107.51(c).</li>
<li><strong>FM091200</strong>: from the 9th at 12:00 UTC, wind from 300° at 10 knots, visibility greater than 6 statute miles, scattered clouds at 3,000 ft.</li>
</ul></div>
<p>If you want the meaning of every code group, see the <a href="./metar-taf-decoder-guide.html">METAR and TAF decoder guide</a>. To decode your own report, use the <a href="./metar-decoder.html">METAR and TAF decoder tool</a>.</p></section>
""" + quiz_html(metar_qs, "METAR and TAF practice questions", "Questions 1 to 4 come from this site's free practice set; the rest are written for this page."),
    faqs=[
      ("Which cloud layers count as a ceiling?", "The lowest broken (BKN) or overcast (OVC) layer, or an obscuration reported as vertical visibility (VV). Few (FEW) and scattered (SCT) layers are not ceilings."),
      ("What does FM mean in a TAF?", "FM (from) marks a rapid change to new conditions starting at the day and UTC time that follows it."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 5. Weather minimums
wx_qs = [
    Q("What is the minimum flight visibility for a Part 107 flight, as observed from the control station?",
      ["1 statute mile", "3 statute miles", "5 statute miles", "3 nautical miles"],
      1, "The minimum flight visibility, as observed from the location of the control station, must be no less than 3 statute miles.",
      "14 CFR 107.51(c)"),
    Q("What is the minimum distance a small unmanned aircraft must stay from clouds?",
      ["500 ft above and 1,000 ft horizontally", "1,000 ft below and 1 statute mile horizontally", "500 ft below and 2,000 ft horizontally", "No minimum distance"],
      2, "The small unmanned aircraft must be no less than 500 ft below the cloud and 2,000 ft horizontally from the cloud.",
      "14 CFR 107.51(d)"),
    Q("The cloud bases are at 1,200 ft AGL. What is the highest altitude a small unmanned aircraft may fly under the cloud clearance rule?",
      ["1,200 ft AGL", "700 ft AGL", "400 ft AGL", "800 ft AGL"],
      1, "The aircraft must stay at least 500 ft below clouds: 1,200 − 500 = 700 ft AGL. The normal 400 ft AGL limit in 107.51(b) is lower, so 400 ft AGL is the practical limit unless flying near a structure, but the cloud rule alone allows up to 700 ft AGL.",
      "14 CFR 107.51(b), 107.51(d)"),
    Q("Flight visibility for Part 107 is:",
      ["The visibility reported in the nearest METAR only", "The average slant distance from the control station at which prominent unlighted objects may be seen and identified by day", "The distance the drone can be seen on a video screen", "The horizontal distance from the drone to the farthest cloud"],
      1, "For 107.51, flight visibility means the average slant distance from the control station at which prominent unlighted objects may be seen and identified by day and prominent lighted objects may be seen and identified by night.",
      "14 CFR 107.51(c)"),
    Q("Cloud bases are at 800 ft AGL. Can a remote pilot fly at 400 ft AGL and meet the cloud clearance rule?",
      ["Yes, because 400 ft AGL is always allowed", "No, because 400 ft is only 400 ft below the clouds, and 500 ft is required", "Yes, if visibility is 3 statute miles", "No, because drones may not fly below clouds"],
      1, "The aircraft must be at least 500 ft below clouds. With bases at 800 ft AGL, the highest allowed altitude under the cloud rule is 300 ft AGL, so 400 ft AGL would be too close.",
      "14 CFR 107.51(d)"),
]
PAGES["part-107-weather-minimums"] = dict(
    title="Part 107 Weather Minimums: 3 SM Visibility and Cloud Clearance | Part 107 Field Prep",
    desc="Part 107 weather minimums explained: at least 3 statute miles of flight visibility from the control station, and at least 500 ft below and 2,000 ft horizontally from clouds, with worked examples and practice questions.",
    kicker="Part 107 weather minimums", h1="Part 107 weather minimums: visibility and cloud clearance",
    lede="Under Part 107, the minimum flight visibility is 3 statute miles, observed from the control station, and the small unmanned aircraft must stay at least 500 ft below clouds and 2,000 ft horizontally from clouds (14 CFR 107.51(c) and (d)). Both limits apply at the same time, and neither can be met by using a camera or binoculars.",
    body=f"""
<section><h2>The two weather limits in 14 CFR 107.51</h2>
{table(["Limit", "Requirement", "Rule"], [
 ["Flight visibility", "No less than 3 statute miles, as observed from the location of the control station", "107.51(c)"],
 ["Distance below clouds", "No less than 500 ft below the cloud", "107.51(d)(1)"],
 ["Distance horizontally from clouds", "No less than 2,000 ft horizontally from the cloud", "107.51(d)(2)"],
])}
<p>The regulation defines flight visibility as the average slant distance from the control station at which prominent unlighted objects may be seen and identified by day and prominent lighted objects may be seen and identified by night. Because it is judged from the control station, a METAR from a nearby airport is useful information, but the visibility that counts is what can be seen from where the remote pilot is standing.</p>
<p>The remote PIC must also assess local weather conditions before flight as part of preflight familiarization (14 CFR 107.49(a)(1)).</p></section>

<section><h2>Worked examples</h2>
<div class="example"><p><strong>Example 1: low clouds.</strong> A METAR reports BKN008, and the remote pilot sees the same cloud bases overhead. How high can the aircraft fly and stay 500 ft below the clouds?</p>
<p><em>Answer:</em> BKN008 means broken clouds at 800 ft AGL, and a broken layer is a ceiling. 800 − 500 = 300 ft AGL. The aircraft must fly at or below 300 ft AGL to stay 500 ft below the clouds.</p></div>
<div class="example"><p><strong>Example 2: high clouds.</strong> Cloud bases are at 3,000 ft AGL.</p>
<p><em>Answer:</em> 3,000 − 500 = 2,500 ft AGL under the cloud rule. The 400 ft AGL altitude limit in 107.51(b) is lower, so the altitude limit controls, unless the aircraft is flying within 400 ft of a structure.</p></div>
<div class="example"><p><strong>Example 3: visibility.</strong> A METAR reports 2 1/2SM BR, and the remote pilot confirms visibility is about 2 1/2 statute miles from the control station.</p>
<p><em>Answer:</em> That is less than 3 statute miles, so the flight does not meet 107.51(c). Wait for visibility to improve.</p></div>
<div class="example"><p><strong>Example 4: horizontal distance.</strong> A scattered cloud layer is off to the side at about the same height as the planned flight.</p>
<p><em>Answer:</em> The aircraft must stay at least 2,000 ft horizontally from the cloud, even if it is not directly below it.</p></div>
</section>

<section><h2>How weather reports help</h2>
<p>METARs report visibility in statute miles and cloud heights in hundreds of feet AGL, so they help you estimate both limits before you go. See the <a href="./metar-taf-decoder-guide.html">METAR and TAF decoder guide</a> or paste a report into the <a href="./metar-decoder.html">decoder tool</a>. Weather also affects performance through <a href="./part-107-density-altitude.html">density altitude</a>.</p></section>
""" + quiz_html(wx_qs, "Weather minimums practice questions"),
    faqs=[
      ("Can I fly a drone in fog under Part 107?", "Only if the flight visibility from the control station is at least 3 statute miles. Fog usually reduces visibility well below that."),
      ("How far below clouds must a drone fly under Part 107?", "At least 500 ft below, and at least 2,000 ft horizontally from clouds (14 CFR 107.51(d))."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 6. Density altitude
da_qs = [
    bank_q("WX-022"),
    Q("What is density altitude?",
      ["The height of the aircraft above the ground", "The altitude in the standard atmosphere corresponding to a particular value of air density", "The altitude shown on the altimeter when set to 29.92", "The elevation of the launch site"],
      1, "Density altitude is the altitude in the standard atmosphere corresponding to a particular value of air density. It is pressure altitude corrected for nonstandard temperature.",
      "FAA Remote Pilot Study Guide, ch. 3; Pilot's Handbook of Aeronautical Knowledge, ch. 4"),
    Q("How does high density altitude affect aircraft performance?",
      ["Performance increases", "Performance decreases", "Performance is unchanged", "Only battery life changes"],
      1, "As air density decreases (higher density altitude), aircraft performance decreases. Propellers and wings produce less thrust and lift in thin air.",
      "FAA Remote Pilot Study Guide, ch. 3"),
    Q("Which change lowers density altitude and improves performance?",
      ["A rise in temperature", "A drop in atmospheric pressure", "A decrease in temperature", "An increase in humidity"],
      2, "Lower elevations, high atmospheric pressure, low temperatures, and low humidity are more indicative of low density altitude.",
      "FAA Remote Pilot Study Guide, ch. 3"),
    Q("Why is moist air less dense than dry air?",
      ["Water vapor is lighter than air", "Water vapor is heavier than air", "Moisture cools the air", "Moisture increases air pressure"],
      0, "Water vapor is lighter than air, so moist air is lighter than dry air. As the water content of the air increases, the air becomes less dense, increasing density altitude and decreasing performance.",
      "FAA Remote Pilot Study Guide, ch. 3"),
]
PAGES["part-107-density-altitude"] = dict(
    title="Density Altitude for Part 107: Drone Performance | Part 107 Field Prep",
    desc="Density altitude explained for Part 107 drone pilots: what it is, why heat, elevation, low pressure, and humidity raise it, how it reduces performance, and worked pressure and density altitude calculations.",
    kicker="Density altitude", h1="Density altitude and drone performance",
    lede="Density altitude is the altitude in the standard atmosphere that matches the current air density. High density altitude means thinner air and lower performance. It is caused by high elevations, low atmospheric pressure, high temperatures, high humidity, or a combination of these. You can estimate it with the <a href=\"./density-altitude-calculator.html\">density altitude calculator</a>.",
    body="""
<section><h2>What changes air density</h2>
<p>The FAA Remote Pilot Study Guide explains three effects:</p>
<ul>
<li><strong>Pressure:</strong> density is directly proportional to pressure (at a constant temperature). Lower pressure means lower density.</li>
<li><strong>Temperature:</strong> density varies inversely with temperature (at a constant pressure). Warmer air is less dense.</li>
<li><strong>Humidity:</strong> water vapor is lighter than air, so moist air is lighter than dry air.</li>
</ul>
<p>In the atmosphere, both temperature and pressure decrease with altitude. The fairly rapid drop in pressure usually has the dominant effect, so density generally decreases with altitude.</p></section>

<section><h2>Pressure altitude and density altitude</h2>
<p>The Pilot's Handbook of Aeronautical Knowledge says density altitude is determined by first finding pressure altitude, and then correcting this altitude for nonstandard temperature variations. Pressure altitude is the altitude shown when the altimeter is set to 29.92 inHg. A common rule of thumb is that pressure altitude changes by about 1,000 ft for each 1 inch of mercury away from 29.92.</p>
<div class="example"><p><strong>Worked example: pressure altitude.</strong> A launch site is at 2,000 ft elevation, and the METAR altimeter setting is A2982 (29.82 inHg).</p>
<p><em>Answer:</em> 29.92 − 29.82 = 0.10 inHg below standard, so pressure altitude is about 2,000 + 100 = 2,100 ft.</p></div>
<div class="example"><p><strong>Worked example: density altitude.</strong> At that site the temperature is 30°C.</p>
<p><em>Answer:</em> Standard temperature falls about 2°C per 1,000 ft from 15°C at sea level, so at 2,100 ft it is about 15 − 4.2 = 10.8°C. The air is 30 − 10.8 = 19.2°C warmer than standard. A common approximation adds about 120 ft of density altitude for each 1°C above standard: 19.2 × 120 ≈ 2,300 ft. Density altitude ≈ 2,100 + 2,300 = 4,400 ft. The aircraft performs roughly as it would at 4,400 ft in the standard atmosphere. This approximation does not include humidity.</p></div>
<p>Try your own numbers in the <a href="./density-altitude-calculator.html">density altitude calculator</a>.</p></section>

<section><h2>Why it matters for small drones</h2>
<p>In thin air, propellers produce less thrust for the same speed, so a multirotor has less performance margin for climbing, stopping, or carrying a payload. High density altitude is most likely on hot summer afternoons at high-elevation sites. Combining high density altitude with extra weight makes the effect worse; see <a href="./part-107-load-factor.html">load factor and loading</a>.</p></section>
""" + quiz_html(da_qs, "Density altitude practice questions"),
    faqs=[
      ("Does humidity increase density altitude?", "Yes. Water vapor is lighter than air, so moist air is less dense, which increases density altitude and decreases performance."),
      ("Is density altitude the same as pressure altitude?", "No. Density altitude is pressure altitude corrected for nonstandard temperature."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 7. Load factor
load_qs = [
    bank_q("LOAD-001"), bank_q("LOAD-002"),
    Q("A load factor of 3 means:",
      ["The aircraft weighs three times as much", "The total load on the aircraft's structure is three times its weight", "The aircraft is flying at three times its stall speed", "The aircraft can carry three passengers"],
      1, "The FAA Remote Pilot Study Guide gives this example: a load factor of 3 means the total load on an aircraft's structure is three times its weight. Load factors are expressed in Gs.",
      "FAA Remote Pilot Study Guide, ch. 4"),
    Q("What is the load factor for any aircraft in a coordinated level turn at a 60° bank?",
      ["1 G", "1.5 Gs", "2 Gs", "4 Gs"],
      2, "The load factor for any aircraft in a coordinated level turn at 60° of bank is 2 Gs. At 80° of bank it is 5.76 Gs.",
      "FAA Remote Pilot Study Guide, ch. 4"),
    Q("An aircraft's stalling speed increases in proportion to:",
      ["The load factor", "The square root of the load factor", "The square of the load factor", "The bank angle in degrees"],
      1, "An aircraft's stalling speed increases in proportion to the square root of the load factor. An aircraft with a normal stalling speed of 50 knots can be stalled at 100 knots by inducing a load factor of 4 Gs.",
      "FAA Remote Pilot Study Guide, ch. 4"),
    Q("Which is a performance effect of excessive weight?",
      ["Lower stalling speed", "Higher rate of climb", "Reduced rate and angle of climb", "Longer range"],
      2, "The study guide lists the performance deficiencies of an overloaded aircraft, including a reduced rate and angle of climb, a higher stalling speed, a shorter range, and reduced maneuverability.",
      "FAA Remote Pilot Study Guide, ch. 4"),
    Q("Before flight, the remote PIC must ensure that any object attached or carried by the small unmanned aircraft:",
      ["Weighs less than 0.55 lb", "Is secure and does not adversely affect the flight characteristics or controllability of the aircraft", "Is registered separately", "Is listed on the registration"],
      1, "Prior to flight, the remote PIC must ensure that any object attached or carried by the small unmanned aircraft is secure and does not adversely affect the flight characteristics or controllability of the aircraft.",
      "14 CFR 107.49(e)"),
]
PAGES["part-107-load-factor"] = dict(
    title="Part 107 Load Factor and Loading Questions | Part 107 Field Prep",
    desc="Load factor explained for the Part 107 test: load factor in Gs, load factors in steep turns (2 Gs at 60° bank), stall speed and the square root of load factor, weight and center of gravity, with worked examples and practice questions.",
    kicker="Loading and performance", h1="Part 107 load factor and small UAS loading",
    lede="Load factor is the ratio of the load on an aircraft's structure to its weight, measured in Gs. Any force that deflects an aircraft from straight flight produces a load factor. It matters for two reasons: a pilot can impose a dangerous overload on the structure, and an increased load factor raises the stalling speed, so a stall can happen at seemingly safe flight speeds.",
    body=f"""
<section><h2>Load factor in turns</h2>
<p>According to the FAA Remote Pilot Study Guide, in a constant-altitude coordinated turn the load factor is the result of two forces: centrifugal force and weight. For any given bank angle, the rate of turn varies with airspeed: the higher the speed, the slower the rate of turn, which compensates for the added centrifugal force and keeps the load factor the same.</p>
{table(["Bank angle in a coordinated level turn", "Load factor"], [
 ["0° (level flight)", "1 G"],
 ["60°", "2 Gs"],
 ["80°", "5.76 Gs"],
])}
<p>The load factor increases rapidly after a bank reaches 45° or 50°. A 90° banked, constant-altitude turn is not mathematically possible, because the load factor would be infinite.</p>
<div class="example"><p><strong>Worked example.</strong> In a level turn, the load factor equals 1 ÷ cos(bank angle). Check the 60° value.</p>
<p><em>Answer:</em> cos 60° = 0.5, and 1 ÷ 0.5 = 2. So the load factor is 2 Gs, matching the study guide. At 45°, cos 45° ≈ 0.707, so the load factor is about 1.41 Gs.</p></div></section>

<section><h2>Load factor and stalling speed</h2>
<p>Any aircraft, within the limits of its structure, may be stalled at any airspeed. The stalling speed increases in proportion to the square root of the load factor.</p>
<div class="example"><p><strong>Worked example.</strong> An aircraft has a normal stalling speed of 40 knots. What is its stalling speed at a load factor of 4 Gs?</p>
<p><em>Answer:</em> Multiply by the square root of 4, which is 2: 40 × 2 = 80 knots. The study guide gives the same relationship with a 50-knot stalling speed, which becomes 100 knots at 4 Gs.</p></div>
<p>The study guide notes that banking an aircraft greater than 72° in a steep turn produces a load factor of 3, and that a similar effect happens in a quick pull-up or any maneuver producing load factors above 1 G.</p></section>

<section><h2>Weight and center of gravity</h2>
<ul>
<li>Operating above the maximum weight limitation compromises the structural integrity of an aircraft and adversely affects its performance.</li>
<li>Operation with the center of gravity (CG) outside the approved limits results in control difficulty. The CG is the point at which the aircraft would balance if it were suspended.</li>
<li>Effects of excessive weight include a higher takeoff speed, longer takeoff run, reduced rate and angle of climb, lower maximum altitude, shorter range, reduced cruising speed, reduced maneuverability, higher stalling speed, higher approach and landing speed, and a longer landing roll.</li>
</ul>
<p>Under Part 107, before flight the remote PIC must ensure that any object attached or carried by the small unmanned aircraft is secure and does not adversely affect the flight characteristics or controllability of the aircraft (14 CFR 107.49(e)). A small unmanned aircraft must weigh less than 55 pounds on takeoff, including everything on board or otherwise attached (14 CFR 107.3), and it may not carry hazardous material (14 CFR 107.36).</p></section>
""" + quiz_html(load_qs, "Load factor and loading practice questions", "Questions 1 and 2 come from this site's free practice set; the rest are written for this page."),
    faqs=[
      ("What is load factor measured in?", "Gs, units of the acceleration of gravity."),
      ("Why does stall speed increase with load factor?", "A higher load factor means the wing must produce more lift, which requires a higher angle of attack at a given speed, so the critical angle of attack is reached at a higher speed. The stalling speed increases in proportion to the square root of the load factor."),
    ],
    scripts=["quiz.js"])

# ---------------------------------------------------------------- 8. Night operations
night_qs = [
    bank_q("REG-022"),
    Q("At night, the anti-collision lighting on a small unmanned aircraft must be visible for at least:",
      ["1 statute mile", "3 statute miles", "5 statute miles", "500 ft"],
      1, "The small unmanned aircraft must have lighted anti-collision lighting visible for at least 3 statute miles that has a flash rate sufficient to avoid a collision.",
      "14 CFR 107.29(a)(2)"),
    Q("May a remote PIC turn off the anti-collision lights during a night flight?",
      ["Yes, at any time", "No, but the intensity may be reduced if operating conditions make that safer", "Yes, if a visual observer is used", "Only above 400 ft AGL"],
      1, "The remote PIC may reduce the intensity of, but may not extinguish, the anti-collision lighting if he or she determines that, because of operating conditions, it would be in the interest of safety to do so.",
      "14 CFR 107.29(a)(2)"),
    Q("Outside Alaska, civil twilight in the evening is the period that:",
      ["Begins at official sunset and ends 30 minutes after official sunset", "Begins 30 minutes before official sunset and ends at sunset", "Begins 1 hour after sunset", "Begins at sunset and ends at midnight"],
      0, "Except for Alaska, civil twilight includes the period that begins at official sunset and ends 30 minutes after official sunset, and the period that begins 30 minutes before official sunrise and ends at official sunrise. In Alaska, civil twilight is as defined in the Air Almanac.",
      "14 CFR 107.29(c)"),
    Q("During civil twilight, which requirement applies?",
      ["No special requirement", "The aircraft must have lighted anti-collision lighting visible for at least 3 statute miles", "A waiver is always required", "The flight must stay below 100 ft AGL"],
      1, "During civil twilight, the small unmanned aircraft must have lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision. The knowledge-test timing condition in 107.29(a)(1) applies to night operations.",
      "14 CFR 107.29(b)"),
    Q("Which anti-collision light requirement may be waived under 107.205?",
      ["The requirement that the remote PIC completed an initial test or training after April 6, 2021", "The anti-collision light required for operations at night and during civil twilight (107.29(a)(2) and (b))", "The 3 statute mile visibility minimum", "Registration"],
      1, "The list of regulations subject to waiver includes 107.29(a)(2) and (b), the anti-collision light required for operations at night and during periods of civil twilight.",
      "14 CFR 107.205(b)"),
]
PAGES["part-107-night-operations"] = dict(
    title="Part 107 Night Operations: Lighting and Civil Twilight Rules | Part 107 Field Prep",
    desc="Part 107 night operations explained: the remote PIC must have completed an initial knowledge test or training after April 6, 2021, anti-collision lighting must be visible for 3 statute miles, and civil twilight lighting rules, with examples and practice questions.",
    kicker="Night operations", h1="Part 107 night operations and civil twilight",
    lede="A remote pilot may fly a small UAS at night without a waiver if the remote PIC has completed an initial knowledge test or training, as applicable, under 107.65 after April 6, 2021, and the aircraft has lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision (14 CFR 107.29(a)). During civil twilight, the lighting requirement applies.",
    body=f"""
<section><h2>Night, civil twilight, and daylight compared</h2>
{table(["Time", "Requirements for the flight", "Rule"], [
 ["Daylight", "Standard Part 107 operating rules", "Part 107 subpart B"],
 ["Civil twilight", "Lighted anti-collision lighting visible for at least 3 statute miles, with a sufficient flash rate", "107.29(b)"],
 ["Night", "The civil twilight lighting requirement, plus the remote PIC completed an initial knowledge test or training under 107.65 after April 6, 2021", "107.29(a)"],
])}
<p>Except for Alaska, civil twilight is the period that begins 30 minutes before official sunrise and ends at official sunrise, and the period that begins at official sunset and ends 30 minutes after official sunset. In Alaska, civil twilight is as defined in the Air Almanac (107.29(c)).</p>
<p>The remote PIC may reduce the intensity of the anti-collision lighting, but may not extinguish it, if he or she determines that, because of operating conditions, it would be in the interest of safety to do so.</p></section>

<section><h2>Older night waivers</h2>
<p>Before the April 2021 rule, night flight required a waiver. Under 107.29(d), after May 17, 2021, no person may operate a small UAS at night under a certificate of waiver issued before April 21, 2021, under 107.200. The anti-collision light requirement itself is on the list of rules that may be waived (107.205(b)).</p></section>

<section><h2>Worked examples</h2>
<div class="example"><p><strong>Example 1.</strong> Official sunset is 5:10 PM. A remote pilot launches at 5:30 PM with anti-collision lights on.</p>
<p><em>Answer:</em> 5:30 PM is 20 minutes after sunset, so it is civil twilight. The lighting requirement applies. Night begins when civil twilight ends, 30 minutes after sunset, at 5:40 PM.</p></div>
<div class="example"><p><strong>Example 2.</strong> A remote pilot passed the initial knowledge test in 2019, before the night rules changed. What does that pilot need to fly at night?</p>
<p><em>Answer:</em> The FAA explains that the remote PIC must complete an updated initial knowledge test or online recurrent training, and the aircraft must have the required anti-collision lighting. A pilot certificated before the rule can meet the knowledge condition by completing the FAA's online recurrent training. See <a href="./part-107-recurrent-training.html">recurrent training</a>.</p></div>
<div class="example"><p><strong>Example 3.</strong> The anti-collision lights are glaring into the remote pilot's eyes during a night landing.</p>
<p><em>Answer:</em> The remote PIC may reduce the intensity of the lights if it is in the interest of safety, but may not turn them off.</p></div>
</section>
""" + quiz_html(night_qs, "Night operations practice questions", "Question 1 comes from this site's free practice set; the rest are written for this page."),
    faqs=[
      ("Do I need a waiver to fly a drone at night under Part 107?", "No. Since the 2021 rule, night flight is allowed without a waiver if the remote PIC meets the training condition in 107.29(a)(1) and the aircraft has the required anti-collision lighting."),
      ("How long is civil twilight?", "Outside Alaska, 30 minutes before official sunrise and 30 minutes after official sunset."),
    ],
    scripts=["quiz.js"])

if __name__ == "__main__":
    pass

if __name__ == "__main__":
    for slug, p in PAGES.items():
        html = page(slug, p["title"], p["desc"], p["kicker"], p["h1"], p["lede"], p["body"], p.get("faqs", ()), p.get("scripts", ()))
        (ROOT / (slug + ".html")).write_text(html)
    print("built", len(PAGES), "study pages")
