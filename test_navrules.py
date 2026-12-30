#!/usr/bin/env python3
"""Validate the Nav Rules Field Prep question bank, pages, config, and unlock. Run: python3 test_navrules.py"""
import json
import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SECTIONS = ("general", "steering", "lights", "sound", "inland")
ORIGIN = json.loads((ROOT / "site.config.json").read_text())["siteOrigin"].rstrip("/")
PAGES = ["index.html", "rules-of-the-road-practice-test.html", "oupv-six-pack-exam-guide.html", "inland-vs-international-rules.html",
         "navigation-lights-and-day-shapes.html", "sound-and-fog-signals.html", "sources.html", "unlock.html", "404.html"]
SEO_SLUGS = ["", "rules-of-the-road-practice-test", "oupv-six-pack-exam-guide", "inland-vs-international-rules",
             "navigation-lights-and-day-shapes", "sound-and-fog-signals", "sources"]

def node(code):
    p = subprocess.run(["node", "-e", code], cwd=ROOT, text=True, capture_output=True)
    if p.returncode:
        raise AssertionError(p.stdout + "\n" + p.stderr)
    return json.loads(p.stdout) if p.stdout.strip() else None

Q = node("console.log(JSON.stringify(require('./questions.js')))")

class Bank(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(len(Q), 209)
        self.assertEqual(sum(q["origin"] == "official" for q in Q), 111)
        self.assertEqual(sum(q["origin"] == "original" for q in Q), 98)
        self.assertGreaterEqual(len(Q), 150)

    def test_fields(self):
        ids = set()
        for q in Q:
            self.assertNotIn(q["id"], ids); ids.add(q["id"])
            self.assertIn(q["section"], SECTIONS)
            self.assertIn(q["waters"], ("inland", "international", "both"))
            self.assertIn(q["origin"], ("official", "original"))
            self.assertEqual(len(q["choices"]), 4, q["id"])
            self.assertEqual(len(set(q["choices"])), 4, q["id"])
            self.assertIn(q["answerIndex"], range(4))
            self.assertTrue(q["explanation"].strip(), q["id"])
            self.assertTrue(q["citation"].strip(), q["id"])
            self.assertRegex(q["citation"], r"Rule|Annex|33 CFR|46 CFR|88\.\d|87\.\d", q["id"])

    def test_official_verbatim(self):
        """Every official site question matches the parsed official sample text, choices, and key."""
        parsed = json.loads((ROOT / "sources" / "parsed_samples.json").read_text())
        self.assertEqual(len(parsed), 150)
        by_id = {f"{p['module']}-{p['num']}": p for p in parsed}
        checked = 0
        for q in Q:
            if q["origin"] != "official":
                continue
            self.assertTrue(q["sourceIds"], q["id"])
            n = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
            keyed = set()
            exact = 0
            for sid in q["sourceIds"]:
                src = by_id[sid]
                self.assertFalse(src.get("illustration"), sid)
                self.assertEqual(n(q["question"]), n(src["question"]), sid)
                # Duplicate printings may list the same choices in a different order.
                n = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
                self.assertEqual(sorted(map(n, q["choices"])), sorted(map(n, src["choices"])), sid)
                keyed.add(n(src["choices"]["ABCD".index(src["answer"])]))
                if q["choices"] == src["choices"] and q["question"] == src["question"]:
                    exact += 1
                    self.assertEqual("ABCD"[q["answerIndex"]], src["answer"], sid)
                checked += 1
            self.assertEqual(len(keyed), 1, q["id"])
            self.assertEqual(n(q["choices"][q["answerIndex"]]), keyed.pop(), q["id"])
            self.assertGreaterEqual(exact, 1, q["id"])
        self.assertGreaterEqual(checked, 111)

    def test_dropped_and_illustration_absent(self):
        report = json.loads((ROOT / "sources" / "build_report.json").read_text())
        banned = set(report["illustration_questions_left_out"])
        for d in report["dropped_after_rule_check"]:
            banned.update(d["ids"])
        used = {sid for q in Q for sid in q["sourceIds"]}
        self.assertFalse(banned & used, banned & used)

    def test_free_spread(self):
        free = Counter(q["section"] for q in Q if q["free"])
        for s in SECTIONS:
            self.assertGreaterEqual(free[s], 8, s)

    def test_answer_positions(self):
        c = Counter(q["answerIndex"] for q in Q)
        for i in range(4):
            self.assertGreater(c[i], len(Q) * 0.15)

class Pages(unittest.TestCase):
    def test_no_leftover_branding(self):
        for name in PAGES + ["app.js", "config.js", "unlock.js", "sw.js", "reference.js", "manifest.webmanifest", "llms.txt"]:
            s = re.sub(r"<!-- Cloudflare Web Analytics -->.*?<!-- End Cloudflare Web Analytics -->", "", (ROOT / name).read_text(), flags=re.S).replace("license.608fieldprep.com", "")  # license service host
            for bad in ("Part 107", "part-107", "part107", "P107", "FAA", "drone", "UAG", "608"):
                self.assertNotIn(bad, s, f"{bad} in {name}")

    def test_seo(self):
        titles, descs, h1s = set(), set(), set()
        for slug in SEO_SLUGS:
            name = (slug or "index") + ".html"
            s = (ROOT / name).read_text()
            t = re.search(r"<title>(.*?)</title>", s).group(1)
            d = re.search(r'<meta name="description" content="(.*?)"', s).group(1)
            h = re.findall(r"<h1[^>]*>(.*?)</h1>", s)
            self.assertEqual(len(h), 1, name)
            self.assertNotIn(t, titles); titles.add(t)
            self.assertNotIn(d, descs); descs.add(d)
            self.assertNotIn(h[0], h1s); h1s.add(h[0])
            self.assertIn(f'<link rel="canonical" href="{ORIGIN}/{slug}">', s, name)
            self.assertIn("og:image", s, name)
            self.assertNotIn("{{ORIGIN}}", s, name)
            for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
                json.loads(block)

    def test_unlock_noindex(self):
        s = (ROOT / "unlock.html").read_text()
        self.assertIn('content="noindex"', s)
        self.assertIn('content="noindex"', (ROOT / "404.html").read_text())

    def test_safety_and_disclaimer(self):
        for name in PAGES:
            if name == "unlock.html":
                continue
            s = (ROOT / name).read_text()
            self.assertIn("navigate a real vessel", s, name)
            self.assertIn("Not affiliated with or endorsed by the U.S. Coast Guard", s, name)

    def test_sitemap_robots(self):
        tree = ET.parse(ROOT / "sitemap.xml")
        locs = [e.text for e in tree.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        self.assertEqual(locs, [f"{ORIGIN}/{s}" for s in SEO_SLUGS])
        self.assertIn(ORIGIN + "/sitemap.xml", (ROOT / "robots.txt").read_text())

    def test_practice_page_answers(self):
        s = (ROOT / "rules-of-the-road-practice-test.html").read_text()
        free = [q for q in Q if q["free"]]
        self.assertEqual(s.count('class="practice-q"'), len(free))
        import html
        for q in free:
            a = q["answerIndex"]
            self.assertIn(html.escape(f"Answer: {'ABCD'[a]}. {q['choices'][a]}", quote=True), s, q["id"])

    def test_internal_links(self):
        for name in PAGES:
            s = (ROOT / name).read_text()
            for href in re.findall(r'href="\./([^"#?]+)', s):
                self.assertTrue((ROOT / href).exists(), f"{name} -> {href}")

class Pro(unittest.TestCase):
    def test_config(self):
        cfg = node("global.window={};require('./config.js');console.log(JSON.stringify(window.NR_CONFIG))")
        self.assertEqual(cfg["price"], 19)
        self.assertEqual(cfg["examQuestions"], 50)
        self.assertEqual(cfg["passPercent"], 90)
        self.assertEqual(cfg["examMinutes"], 210)
        self.assertEqual(cfg["provider"], "stripe")
        self.assertTrue(cfg["stripe"]["checkoutUrl"].startswith("https://buy.stripe.com/"), cfg["stripe"])
        self.assertTrue(cfg["stripe"]["productId"].startswith("prod_"))

    def test_storage_key(self):
        self.assertIn("navrules-field-prep-v1", (ROOT / "app.js").read_text())
        self.assertIn('data-store="navrules-field-prep-v1"', (ROOT / "unlock.html").read_text())

    def test_unlock_logic(self):
        res = node(r'''
const L = require("./license.js");
const cfg = {provider:"stripe", stripe:{productId:"prod_test"}};
(async () => {
  const bad = await L.verify("", cfg, {location:{protocol:"https:", hostname:"example.com"}});
  const plain = await L.verify("unlock", cfg, {location:{protocol:"https:", hostname:"example.com"}});
  // Purchases are verified by the license service; a code alone no longer unlocks.
  const good = await L.verify("cs_live_abc123", cfg, {location:{protocol:"https:", hostname:"example.com"},
    fetch: async () => ({ok:false, status:403, json: async () => ({ok:false, code:"invalid_purchase", error:"no"})})});
  const payload = Buffer.from(JSON.stringify({v:1, product:"prod_test", email:"h", iat:new Date().toISOString(), ref:"m"})).toString("base64url");
  const paid = await L.verify("cs_live_paid123", cfg, {location:{protocol:"https:", hostname:"example.com"},
    fetch: async () => ({ok:true, status:200, json: async () => ({ok:true, product:"prod_test", token:"lic1." + payload + ".sig"})})});
  const offline = await L.verify("cs_live_paid123", cfg, {location:{protocol:"https:", hostname:"example.com"},
    fetch: async () => { throw new Error("offline"); }});
  console.log(JSON.stringify({bad: bad.ok, plain: plain.ok, good: good.ok, paid: paid.ok, offline: offline.ok, offlineNetwork: !!offline.network}));
})();
''')
        self.assertFalse(res["bad"])
        self.assertFalse(res["plain"])
        self.assertFalse(res["good"])
        self.assertTrue(res["paid"])
        self.assertFalse(res["offline"])
        self.assertTrue(res["offlineNetwork"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
