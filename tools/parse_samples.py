#!/usr/bin/env python3
"""Parse NMC sample examination text (as extracted from the official PDFs) into structured questions."""
import json, re, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "sources"
FILES = {
    "Q100": "q100_ror_inland-international.webfetch.md",
    "Q300": "q300_rules_of_the_road-inland.webfetch.md",
    "Q301": "q301_rules_of_the_road-inland.webfetch.md",
}
TAG = r"(INLAND ONLY|INTERNATIONAL ONLY|BOTH INTERNATIONAL & INLAND)"

def clean(s):
    s = s.replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s

def parse(code):
    text = (SRC / FILES[code]).read_text()
    # drop illustration pages at the end
    end = text.find("Adapted for testing purposes only")
    body = text if end < 0 else text[:end]
    body = body.replace("\n", " ")
    # remove page headers
    body = re.sub(r"\d+/\d+/\d{4}\s+Q\d+[^C]*?Illustrations: \d+\s*", " ", body)
    starts = [m for m in re.finditer(r"(?:^|\s)(\d{1,2})\.\s+" + TAG + r"\s", body)]
    out = []
    for i, m in enumerate(starts):
        chunk = body[m.end(): starts[i + 1].start() if i + 1 < len(starts) else len(body)]
        num = int(m.group(1)); tag = m.group(2)
        am = re.search(r"Correct answer:\s*([A-D])", chunk)
        if not am:
            out.append({"module": code, "num": num, "error": "no answer", "raw": clean(chunk)}); continue
        qpart = chunk[:am.start()]
        illus = re.search(r"Illustration\s+([A-Z]\d+RR)", qpart)
        if illus:
            qpart = qpart[:illus.start()] + " " + qpart[illus.end():]
        # split choices
        parts = re.split(r"\s(?=[A-D]\.\s)", " " + qpart.strip())
        stem = clean(parts[0])
        choices = []
        for p in parts[1:]:
            mm = re.match(r"([A-D])\.\s+(.*)", p.strip(), re.S)
            if mm: choices.append(clean(mm.group(2)))
        out.append({"module": code, "num": num, "waters": {"INLAND ONLY": "inland", "INTERNATIONAL ONLY": "international", "BOTH INTERNATIONAL & INLAND": "both"}[tag],
                     "question": stem, "choices": choices, "answer": am.group(1), "illustration": illus.group(1) if illus else None})
    return out

if __name__ == "__main__":
    allq = []
    for code in FILES:
        qs = parse(code)
        nums = [q["num"] for q in qs]
        bad = [q for q in qs if q.get("error") or len(q["choices"]) != 4]
        print(code, len(qs), "sequential" if nums == list(range(1, len(qs) + 1)) else nums, "bad", len(bad), "illus", sum(1 for q in qs if q.get("illustration")))
        for b in bad: print("   BAD", json.dumps(b)[:400])
        allq += qs
    (SRC / "parsed_samples.json").write_text(json.dumps(allq, indent=1, ensure_ascii=False))
