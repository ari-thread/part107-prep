#!/usr/bin/env python3
"""Build questions.js from the source lists in _q*.py. Correct answer is listed first in the source;
choices are rotated deterministically so the correct answer is spread across A-D."""
import json, glob
G = {}
for f in sorted(glob.glob("_q*.py")):
    src = open(f).read()
    exec(compile(src, f, "exec"), G)
    Q = G["Q"]
prefix = {"regulations": "REG", "overpeople": "OOP", "recurrent": "REC", "remoteid": "RID", "airspace": "AIR", "weather": "WX", "loading": "LOAD", "operations": "OPS"}
counts = {}
out = []
for i, item in enumerate(Q):
    sec = item["section"]
    counts[sec] = counts.get(sec, 0) + 1
    ch = item["choices"]
    assert len(ch) == 4 and len(set(ch)) == 4, item["question"]
    k = (i * 3 + 1) % 4  # position of correct answer
    choices = ch[1:]
    choices.insert(k, ch[0])
    out.append({"id": f"{prefix[sec]}-{counts[sec]:03d}", "section": sec, "topic": item["topic"], "question": item["question"],
                "choices": choices, "answerIndex": k, "explanation": item["explanation"], "citation": item["citation"], "free": item["free"]})
# choose free set: keep flagged, report
body = json.dumps(out, indent=2, ensure_ascii=False)
js = ("// Original FAA Part 107 (UAG) practice questions written by Part 107 Field Prep.\n"
      "// Not copied from the FAA knowledge test. Sources are listed on sources.html.\n"
      '(function (root) {\n  "use strict";\n  const questions = ' + body + ";\n"
      '  if (typeof module !== "undefined" && module.exports) module.exports = questions;\n'
      "  else root.P107_QUESTIONS = questions;\n"
      "})(typeof window !== \"undefined\" ? window : globalThis);\n")
open("questions.js", "w").write(js)
from collections import Counter
print(len(out), counts, "free", sum(o["free"] for o in out), Counter(o["answerIndex"] for o in out))
