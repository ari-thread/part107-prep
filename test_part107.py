#!/usr/bin/env python3
"""Validate the Part 107 Field Prep question bank, pages, config, and unlock. Run: python3 test_part107.py"""
import html
import json
import re
import subprocess
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SECTIONS = ("regulations", "overpeople", "recurrent", "remoteid", "airspace", "weather", "loading", "operations")
PREFIX = {"regulations": "REG", "overpeople": "OOP", "recurrent": "REC", "remoteid": "RID", "airspace": "AIR", "weather": "WX", "loading": "LOAD", "operations": "OPS"}
ORIGIN = json.loads((ROOT / "site.config.json").read_text())["siteOrigin"].rstrip("/")
PAGES = ["index.html", "part-107-practice-test.html", "part-107-study-guide.html", "part-107-airspace.html",
         "metar-taf-decoder-guide.html", "remote-id-rules.html", "part-107-recurrent-training.html", "sources.html", "unlock.html"]
SEO_SLUGS = ["", "part-107-practice-test", "part-107-study-guide", "part-107-airspace", "part-107-airspace-practice-questions",
             "how-to-read-a-sectional-chart", "sectional-chart-latitude-longitude", "metar-taf-decoder-guide",
             "metar-taf-practice-questions", "metar-decoder", "part-107-weather-minimums", "part-107-density-altitude",
             "density-altitude-calculator", "part-107-load-factor", "part-107-night-operations", "remote-id-rules",
             "part-107-recurrent-training", "part-107-printable-study-sheet", "sources"]
NEW_PAGES = [s + ".html" for s in SEO_SLUGS[1:]]
PAGES = sorted(set(PAGES + NEW_PAGES + ["404.html"]))

def node(code):
    p = subprocess.run(["node", "-e", code], cwd=ROOT, text=True, capture_output=True)
    if p.returncode:
        raise AssertionError(p.stdout + "\n" + p.stderr)
    return json.loads(p.stdout) if p.stdout.strip() else None

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts, self.skip = [], 0
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1
    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

def visible_text(path):
    t = Text()
    t.feed(path.read_text())
    return re.sub(r"\s+", " ", html.unescape(" ".join(t.parts)))

class BankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.q = node("console.log(JSON.stringify(require('./questions.js')))")

    def test_schema(self):
        for q in self.q:
            with self.subTest(id=q.get("id")):
                for key in ("id", "section", "topic", "question", "explanation", "citation"):
                    self.assertIsInstance(q.get(key), str)
                    self.assertTrue(q[key].strip(), key)
                self.assertIn(q["section"], SECTIONS)
                self.assertIsInstance(q.get("free"), bool)
                self.assertEqual(len(q["choices"]), 4)
                self.assertTrue(all(isinstance(c, str) and c.strip() for c in q["choices"]))
                self.assertEqual(len(set(c.strip().lower() for c in q["choices"])), 4)
                self.assertIs(type(q["answerIndex"]), int)
                self.assertIn(q["answerIndex"], range(4))
                self.assertGreaterEqual(len(q["explanation"]), 40)

    def test_answer_key(self):
        for q in self.q:
            correct = q["choices"][q["answerIndex"]].strip().lower()
            self.assertEqual(sum(c.strip().lower() == correct for c in q["choices"]), 1, q["id"])
        spread = Counter(q["answerIndex"] for q in self.q)
        for i in range(4):
            self.assertGreaterEqual(spread[i], len(self.q) * 0.15, f"answer position {i} underused")

    def test_no_duplicates(self):
        ids = [q["id"] for q in self.q]
        self.assertEqual(len(ids), len(set(ids)))
        norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
        texts = [norm(q["question"]) for q in self.q]
        self.assertEqual(len(texts), len(set(texts)))

    def test_counts(self):
        self.assertGreaterEqual(len(self.q), 150)
        for sec in SECTIONS:
            self.assertGreaterEqual(sum(q["section"] == sec for q in self.q), 5, sec)
        free = [q for q in self.q if q["free"]]
        self.assertTrue(25 <= len(free) <= 35, len(free))
        for sec in SECTIONS:
            self.assertGreaterEqual(sum(q["section"] == sec for q in free), 2, sec)

    def test_ids_match_sections(self):
        for q in self.q:
            self.assertTrue(q["id"].startswith(PREFIX[q["section"]] + "-"), q["id"])

    def test_javascript_syntax(self):
        for f in sorted(ROOT.glob("*.js")):
            p = subprocess.run(["node", "--check", str(f)], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, f"{f.name}: {p.stderr}")

    def test_config(self):
        cfg = node("global.window={};require('./config.js');console.log(JSON.stringify(window.P107_CONFIG))")
        self.assertEqual(cfg["price"], 15)
        self.assertEqual(cfg["examQuestions"], 60)
        self.assertEqual(cfg["examMinutes"], 120)
        self.assertEqual(cfg["passPercent"], 70)
        self.assertEqual(set(cfg["sections"]), set(SECTIONS))
        self.assertTrue(cfg["stripe"]["checkoutUrl"].startswith("https://buy.stripe.com/"))
        self.assertTrue(cfg["stripe"]["productId"].startswith("prod_"))
        app = (ROOT / "app.js").read_text() + (ROOT / "unlock.js").read_text()
        self.assertIn('"part107-field-prep-v1"', app)
        self.assertNotIn("epa60", app)

class PageTests(unittest.TestCase):
    def test_files_exist_and_links_resolve(self):
        for name in PAGES + ["app.js", "config.js", "questions.js", "reference.js", "unlock.js", "core.js", "license.js",
                             "styles.css", "pt.css", "sitemap.xml", "robots.txt", "llms.txt", "SOURCES.md", "site.config.json"]:
            self.assertTrue((ROOT / name).exists(), name)
        for name in PAGES:
            s = (ROOT / name).read_text()
            for ref in re.findall(r'(?:src|href)="(\./[^"#?]*)', s):
                target = ROOT / ref[2:]
                if ref.endswith("/"):
                    target = target / "index.html"
                self.assertTrue(target.exists(), f"{name}: {ref}")

    def test_canonicals(self):
        for slug in SEO_SLUGS:
            name = (slug or "index") + ".html"
            s = (ROOT / name).read_text()
            self.assertIn(f'<link rel="canonical" href="{ORIGIN}/{slug}">', s, name)
            self.assertIn(f'<meta property="og:url" content="{ORIGIN}/{slug}">', s, name)
            self.assertNotIn(".html\">", s.split("<body")[0].split("canonical")[1][:120], name)
        self.assertIn('content="noindex"', (ROOT / "unlock.html").read_text())
        for name in PAGES:
            self.assertNotIn("{{ORIGIN}}", (ROOT / name).read_text(), name)

    def test_no_faqpage_jsonld(self):
        for name in PAGES:
            self.assertNotIn("FAQPage", (ROOT / name).read_text(), name)

    def test_jsonld_parses(self):
        for name in PAGES:
            for block in re.findall(r'<script type="application/ld\+json">(.*?)<\/script>', (ROOT / name).read_text(), re.S):
                json.loads(block)

    def test_internal_links_all_pages(self):
        for f in list(ROOT.glob("*.html")) + list(ROOT.glob("embed/*.html")):
            s = f.read_text()
            for ref in re.findall(r'(?:src|href)="(\./[^"#?]*)', s):
                target = ROOT / ref[2:]
                if ref == "./" or ref.endswith("/"):
                    target = ROOT / "index.html"
                self.assertTrue(target.exists(), f"{f.name}: {ref}")
            for ref in re.findall(r'(?:src|href)="(\.\./[^"#?]*)', s):
                self.assertTrue((f.parent / ref).exists(), f"{f.name}: {ref}")

    def test_new_page_questions_are_free_or_original(self):
        bank = {q["id"]: q for q in node("console.log(JSON.stringify(require('./questions.js')))")}
        pro_texts = {q["question"] for q in bank.values() if not q["free"]}
        for name in NEW_PAGES:
            s = (ROOT / name).read_text()
            for qid in re.findall(r"free practice set \(([A-Z]+-\d+)\)", s):
                self.assertTrue(bank[qid]["free"], f"{name}: {qid} is Pro-only")
            for question in re.findall(r"<legend><strong>\d+\. (.*?)</strong></legend>", s):
                self.assertNotIn(html.unescape(question), pro_texts, f"{name}: Pro question published")
            for answer, letter in re.findall(r'data-answer="(\d)".*?<b>Answer: ([A-D])\.', s, re.S):
                self.assertEqual("ABCD"[int(answer)], letter, name)

    def test_sitemap_robots_llms(self):
        locs = [e.text for e in ET.parse(ROOT / "sitemap.xml").getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        self.assertEqual(locs, [f"{ORIGIN}/{s}" for s in SEO_SLUGS])
        self.assertIn(f"Sitemap: {ORIGIN}/sitemap.xml", (ROOT / "robots.txt").read_text())
        llms = (ROOT / "llms.txt").read_text()
        for s in SEO_SLUGS:
            self.assertIn(f"{ORIGIN}/{s}", llms)
        self.assertNotIn("{{ORIGIN}}", llms)

    def test_practice_test_answers_match_bank(self):
        q = {x["question"]: x for x in node("console.log(JSON.stringify(require('./questions.js')))")}
        s = (ROOT / "part-107-practice-test.html").read_text()
        blocks = re.findall(r'<div class="practice-q"><p><strong>\d+\. (.*?)</strong></p>.*?<b>Answer: ([A-D])\. (.*?)</b>', s, re.S)
        free = sum(1 for x in q.values() if x["free"])
        self.assertEqual(len(blocks), free)
        for question, letter, answer in blocks:
            item = q[html.unescape(question)]
            self.assertTrue(item["free"], question)
            self.assertEqual("ABCD"[item["answerIndex"]], letter, question)
            self.assertEqual(item["choices"][item["answerIndex"]], html.unescape(answer), question)

    def test_no_owner_details_or_leftover_branding(self):
        for f in list(ROOT.glob("*.html")) + list(ROOT.glob("*.js")) + [ROOT / "llms.txt", ROOT / "SOURCES.md"]:
            s = f.read_text()
            self.assertNotRegex(s, r"\b609\b|Section 609|EPA 608", f.name)

    def test_indexnow_key_file(self):
        keys = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
        self.assertEqual(len(keys), 1)
        self.assertEqual(keys[0].read_text().strip(), keys[0].stem)

class UnlockTests(unittest.TestCase):
    def test_unlock_flow(self):
        result = node(r'''
const assert = require('assert'), fs = require('fs'), vm = require('vm');
const data = new Map();
const localStorage = { getItem: k => data.has(k) ? data.get(k) : null, setItem: (k, v) => data.set(k, String(v)) };
const mock = require('./license_test_mock.js')({ cs_live_p107buyer: 'prod_VtvhnvxhBKp4to' });
function page(path, files) {
  const elements = {};
  let loc = new URL('https://part107-prep-28h.pages.dev' + path);
  const location = { get protocol(){return loc.protocol;}, get hostname(){return loc.hostname;}, get pathname(){return loc.pathname;},
    get search(){return loc.search;}, get hash(){return loc.hash;}, get href(){return loc.href;} };
  function el(id) {
    if (!elements[id]) elements[id] = { id, hidden: false, textContent: '', innerHTML: '', value: '', dataset: {},
      classList: { add(){}, remove(){}, toggle(){} }, setAttribute(){}, getAttribute(){ return undefined; },
      events: {}, addEventListener(k, f){ this.events[k] = f; }, focus(){} };
    return elements[id];
  }
  el('main').dataset = { store: 'part107-field-prep-v1', productName: 'Part 107 Pro' };
  const document = { getElementById: el, querySelector: s => el(s), querySelectorAll: () => [], body: el('body'), addEventListener(){} };
  const context = { window: { location, localStorage, addEventListener(){}, navigator: { onLine: true }, fetch: mock.fetch }, document, location, localStorage,
    URL, URLSearchParams, atob, TextDecoder, console, history: { replaceState(_, __, u) { loc = new URL(u, loc); }, pushState(){} }, setTimeout, clearTimeout };
  context.window.window = context.window;
  vm.createContext(context);
  for (const f of files) vm.runInContext(fs.readFileSync(f, 'utf8'), context, { filename: f });
  return { el, window: context.window };
}
const tick = () => new Promise(r => setTimeout(r, 20));
(async () => {
  const files = ['config.js', 'core.js', 'license.js', 'unlock.js'];
  const u = page('/unlock.html?session_id=cs_live_p107buyer', files);
  await tick();
  const lic = JSON.parse(data.get('part107-field-prep-v1')).license;
  assert.equal(lic.token, mock.token('prod_VtvhnvxhBKp4to'));
  assert.equal(lic.productId, 'prod_VtvhnvxhBKp4to');
  assert.equal(u.el('unlock-heading').textContent, 'Part 107 Pro is unlocked');
  const L = u.window.EPA_LICENSE, remote = { protocol: 'https:', hostname: 'part107-prep-28h.pages.dev' };
  assert(L.storedLicenseValid(lic, u.window.P107_CONFIG, remote));
  assert(!L.storedLicenseValid({ provider: 'stripe', key: 'cs_live_x', productId: 'prod_VtvAaUCpAzSNlQ' }, u.window.P107_CONFIG, remote));
  data.delete('part107-field-prep-v1');
  page('/unlock.html?session_id=cs_live_fake', files);
  await tick();
  assert.equal(data.has('part107-field-prep-v1'), false);
  assert(L.storedLicenseValid({ provider: 'stripe', key: 'cs_live_p107buyer', productId: u.window.P107_CONFIG.stripe.productId }, u.window.P107_CONFIG, remote));

  const restored = page('/unlock.html', files);
  restored.el('restore-email').value = 'buyer@example.com';
  restored.el('restore-last4').value = '4242';
  await restored.el('email-restore-form').events.submit({ preventDefault(){} });
  assert.equal(JSON.parse(data.get('part107-field-prep-v1')).license.token, lic.token);
  mock.state.offline = true;
  const offline = await L.checkLicense(lic, u.window.P107_CONFIG);
  assert(offline.network && !offline.invalid);
  assert(L.storedLicenseValid(lic, u.window.P107_CONFIG, remote));
  mock.state.offline = false;

  data.delete('part107-field-prep-v1');
  for (const suffix of ['?session_id=', '?session_id=cs_', '?session_id={CHECKOUT_SESSION_ID}']) {
    page('/unlock.html' + suffix, files);
    await tick();
    assert.equal(data.has('part107-field-prep-v1'), false, suffix);
  }
  const legacy = key => ({ provider: 'stripe', key, productId: u.window.P107_CONFIG.stripe.productId, verifiedAt: Date.now() });
  data.set('part107-field-prep-v1', JSON.stringify({ license: legacy('cs_live_fake') }));
  assert(L.storedLicenseValid(legacy('cs_live_fake'), u.window.P107_CONFIG, remote));
  page('/unlock.html', files);
  await tick();
  assert.equal(JSON.parse(data.get('part107-field-prep-v1')).license, null);

  data.set('part107-field-prep-v1', JSON.stringify({ license: legacy('cs_live_p107buyer') }));
  mock.state.offline = true;
  page('/unlock.html', files);
  await tick();
  assert.equal(JSON.parse(data.get('part107-field-prep-v1')).license.key, 'cs_live_p107buyer');
  mock.state.offline = false;
  const migrated = page('/unlock.html', files);
  await tick();
  assert.equal(JSON.parse(data.get('part107-field-prep-v1')).license.token, lic.token);
  assert.equal(migrated.el('unlock-heading').textContent, 'Part 107 Pro is unlocked');
  console.log(JSON.stringify({ ok: true }));
})().catch(e => { console.error(e); process.exit(1); });
''')
        self.assertTrue(result["ok"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
