#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages_common import page
ROOT = Path(__file__).resolve().parent.parent
SOURCES = [
 ("eCFR, 14 CFR Part 107, Small Unmanned Aircraft Systems", "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107"),
 ("eCFR, 14 CFR Part 89, Remote Identification of Unmanned Aircraft", "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89"),
 ("eCFR, 14 CFR 91.17, Alcohol or drugs", "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-91/subpart-A/section-91.17"),
 ("eCFR, 14 CFR 48.15, Requirement to register", "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-48/section-48.15"),
 ("eCFR, 14 CFR 1.1, General definitions", "https://www.ecfr.gov/current/title-14/chapter-I/subchapter-A/part-1/section-1.1"),
 ("FAA, Become a Certificated Remote Pilot", "https://www.faa.gov/uas/commercial_operators/become_a_drone_pilot"),
 ("FAA, Airman Knowledge Testing Matrix (UAG: 60 questions, 2.0 hours, passing score 70)", "https://www.faa.gov/training_testing/testing/testing_matrix"),
 ("FAA, Remote Pilot – Small Unmanned Aircraft Systems Airman Certification Standards", "https://www.faa.gov/training_testing/testing/acs"),
 ("FAA, Remote Pilot – Small Unmanned Aircraft Systems Study Guide (FAA-G-8082-22)", "https://www.faa.gov/regulations_policies/handbooks_manuals/aviation"),
 ("FAA, Airman Knowledge Testing Supplement for Sport Pilot, Recreational Pilot, Remote Pilot, and Private Pilot (FAA-CT-8080-2H)", "https://www.faa.gov/training_testing/testing/supplements"),
 ("FAA, Remote Identification of Drones", "https://www.faa.gov/uas/getting_started/remote_id"),
 ("FAA, UAS Data Exchange (LAANC)", "https://www.faa.gov/uas/getting_started/laanc"),
 ("FAA, Part 107 Airspace Authorizations", "https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations"),
 ("FAA, Certificated Remote Pilots including Commercial Operators", "https://www.faa.gov/uas/commercial_operators"),
 ("FAA, Operations Over People General Overview", "https://www.faa.gov/uas/commercial_operators/operations_over_people"),
 ("FAA, UAS Facility Maps", "https://www.faa.gov/uas/commercial_operators/uas_facility_maps"),
]
items = "\n".join(f'<li><a href="{u}" rel="noopener noreferrer" target="_blank">{t}</a></li>' for t, u in SOURCES)
body = f"""<section><p>The practice questions, explanations, and study pages on this site were checked against these FAA and federal sources in December 2026. Regulations can change, so check the current rules on eCFR and faa.gov before flying.</p><ul>
{items}
</ul></section>
<section><p>All practice questions are original and were not copied from the FAA knowledge test. References to figures in the testing supplement FAA-CT-8080-2H are by figure number only; no supplement images are reproduced here.</p></section>"""
(ROOT / "sources.html").write_text(page("sources", "Sources | Part 107 Field Prep", "FAA and federal sources used for the Part 107 Field Prep practice questions and study guides.",
  "Sources", "Sources", "Where the facts on this site come from.", body))
(ROOT / "SOURCES.md").write_text("# Sources\n\n" + "\n".join(f"- {t}: {u}" for t, u in SOURCES) + "\n\nAll practice questions are original. Testing supplement figures are referenced by number only.\n")
print("sources")
