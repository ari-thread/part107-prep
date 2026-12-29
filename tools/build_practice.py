#!/usr/bin/env python3
"""Build part-107-practice-test.html from free questions in the bank."""
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages_common import page, esc
ROOT = Path(__file__).resolve().parent.parent
Q = json.loads(subprocess.run(["node", "-e", "console.log(JSON.stringify(require('../questions.js')))"], cwd=Path(__file__).resolve().parent, capture_output=True, text=True, check=True).stdout)
free = [q for q in Q if q["free"]]
blocks = []
for i, q in enumerate(free, 1):
    opts = "".join(f"<li>{esc(c)}</li>" for c in q["choices"])
    letter = "ABCD"[q["answerIndex"]]
    blocks.append(f'<div class="practice-q"><p><strong>{i}. {esc(q["question"])}</strong></p><ol>{opts}</ol>\n'
                  f'<details><summary>Show answer</summary><p><b>Answer: {letter}. {esc(q["choices"][q["answerIndex"]])}</b></p><p>{esc(q["explanation"])}</p><p class="citation">{esc(q["citation"])}</p></details></div>')
body = ('<section><h2>Practice questions</h2>' + "\n".join(blocks) + "</section>\n"
        '<section><h2>Keep practicing</h2><p>The <a href="./index.html">Part 107 Field Prep app</a> shuffles these free questions, tracks missed questions, and includes a free diagnostic across every topic area. '
        f'Part 107 Field Prep Pro unlocks all {len(Q)} questions, timed 60-question practice exams with a 70% pass mark, and weak-area review.</p>'
        '<p><a class="btn primary" href="./index.html">Open the practice app →</a></p></section>')
faqs = [
 ("Are these the actual FAA Part 107 test questions?",
  "No. The FAA does not publish its knowledge test questions. The questions here are original practice questions written from 14 CFR parts 107 and 89 and FAA study materials."),
 ("How many questions are on the FAA Part 107 knowledge test?",
  "The FAA Airman Knowledge Testing Matrix lists the Unmanned Aircraft General – Small (UAG) test as 60 questions, with 2.0 hours allotted."),
 ("What score do I need to pass the Part 107 test?",
  "The passing score for the UAG test is 70, which means at least 42 of the 60 questions must be answered correctly."),
 ("Can I retake the Part 107 test if I fail?",
  "Yes. An applicant who fails the knowledge test may not reapply for the test for 14 calendar days after failing, and no instructor endorsement is required to retest."),
]
out = page("part-107-practice-test", "Free Part 107 Practice Test with Answers | Part 107 Field Prep",
  f"Take a free FAA Part 107 practice test for the Remote Pilot certificate. {len(free)} original questions with answers explained and sourced from FAA rules.",
  "Free Part 107 practice test", "Free Part 107 practice test with answers",
  f"{len(free)} original questions covering Part 107 regulations, operations over people, Remote ID, recurrent training, airspace, weather, loading, and operations. Choose an answer, then open each question to see the explanation and its source.",
  body, faqs)
(ROOT / "part-107-practice-test.html").write_text(out)
print("practice page:", len(free), "questions")
