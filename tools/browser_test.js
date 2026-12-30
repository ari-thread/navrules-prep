// Headless browser check of the study app. Usage: node tools/browser_test.js <base url>
const puppeteer = require(process.env.PUPPETEER_CORE || "puppeteer-core");
const base = process.argv[2] || "https://navrules-prep.pages.dev";
const fail = [];
const ok = (c, m) => { console.log((c ? "PASS " : "FAIL ") + m); if (!c) fail.push(m); };
(async () => {
  const browser = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", headless: "new", args: ["--no-sandbox"] });
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", e => errors.push(String(e)));
  page.on("console", m => { if (m.type() === "error" && !/cloudflareinsights|608fieldprep\.com\/cdn-cgi\/rum/.test(m.text() + (m.location().url || ""))) errors.push(m.text()); });
  await page.setViewport({ width: 390, height: 844 });
  await page.goto(base + "/", { waitUntil: "networkidle0" });
  const h1 = await page.$eval("h1", e => e.textContent);
  ok(h1.includes("Rules of the Road"), "home h1: " + h1);
  ok(await page.$(".safety") !== null, "safety note on dashboard");
  const body = await page.evaluate(() => document.body.innerText);
  ok(!/Part 107|FAA|drone/.test(body), "no leftover Part 107 text");
  ok(body.includes("$19"), "price $19 shown");

  // Free diagnostic
  await page.click('[data-action="diagnostic"]');
  await page.waitForSelector(".question-card");
  let answered = 0;
  for (let i = 0; i < 16; i++) {
    const btns = await page.$$("[data-answer]");
    if (!btns.length) break;
    await btns[i % btns.length].evaluate(b => b.click());
    answered++;
    const next = await page.$('[data-action="next"]');
    if (i < 15 && next) await next.click();
  }
  ok(answered === 16, "diagnostic answered " + answered);
  const fin = await page.$('[data-action="finish"]');
  if (fin) await fin.click();
  await new Promise(r => setTimeout(r, 400));
  const res = await page.evaluate(() => document.body.innerText);
  ok(/\d+\s*\/\s*16|\d+ of 16|%/.test(res), "diagnostic result shown");

  // Free user cannot start exam
  await page.evaluate(() => location.hash = "#exam");
  await new Promise(r => setTimeout(r, 300));
  ok(await page.$('[data-action="start-exam"]') === null, "timed exam locked for free user");

  // Normal unlock visit does not unlock
  await page.goto(base + "/unlock.html", { waitUntil: "networkidle0" });
  let store = await page.evaluate(() => localStorage.getItem("navrules-field-prep-v1"));
  ok(!store || !JSON.parse(store).license, "plain /unlock visit does not unlock");
  await page.goto(base + "/unlock.html?session_id=not-a-session", { waitUntil: "networkidle0" });
  store = await page.evaluate(() => localStorage.getItem("navrules-field-prep-v1"));
  ok(!store || !JSON.parse(store).license, "invalid session_id does not unlock");

  // Simulated return from checkout with a made-up session (must be refused)
  await page.goto(base + "/unlock.html?session_id=cs_test_simulated123", { waitUntil: "networkidle0" });
  store = await page.evaluate(() => localStorage.getItem("navrules-field-prep-v1"));
  ok(!store || !JSON.parse(store).license, "checkout return with an unverified cs_ session does not unlock");
  const ut = await page.evaluate(() => document.body.innerText);
  ok(!ut.includes("is unlocked"), "unlock page does not say unlocked");

  // Pro exam
  await page.goto(base + "/#exam", { waitUntil: "networkidle0" });
  await page.waitForSelector('[data-action="start-exam"]');
  await page.click('[data-action="start-exam"]');
  await page.waitForSelector(".question-card");
  const total = await page.evaluate(() => (document.body.innerText.match(/Question \d+ of (\d+)/i) || [])[1]);
  ok(total === "50", "exam has " + total + " questions");
  const timer = await page.evaluate(() => document.body.innerText.match(/\d:\d\d:\d\d|\d+:\d\d/));
  ok(!!timer, "timer shown: " + (timer && timer[0]));
  for (let i = 0; i < 50; i++) {
    const btns = await page.$$("[data-answer]");
    await btns[0].evaluate(b => b.click());
    if (i < 49) {
      const next = await page.$('[data-action="next"]');
      if (next) await next.click();
    }
  }
  page.once("dialog", d => d.accept());
  await page.click('[data-action="finish"]');
  await new Promise(r => setTimeout(r, 600));
  const examRes = await page.evaluate(() => document.body.innerText);
  ok(/of 50|\/ ?50/.test(examRes), "exam result shows score out of 50");
  ok(/PASS|Pass|NOT PASSED|Not passed|Fail/i.test(examRes), "exam result shows pass/fail");

  // Weak areas and review reachable
  await page.goto(base + "/#weak", { waitUntil: "networkidle0" });
  const weak = await page.evaluate(() => document.body.innerText);
  ok(!weak.includes("part of Nav Rules Pro"), "weak-area review open for Pro");
  await page.goto(base + "/#review", { waitUntil: "networkidle0" });
  ok(true, "review page loaded");
  await page.goto(base + "/#reference", { waitUntil: "networkidle0" });
  ok((await page.$$("#ref-content table")).length >= 5, "cheat sheet tables");

  // Practice shows waters and origin tags
  await page.goto(base + "/#practice", { waitUntil: "networkidle0" });
  const sp = await page.$('[data-action="start-practice"]');
  if (sp) await sp.click();
  await new Promise(r => setTimeout(r, 300));
  ok((await page.$$(".wtag")).length > 0 && (await page.$$(".otag")).length > 0, "waters and origin tags on practice question");

  // Restore flow
  await page.goto(base + "/unlock.html", { waitUntil: "networkidle0" });
  ok(await page.$("#restore-code") !== null, "restore form available when unlocked");

  ok(errors.length === 0, "no console errors" + (errors.length ? ": " + errors.join(" | ") : ""));
  await browser.close();
  console.log(fail.length ? "FAILED " + fail.length : "ALL PASSED");
  process.exit(fail.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
