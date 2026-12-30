import html, json

def esc(s):
    return html.escape(s, quote=True)

SITE = "Nav Rules Field Prep"
NAV = [("./rules-of-the-road-practice-test.html", "Practice test"),
       ("./oupv-six-pack-exam-guide.html", "Exam guide"),
       ("./inland-vs-international-rules.html", "Inland vs International"),
       ("./navigation-lights-and-day-shapes.html", "Lights & shapes"),
       ("./sound-and-fog-signals.html", "Sound signals"),
       ("./index.html", "Study app")]

PAGES = [
    ("", "Study app"),
    ("rules-of-the-road-practice-test", "Free Rules of the Road practice test with answers"),
    ("oupv-six-pack-exam-guide", "Rules of the Road exam guide for OUPV and deck credentials"),
    ("inland-vs-international-rules", "Inland vs International Rules of the Road"),
    ("navigation-lights-and-day-shapes", "Navigation lights and day shapes"),
    ("sound-and-fog-signals", "Sound signals and fog signals"),
    ("sources", "Sources"),
]

MORE = """<section><h2>More Rules of the Road study pages</h2><ul>
<li><a href="./index.html">Nav Rules Field Prep study app</a></li>
<li><a href="./rules-of-the-road-practice-test.html">Free Rules of the Road practice test with answers</a></li>
<li><a href="./oupv-six-pack-exam-guide.html">Rules of the Road exam guide</a></li>
<li><a href="./inland-vs-international-rules.html">Inland vs International Rules of the Road</a></li>
<li><a href="./navigation-lights-and-day-shapes.html">Navigation lights and day shapes</a></li>
<li><a href="./sound-and-fog-signals.html">Sound signals and fog signals</a></li>
<li><a href="./sources.html">Sources</a></li>
</ul></section>"""

SAFETY = '<p class="safety"><strong>Exam study only.</strong> This site is for studying for Coast Guard exams. Never use it to navigate a real vessel. Use the official Navigation Rules and current charts. Nav Rules Field Prep is not affiliated with or endorsed by the U.S. Coast Guard.</p>'

def faq_html(faqs):
    if not faqs:
        return ""
    return '<section class="faq"><h2>Frequently asked questions</h2>' + "".join(
        f"<details open><summary>{esc(q)}</summary><p>{a}</p></details>" for q, a in faqs) + "</section>"

def strip_tags(s):
    import re
    return html.unescape(re.sub("<[^>]+>", "", s))

def page(slug, title, desc, kicker, h1, lede, body, faqs=(), robots="index, follow"):
    url = "{{ORIGIN}}/" + slug
    graph = [{
        "@type": "Article", "headline": h1, "description": desc, "mainEntityOfPage": url, "url": url,
        "datePublished": "2026-12-30", "dateModified": "2026-12-30", "inLanguage": "en",
        "author": {"@type": "Organization", "name": SITE, "url": "{{ORIGIN}}/"},
        "publisher": {"@type": "Organization", "name": SITE, "url": "{{ORIGIN}}/"}}]
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False).replace("</", "<\\/")
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    canon = "" if robots.startswith("noindex") else f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#0b1c2c">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:image" content="{{{{ORIGIN}}}}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="./favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="./styles.css">
<link rel="stylesheet" href="./pt.css">
<script type="application/ld+json">
{ld}
</script>
{canon}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="topbar"><div class="top-inner" style="padding-bottom:10px"><a class="brand" href="./index.html"><span class="brand-mark">NR</span><span>NAV RULES PREP</span></a><nav class="main-nav" aria-label="Rules of the Road pages">{nav}</nav></div></header>
<main class="guide" id="main">
<p class="kicker">{esc(kicker)}</p>
<h1>{esc(h1)}</h1>
<p class="lede">{lede}</p>
{SAFETY}
{body}
{faq_html(faqs)}
{MORE}
</main>
<footer class="footer"><p>Independent study aid. Not affiliated with or endorsed by the U.S. Coast Guard or the National Maritime Center. For exam study only; never use this site to navigate a real vessel. <a href="./sources.html">Sources, last checked December 30, 2026</a>.</p></footer>
  <!-- Cloudflare Web Analytics -->
  <script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "f214527b45974b1ab347b07a97c5fcac", "send": {{"to": "https://608fieldprep.com/cdn-cgi/rum?"}}}}' crossorigin="anonymous"></script>
  <!-- End Cloudflare Web Analytics -->
</body>
</html>
"""
