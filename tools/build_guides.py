#!/usr/bin/env python3
"""Build the Part 107 study guide, airspace, METAR/TAF, Remote ID, recurrent training, and sources pages."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages_common import page
ROOT = Path(__file__).resolve().parent.parent

def write(name, html):
    (ROOT / name).write_text(html)

# ---------------- Study guide ----------------
sg = """
<section><h2>What the Part 107 test covers</h2>
<p>The FAA knowledge test for a Remote Pilot certificate with a small UAS rating is called <strong>Unmanned Aircraft General – Small (UAG)</strong>. The FAA Airman Knowledge Testing Matrix lists it as 60 questions with 2.0 hours allotted and a passing score of 70. That means 42 correct answers pass. The test uses figures from the Airman Knowledge Testing Supplement FAA-CT-8080-2H, such as sectional chart excerpts and METAR and TAF examples.</p>
<p>Under 14 CFR 107.73, the initial knowledge test and recurrent training cover these areas:</p>
<ol>
<li>Regulations on small UAS rating privileges, limitations, and flight operations</li>
<li>Airspace classification, operating requirements, and flight restrictions</li>
<li>Aviation weather sources and effects of weather on small UAS performance</li>
<li>Small unmanned aircraft loading</li>
<li>Emergency procedures</li>
<li>Crew resource management</li>
<li>Radio communication procedures</li>
<li>Determining the performance of the small unmanned aircraft</li>
<li>Physiological effects of drugs and alcohol</li>
<li>Aeronautical decision-making and judgment</li>
<li>Airport operations</li>
<li>Maintenance and preflight inspection procedures</li>
<li>Operation at night</li>
</ol></section>

<section><h2>Getting the certificate</h2>
<ul>
<li>You must be at least 16 years old and able to read, speak, write, and understand English (14 CFR 107.61).</li>
<li>First-time pilots create an FAA Tracking Number (FTN) in IACRA, schedule the UAG test at an FAA-approved knowledge testing center, and bring a government-issued photo ID.</li>
<li>After passing, you complete FAA Form 8710-13 in IACRA. After the TSA security background check, you can print a temporary certificate, and the permanent certificate arrives by mail.</li>
<li>Part 61 pilots (other than student pilots) with a current flight review may instead complete an online initial training course and apply in person.</li>
<li>If you fail, you must wait 14 calendar days before retesting (14 CFR 107.71). No instructor endorsement is needed to retest.</li>
</ul></section>

<section><h2>Core operating rules</h2>
<div class="table-wrap"><table><thead><tr><th>Rule</th><th>Requirement</th><th>Source</th></tr></thead><tbody>
<tr><td>Aircraft weight</td><td>Less than 55 lb on takeoff, including everything on board or attached</td><td>107.3</td></tr>
<tr><td>Altitude</td><td>400 ft AGL, or within 400 ft of a structure and no more than 400 ft above its top</td><td>107.51(b)</td></tr>
<tr><td>Groundspeed</td><td>No more than 87 knots (100 mph)</td><td>107.51(a)</td></tr>
<tr><td>Visibility</td><td>At least 3 statute miles from the control station</td><td>107.51(c)</td></tr>
<tr><td>Clouds</td><td>At least 500 ft below and 2,000 ft horizontally</td><td>107.51(d)</td></tr>
<tr><td>Visual line of sight</td><td>Unaided vision, except corrective lenses</td><td>107.31</td></tr>
<tr><td>Right of way</td><td>Yield to all aircraft, airborne vehicles, and launch and reentry vehicles</td><td>107.37</td></tr>
<tr><td>Alcohol</td><td>Not within 8 hours of drinking, while under the influence, or at 0.04 BAC or more</td><td>107.27, 91.17</td></tr>
<tr><td>Accident reporting</td><td>Report within 10 calendar days for serious injury, loss of consciousness, or property damage over $500</td><td>107.9</td></tr>
<tr><td>Registration</td><td>Required for aircraft flown under Part 107, including those of 0.55 lb or less</td><td>107.13, 48.15</td></tr>
</tbody></table></div></section>

<section><h2>Night operations</h2>
<p>Since the 2021 rule changes, routine flight at night is allowed without a waiver if two conditions are met: the remote PIC completed an initial knowledge test or training under 107.65 after April 6, 2021, and the aircraft has lighted anti-collision lighting visible for at least 3 statute miles with a flash rate sufficient to avoid a collision. The remote PIC may reduce the intensity of the lights, but may not turn them off.</p>
<p>During civil twilight, the same anti-collision lighting is required. Outside Alaska, civil twilight is the 30 minutes before official sunrise and the 30 minutes after official sunset.</p></section>

<section><h2>Operations over people</h2>
<p>Under 14 CFR 107.39, you may not fly over a human being unless the person is directly participating in the operation, is under a covered structure or inside a stationary vehicle that provides reasonable protection, or the operation meets one of the categories in subpart D:</p>
<ul>
<li><strong>Category 1:</strong> the aircraft weighs 0.55 lb or less throughout the operation and has no exposed rotating parts that would lacerate human skin.</li>
<li><strong>Category 2:</strong> the aircraft would not cause injury worse than a transfer of 11 foot-pounds of kinetic energy, is listed on an FAA-accepted declaration of compliance, and is labeled.</li>
<li><strong>Category 3:</strong> the threshold is 25 foot-pounds. Category 3 may not operate over open-air assemblies, and flight above people is limited to closed- or restricted-access sites where people are on notice, or to operations without sustained flight over people.</li>
<li><strong>Category 4:</strong> the aircraft has an airworthiness certificate issued under part 21 and is operated within its approved limitations.</li>
</ul>
<p>Categories 1, 2, and 4 may fly in sustained flight over open-air assemblies only if the operation meets standard Remote ID or broadcast module requirements.</p></section>

<section><h2>Remote ID and recurrent training</h2>
<p>Since September 16, 2023, drones that are registered or required to be registered must comply with Remote ID, by standard Remote ID, a broadcast module, or flying within an FAA-recognized identification area. See the <a href="./remote-id-rules.html">Remote ID rules guide</a>.</p>
<p>Remote pilots must meet the recency requirement of 14 CFR 107.65 within the previous 24 calendar months, which today means completing the FAA's free online recurrent training. See the <a href="./part-107-recurrent-training.html">recurrent training guide</a>.</p></section>

<section><h2>Airspace, weather, and charts</h2>
<p>Flights in Class B, C, or D airspace, or within the lateral boundaries of the surface area of Class E airspace designated for an airport, need prior ATC authorization (14 CFR 107.41). Many of these authorizations are available in near real time through LAANC. Learn the chart symbols in the <a href="./part-107-airspace.html">Part 107 airspace guide</a>.</p>
<p>Weather questions often ask you to decode a METAR or TAF. Practice with the <a href="./metar-taf-decoder-guide.html">METAR and TAF decoder guide</a>, and remember that high density altitude, caused by high elevation, high temperature, low pressure, or humidity, reduces performance.</p></section>

<section><h2>A study plan</h2>
<ol>
<li>Read 14 CFR part 107 and part 89, subpart B, once through.</li>
<li>Take the free diagnostic in the <a href="./index.html">practice app</a> to find weak areas.</li>
<li>Study airspace symbols and METAR/TAF decoding until they are automatic.</li>
<li>Practice with the <a href="./part-107-practice-test.html">free practice test</a>, reading every explanation.</li>
<li>Take timed 60-question practice exams and aim well above 70% before scheduling the real test.</li>
</ol></section>
"""
sg_faq = [
 ("How many questions are on the Part 107 knowledge test?", "The UAG test has 60 questions, and 2.0 hours are allotted."),
 ("What is the passing score for the Part 107 test?", "The passing score is 70, so at least 42 of 60 questions must be correct."),
 ("How old do I have to be to get a Remote Pilot certificate?", "You must be at least 16 years old."),
 ("Can I fly a drone at night under Part 107?", "Yes. Night flight is allowed if the remote PIC completed an initial knowledge test or training under 107.65 after April 6, 2021, and the aircraft has lighted anti-collision lighting visible for at least 3 statute miles."),
]
write("part-107-study-guide.html", page("part-107-study-guide", "Part 107 Study Guide: FAA Drone Pilot Test | Part 107 Field Prep",
  "Free FAA Part 107 study guide for the Remote Pilot (UAG) knowledge test: test format, eligibility, operating limits, night flying, operations over people, Remote ID, airspace, and a study plan.",
  "Part 107 study guide", "Part 107 study guide for the FAA Remote Pilot test",
  "A free guide to the FAA Part 107 knowledge test: what it covers, how to get certified, the core operating rules, and the 2021 changes for night operations and flights over people.", sg, sg_faq))

# ---------------- Airspace ----------------
air = """
<section><h2>Where Part 107 pilots need ATC authorization</h2>
<p>Under 14 CFR 107.41, no person may operate a small unmanned aircraft in Class B, Class C, or Class D airspace, or within the lateral boundaries of the surface area of Class E airspace designated for an airport, without prior authorization from Air Traffic Control. Flights in Class G airspace do not need ATC authorization, but you still may not interfere with operations and traffic patterns at any airport, heliport, or seaplane base (14 CFR 107.43).</p></section>

<section><h2>Airspace classes and chart symbols</h2>
<div class="table-wrap"><table><thead><tr><th>Airspace</th><th>Typical extent</th><th>Sectional chart depiction</th><th>ATC authorization for Part 107?</th></tr></thead><tbody>
<tr><td>Class B</td><td>Generally surface to 10,000 ft MSL around the busiest airports</td><td>Solid blue lines</td><td>Yes</td></tr>
<tr><td>Class C</td><td>Usually a 5 NM surface area and a 10 NM shelf up to about 4,000 ft above the airport</td><td>Solid magenta lines</td><td>Yes</td></tr>
<tr><td>Class D</td><td>Normally surface to 2,500 ft above airport elevation</td><td>Dashed blue lines; ceiling in a dashed blue box</td><td>Yes</td></tr>
<tr><td>Class E surface area for an airport</td><td>Surface upward</td><td>Dashed magenta lines</td><td>Yes, within its lateral boundaries</td></tr>
<tr><td>Class E starting at 700 ft AGL</td><td>From 700 ft AGL</td><td>Magenta vignette (shaded band)</td><td>No, below 700 ft AGL the airspace is Class G</td></tr>
<tr><td>Class E starting at 1,200 ft AGL</td><td>From 1,200 ft AGL</td><td>Blue vignette</td><td>No, below the floor the airspace is Class G</td></tr>
<tr><td>Class G</td><td>Uncontrolled airspace</td><td>No boundary line of its own</td><td>No</td></tr>
</tbody></table></div>
<p>Charted airspace altitudes are usually in feet MSL, while Part 107 altitude limits are in feet AGL. To compare them, add the ground elevation to your height AGL.</p></section>

<section><h2>Special use airspace and other areas</h2>
<ul>
<li><strong>Prohibited areas</strong> (P- followed by a number) and <strong>restricted areas</strong> (R- followed by a number) require permission from the using or controlling agency (14 CFR 107.45). Restricted areas often contain invisible hazards such as artillery firing or aerial gunnery.</li>
<li><strong>Warning areas</strong> (W-) are similar to restricted areas but extend from 3 NM outward from the U.S. coast.</li>
<li><strong>Military operations areas (MOAs)</strong>, shown with magenta hatched borders, separate military training from IFR traffic. Use extreme caution when they are active.</li>
<li><strong>Alert areas</strong> (A-) mark high volumes of pilot training or unusual aerial activity.</li>
<li><strong>Military training routes</strong> are labeled VR (VFR) or IR (IFR). Four-digit route numbers include segments at or below 1,500 ft AGL.</li>
<li><strong>Temporary flight restrictions (TFRs)</strong> are issued by NOTAM. Check tfr.faa.gov before flying; remote PICs must comply with 14 CFR 91.137 through 91.145 and 99.7.</li>
<li><strong>National security areas</strong> should be avoided voluntarily, and flight there may be temporarily prohibited by NOTAM.</li>
</ul></section>

<section><h2>LAANC and airspace authorizations</h2>
<p>LAANC, the Low Altitude Authorization and Notification Capability, lets drone pilots request airspace authorizations in controlled airspace through FAA-approved UAS service suppliers. Requests at or below the altitudes on the UAS Facility Maps can be approved in near real time. Requests above those altitudes need further coordination, which the FAA reviews.</p>
<p>If LAANC is not available at an airport, Part 107 pilots can apply through the FAA's manual authorization process in FAA DroneZone. An operation that needs both a waiver and an airspace authorization must apply for both through DroneZone.</p></section>

<section><h2>Reading chart scenarios</h2>
<p>On the UAG test, chart questions use sectional chart excerpts from the testing supplement FAA-CT-8080-2H (for example, Figures 20 through 26). Work through each one the same way:</p>
<ol>
<li><strong>Find the location</strong> and note the boundary lines around it. Solid blue means Class B, solid magenta Class C, dashed blue Class D, and dashed magenta a Class E surface area.</li>
<li><strong>Read the altitudes.</strong> A number in a dashed box is the ceiling of Class D airspace in hundreds of feet MSL. Airspace floors and ceilings are shown as stacked numbers, like a fraction.</li>
<li><strong>Check the shading.</strong> A magenta vignette means Class E begins at 700 ft AGL; a blue vignette means it begins at 1,200 ft AGL. Below those floors, the airspace is Class G.</li>
<li><strong>Look for special use airspace</strong> and obstacles. The bold number by an obstacle is its top elevation in MSL; the number in parentheses is its height AGL.</li>
<li><strong>Decide whether authorization is needed</strong> for the altitude and location in the question.</li>
</ol>
<p><strong>Example.</strong> A chart shows a small airport surrounded by a dashed blue line, with “[26]” in a dashed blue box. You plan to fly 1 NM from the airport at 200 ft AGL. The dashed blue line marks Class D airspace with a ceiling of 2,600 ft MSL, so you need prior ATC authorization.</p>
<p><strong>Example.</strong> A site lies inside a magenta vignette but outside any dashed magenta lines, and you plan to fly at 350 ft AGL. Below 700 ft AGL the airspace is Class G, so no ATC authorization is needed.</p></section>
"""
air_faq = [
 ("Do I need permission to fly a drone in Class G airspace?", "No. Part 107 requires prior ATC authorization only in Class B, Class C, or Class D airspace, or within the lateral boundaries of the surface area of Class E airspace designated for an airport."),
 ("What does a dashed magenta line around an airport mean?", "It marks Class E airspace that begins at the surface and is designated for an airport. Part 107 flights within its lateral boundaries need prior ATC authorization."),
 ("What is LAANC?", "LAANC is the FAA system that provides airspace authorizations for drone flights in controlled airspace through approved service suppliers, often in near real time."),
]
write("part-107-airspace.html", page("part-107-airspace", "Part 107 Airspace: Classes, Chart Symbols, and LAANC | Part 107 Field Prep",
  "Part 107 airspace guide: which airspace needs ATC authorization, sectional chart symbols for Class B, C, D, E, and G, special use airspace, LAANC, and how to read chart questions.",
  "Part 107 airspace", "Part 107 airspace and sectional chart guide",
  "Learn which airspace needs ATC authorization, how each class and special use area appears on a sectional chart, how LAANC works, and a step-by-step method for chart questions.", air, air_faq))
print("guides 1")
