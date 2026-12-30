#!/usr/bin/env python3
"""Build questions.js from the parsed official NMC sample questions plus the original questions.
Official questions are copied verbatim from sources/parsed_samples.json (produced by tools/parse_samples.py).
Duplicates across modules are kept once. Illustration questions and questions that failed the rule check are left out."""
import json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from official_meta import M, DROP, ALIAS

parsed = json.loads((ROOT / "sources" / "parsed_samples.json").read_text())

def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

groups, order = {}, []
illus = []
for q in parsed:
    if q.get("illustration"):
        illus.append(f"{q['module']}-{q['num']}")
        continue
    k = (norm(q["question"]), tuple(sorted(norm(c) for c in q["choices"])))
    if k not in groups:
        groups[k] = []
        order.append(k)
    groups[k].append(q)

out = []
dropped = []
for k in order:
    g = groups[k]
    q = g[0]
    key = f"{q['module']}-{q['num']}"
    ids = [f"{x['module']}-{x['num']}" for x in g]
    if key in DROP:
        dropped.append({"ids": ids, "reason": DROP[key]})
        continue
    meta_key = key if key in M else ALIAS[key]
    section, citation, explanation = M[meta_key]
    waters = sorted(set(x["waters"] for x in g))
    waters = waters[0] if len(waters) == 1 else "both"
    ans = "ABCD".index(q["answer"])
    out.append({
        "id": "NMC-" + key.replace("-", ""),
        "section": section, "topic": None, "waters": waters,
        "question": q["question"], "choices": q["choices"], "answerIndex": ans,
        "explanation": explanation, "citation": citation,
        "origin": "official", "sourceIds": ids,
    })

G = {}
exec((ROOT / "questions_src" / "original_questions.py").read_text(), G)
counts = {}
originals = []
for i, o in enumerate(G["O"]):
    ch = o["choices"]
    assert len(ch) == 4 and len(set(ch)) == 4, o["question"]
    kpos = (i * 3 + 1) % 4
    choices = ch[1:]
    choices.insert(kpos, ch[0])
    counts[o["section"]] = counts.get(o["section"], 0) + 1
    originals.append({
        "id": f"NR-{o['section'][:3].upper()}-{counts[o['section']]:03d}",
        "section": o["section"], "topic": o["topic"], "waters": o["waters"],
        "question": o["question"], "choices": choices, "answerIndex": kpos,
        "explanation": o["explanation"], "citation": o["citation"],
        "origin": "original", "sourceIds": [],
    })

# topic for official questions: use the rule family from the citation
def topic_for(c):
    m = re.search(r"Rule (\d+)", c)
    if "88." in c: return "Pilot Rules (Annex V)"
    if "87." in c: return "Distress signals"
    if not m: return "General"
    n = int(m.group(1))
    names = {1: "Application", 2: "Responsibility", 3: "Definitions", 5: "Look-out", 6: "Safe speed", 7: "Risk of collision", 8: "Action to avoid collision", 9: "Narrow channels", 10: "Traffic separation schemes", 12: "Sailing vessels", 13: "Overtaking", 14: "Head-on situation", 15: "Crossing situation", 17: "Stand-on vessel", 18: "Responsibilities between vessels", 19: "Restricted visibility", 20: "Lights and shapes application", 21: "Light definitions", 23: "Power-driven vessels", 24: "Towing and pushing", 25: "Sailing vessels", 26: "Fishing vessels", 27: "Not under command / restricted maneuverability", 28: "Constrained by draft", 32: "Sound signal definitions", 33: "Sound signal equipment", 34: "Maneuvering and warning signals", 35: "Restricted visibility signals", 36: "Signals to attract attention", 37: "Distress signals"}
    return names.get(n, f"Rule {n}")
for x in out:
    x["topic"] = topic_for(x["citation"])

allq = out + originals
# Free set: spread across sections, mix of official and original.
free_ids = set()
for sec in ["general", "steering", "lights", "sound", "inland"]:
    pool = [x for x in allq if x["section"] == sec]
    off = [x for x in pool if x["origin"] == "official"]
    org = [x for x in pool if x["origin"] == "original"]
    pick = off[:6] + org[:6]
    if len(pick) < 10:
        pick += [x for x in pool if x not in pick][:10 - len(pick)]
    free_ids.update(x["id"] for x in pick[:12])
for x in allq:
    x["free"] = x["id"] in free_ids

body = json.dumps(allq, indent=1, ensure_ascii=False)
js = ("// Nav Rules Field Prep practice questions.\n"
      "// origin 'official': verbatim from U.S. Coast Guard National Maritime Center sample examinations (Q100, Q300, Q301).\n"
      "// origin 'original': written for this site from the cited rule text.\n"
      '(function (root) {\n  "use strict";\n  const questions = ' + body + ";\n"
      '  if (typeof module !== "undefined" && module.exports) module.exports = questions;\n'
      "  else root.NR_QUESTIONS = questions;\n"
      "})(typeof window !== \"undefined\" ? window : globalThis);\n")
(ROOT / "questions.js").write_text(js)
report = {"parsed": len(parsed), "illustration_questions_left_out": illus, "unique_text_questions": len(order),
          "dropped_after_rule_check": dropped, "official_kept": len(out), "original": len(originals), "total": len(allq),
          "free": sum(x["free"] for x in allq)}
(ROOT / "sources" / "build_report.json").write_text(json.dumps(report, indent=1))
print(json.dumps(report, indent=1))
from collections import Counter
print(Counter(x["section"] for x in allq), Counter(x["waters"] for x in allq), Counter(x["answerIndex"] for x in allq))
