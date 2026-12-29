#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages_common import page
ROOT = Path(__file__).resolve().parent.parent
def write(name, html):
    (ROOT / name).write_text(html)

wx = """
<section><h2>METAR vs. TAF</h2>
<p>A <strong>METAR</strong> is an hourly observation of current surface weather at an airport. A <strong>TAF</strong> (Terminal Aerodrome Forecast) is a forecast of expected conditions within 5 statute miles of an airport, usually valid for 24 or 30 hours. On the UAG test, METAR examples appear in the testing supplement FAA-CT-8080-2H (Figure 12) and TAF examples in Figure 15.</p></section>

<section><h2>Decoding a METAR step by step</h2>
<p>Example: <code>METAR KABC 121755Z 27010G18KT 10SM -RA BR BKN025 OVC040 18/12 A2992</code></p>
<div class="table-wrap"><table><thead><tr><th>Part</th><th>Meaning</th></tr></thead><tbody>
<tr><td>METAR</td><td>Report type. SPECI marks a special report issued between hourly reports.</td></tr>
<tr><td>KABC</td><td>Station identifier (example).</td></tr>
<tr><td>121755Z</td><td>The 12th day of the month at 17:55 UTC (Zulu).</td></tr>
<tr><td>27010G18KT</td><td>Wind from 270° true at 10 knots, gusting to 18 knots. VRB means variable direction.</td></tr>
<tr><td>10SM</td><td>Visibility 10 statute miles. M1/4SM means less than 1/4 statute mile.</td></tr>
<tr><td>-RA BR</td><td>Light rain and mist. A minus sign means light, no sign means moderate, and a plus sign means heavy.</td></tr>
<tr><td>BKN025 OVC040</td><td>Broken clouds at 2,500 ft AGL and overcast at 4,000 ft AGL. Cloud heights are in hundreds of feet AGL.</td></tr>
<tr><td>18/12</td><td>Temperature 18°C and dew point 12°C. An M prefix means below zero.</td></tr>
<tr><td>A2992</td><td>Altimeter setting 29.92 inches of mercury.</td></tr>
</tbody></table></div></section>

<section><h2>Sky cover and ceilings</h2>
<ul>
<li><strong>SKC or CLR:</strong> clear.</li>
<li><strong>FEW:</strong> few clouds. <strong>SCT:</strong> scattered clouds. Neither is a ceiling.</li>
<li><strong>BKN:</strong> broken. <strong>OVC:</strong> overcast. Both are ceilings.</li>
<li><strong>VV:</strong> vertical visibility into an indefinite ceiling, such as fog.</li>
</ul>
<p>The ceiling is the height above the earth's surface of the lowest layer reported as broken, overcast, or obscuration, and not classified as thin or partial (14 CFR 1.1). For drone pilots, cloud clearance matters: Part 107 requires at least 500 ft below clouds and 2,000 ft horizontally from clouds (14 CFR 107.51(d)).</p></section>

<section><h2>Common weather codes</h2>
<div class="table-wrap"><table><thead><tr><th>Code</th><th>Meaning</th><th>Code</th><th>Meaning</th></tr></thead><tbody>
<tr><td>RA</td><td>Rain</td><td>SN</td><td>Snow</td></tr>
<tr><td>DZ</td><td>Drizzle</td><td>SH</td><td>Showers</td></tr>
<tr><td>TS</td><td>Thunderstorm</td><td>FZ</td><td>Freezing</td></tr>
<tr><td>BR</td><td>Mist (visibility 5/8 SM to 7 SM)</td><td>FG</td><td>Fog (visibility below 5/8 SM)</td></tr>
<tr><td>HZ</td><td>Haze</td><td>FU</td><td>Smoke</td></tr>
</tbody></table></div></section>

<section><h2>Decoding a TAF</h2>
<p>Example: <code>TAF KABC 121720Z 1218/1318 18012KT P6SM SCT040 FM130200 20010KT 5SM -RA BKN020 TEMPO 1304/1308 2SM RA BR OVC010</code></p>
<ul>
<li><strong>121720Z:</strong> issued on the 12th at 17:20 UTC.</li>
<li><strong>1218/1318:</strong> valid from the 12th at 18:00 UTC to the 13th at 18:00 UTC.</li>
<li><strong>FM130200:</strong> a rapid change beginning on the 13th at 02:00 UTC.</li>
<li><strong>TEMPO 1304/1308:</strong> temporary fluctuations between 04:00 and 08:00 UTC on the 13th, each lasting less than an hour and totaling less than half the period.</li>
<li><strong>PROB30 or PROB40:</strong> a 30% or 40% probability of thunderstorms or precipitation events and associated conditions.</li>
<li><strong>BECMG:</strong> a gradual change over the period given.</li>
<li><strong>P6SM:</strong> visibility greater than 6 statute miles.</li>
</ul></section>

<section><h2>Why weather matters for small drones</h2>
<ul>
<li><strong>Visibility:</strong> Part 107 requires at least 3 statute miles of flight visibility from the control station.</li>
<li><strong>Wind and gusts:</strong> gusts and wind shear can exceed a small aircraft's ability to hold position.</li>
<li><strong>Density altitude:</strong> high elevations, low pressure, high temperatures, and high humidity raise density altitude and reduce performance.</li>
<li><strong>Icing and precipitation:</strong> moisture and freezing temperatures can cause ice on propellers, adding weight and reducing thrust.</li>
<li><strong>Thunderstorms:</strong> bring strong gusts, turbulence, and wind shear, even miles from the storm.</li>
</ul></section>
"""
wx_faq = [
 ("What is the difference between a METAR and a TAF?", "A METAR is an hourly observation of current weather at an airport, while a TAF is a forecast of expected conditions within 5 statute miles of an airport."),
 ("What does BKN025 mean in a METAR?", "BKN025 means broken clouds with bases at 2,500 feet above ground level. A broken layer is a ceiling."),
 ("What time zone is used in METARs and TAFs?", "Times in METARs and TAFs are given in Coordinated Universal Time (UTC), marked with a Z."),
]
write("metar-taf-decoder-guide.html", page("metar-taf-decoder-guide", "METAR and TAF Decoder Guide for Part 107 | Part 107 Field Prep",
  "Learn to decode METARs and TAFs for the FAA Part 107 test: time, wind, visibility, weather codes, sky cover and ceilings, temperature, altimeter, FM, TEMPO, and PROB groups.",
  "Weather decoding", "METAR and TAF decoder guide for drone pilots",
  "A plain-language guide to reading aviation weather reports and forecasts, with worked examples of each METAR and TAF group used on the Part 107 knowledge test.", wx, wx_faq))

rid = """
<section><h2>Who must comply with Remote ID</h2>
<p>Since September 16, 2023, no person may operate an unmanned aircraft in U.S. airspace unless the operation meets the Remote ID requirements, except as otherwise authorized. The rule applies to persons operating unmanned aircraft that are registered or required to be registered under part 47 or part 48, and to foreign civil unmanned aircraft operated in the United States (14 CFR 89.101, 89.105). Because aircraft flown under Part 107 must be registered, Remote ID applies to Part 107 operations.</p></section>

<section><h2>Three ways to comply</h2>
<div class="table-wrap"><table><thead><tr><th>Method</th><th>Key requirements</th><th>Rule</th></tr></thead><tbody>
<tr><td>Standard Remote ID</td><td>The aircraft broadcasts Remote ID message elements from takeoff to shutdown. If it stops broadcasting, land as soon as practicable. The equipment must be functional and not disabled.</td><td>89.110</td></tr>
<tr><td>Remote ID broadcast module</td><td>The module broadcasts from takeoff to shutdown, must be checked before takeoff, and the person manipulating the controls must be able to see the aircraft at all times. If it stops broadcasting, land as soon as practicable.</td><td>89.115(a)</td></tr>
<tr><td>FAA-recognized identification area (FRIA)</td><td>Aircraft without Remote ID may fly only if the aircraft and the person manipulating the controls stay within the FRIA and that person can see the aircraft at all times.</td><td>89.115(b)</td></tr>
</tbody></table></div></section>

<section><h2>Registration and serial numbers</h2>
<p>For standard Remote ID, the Certificate of Aircraft Registration must include the serial number of the unmanned aircraft, or the serial number must be given to the FAA in a notice of identification before the operation. For a broadcast module, the registration must include the module's serial number. The aircraft's serial number must be listed on an FAA-accepted declaration of compliance, or the aircraft must be covered by a design or production approval under part 21 and meet the Remote ID requirements.</p></section>

<section><h2>FRIAs</h2>
<p>Only a community-based organization recognized by the FAA and educational institutions, including primary and secondary schools, trade schools, colleges, and universities, may apply to establish a FRIA (14 CFR 89.205).</p></section>

<section><h2>Remote ID and flights over people</h2>
<p>Remote ID also matters for operations over people. Under Categories 1, 2, and 4, sustained flight over open-air assemblies of human beings is allowed only if the operation meets the requirements of standard Remote ID (89.110) or a broadcast module (89.115(a)). Category 3 operations may not be conducted over open-air assemblies at all.</p></section>

<section><h2>ADS-B is not Remote ID</h2>
<p>ADS-B Out equipment cannot be used to comply with Remote ID (14 CFR 89.125). Under Part 107, a small UAS may not operate with ADS-B Out in transmit mode or with a transponder on unless the Administrator authorizes it (14 CFR 107.52, 107.53).</p></section>
"""
rid_faq = [
 ("When did Remote ID become required?", "After September 16, 2023, unmanned aircraft that are registered or required to be registered must comply with Remote ID, unless otherwise authorized."),
 ("Can I fly a drone without Remote ID?", "Only within an FAA-recognized identification area (FRIA), where the aircraft and the person manipulating the controls must stay within the FRIA and that person must be able to see the aircraft at all times, or when the FAA authorizes it."),
 ("What happens if Remote ID stops broadcasting during a flight?", "The person manipulating the flight controls must land the unmanned aircraft as soon as practicable."),
]
write("remote-id-rules.html", page("remote-id-rules", "Remote ID Rules for Drone Pilots (Part 89) | Part 107 Field Prep",
  "Remote ID rules explained for Part 107 drone pilots: standard Remote ID, broadcast modules, FAA-recognized identification areas, serial numbers, and flights over open-air assemblies.",
  "Remote ID", "Remote ID rules for drone pilots",
  "What Remote ID requires, the three ways to comply, what to do if broadcasting stops, and how Remote ID connects to operations over people.", rid, rid_faq))

rec = """
<section><h2>The 24-calendar-month rule</h2>
<p>A remote pilot certificate does not expire, but the privileges do lapse. Under 14 CFR 107.65, a person may not exercise the privileges of a remote PIC unless, within the previous 24 calendar months, that person has done one of the following:</p>
<ul>
<li>Passed an initial aeronautical knowledge test covering the areas of knowledge in 107.73;</li>
<li>Completed recurrent training covering the areas of knowledge in 107.73; or</li>
<li>If the person holds a part 61 pilot certificate (other than a student pilot certificate) and meets the flight review requirements of 61.56, completed training covering the areas of knowledge in 107.74.</li>
</ul></section>

<section><h2>Online recurrent training</h2>
<p>The FAA provides free online recurrent training. Any Part 107 remote pilot can complete the <strong>Part 107 Small UAS Recurrent (ALC-677)</strong> course. Remote pilots who also hold a part 61 certificate with a current flight review can complete the <strong>Part 107 Small UAS Recurrent (ALC-515)</strong> course. Both are taken on the FAA Safety Team (FAASTeam) website.</p>
<p>Before April 6, 2021, remote pilots kept current by passing a recurrent knowledge test at a testing center. Recurrent training replaced that requirement.</p></section>

<section><h2>What recurrent training covers</h2>
<p>Recurrent training covers the 107.73 knowledge areas: regulations, airspace, weather, loading, emergency procedures, crew resource management, radio communications, performance, physiological effects of drugs and alcohol, aeronautical decision-making, airport operations, maintenance and preflight inspection, and night operations.</p></section>

<section><h2>Keeping track</h2>
<ul>
<li>Note the month you passed your initial knowledge test or last completed recurrent training.</li>
<li>Complete recurrent training before 24 calendar months have passed.</li>
<li>Keep your completion certificate with your records.</li>
<li>Keep your remote pilot certificate and identification readily accessible whenever you fly (14 CFR 107.7).</li>
</ul></section>
"""
rec_faq = [
 ("How often do I need Part 107 recurrent training?", "Within the previous 24 calendar months before exercising the privileges of a remote pilot in command."),
 ("Is Part 107 recurrent training free?", "Yes. The FAA offers its online recurrent training courses at no cost."),
 ("Does my Remote Pilot certificate expire?", "The certificate itself does not expire, but you may not exercise remote PIC privileges unless you have met the recency requirement within the previous 24 calendar months."),
]
write("part-107-recurrent-training.html", page("part-107-recurrent-training", "Part 107 Recurrent Training: 24-Month Rule | Part 107 Field Prep",
  "Part 107 recurrent training explained: the 24-calendar-month recency rule in 14 CFR 107.65, the FAA's free online recurrent courses ALC-677 and ALC-515, and what the training covers.",
  "Recurrent training", "Part 107 recurrent training and the 24-month rule",
  "How remote pilots keep their Part 107 privileges current, which free FAA online courses count, and what happens if recency lapses.", rec, rec_faq))
print("guides 2")
