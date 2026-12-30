#!/usr/bin/env python3
"""Generate the static study pages from the question bank and original diagrams."""
import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pages_common import page, esc
import diagrams

ROOT = Path(__file__).resolve().parent.parent
Q = json.loads(subprocess.check_output(["node", "-e", "console.log(JSON.stringify(require('./questions.js')))"], cwd=ROOT))
N = len(Q)
OFF = sum(1 for q in Q if q["origin"] == "official")
ORIG = N - OFF
FREE = [q for q in Q if q["free"]]
LETTERS = "ABCD"
NMC = '<a href="https://www.dco.uscg.mil/nmc/examinations/" rel="noopener noreferrer" target="_blank">National Maritime Center examinations page</a>'

def waters(w):
    return {"inland": "Inland only", "international": "International only"}.get(w, "Inland &amp; International")

def origin(q):
    if q["origin"] == "official":
        return "Official NMC sample question (" + ", ".join(q["sourceIds"]) + ")"
    return "Written for this site"

def qblock(i, q):
    lis = "".join(f"<li>{esc(c)}</li>" for c in q["choices"])
    a = q["answerIndex"]
    return (f'<div class="practice-q"><p><strong>{i}. {esc(q["question"])}</strong></p>'
            f'<p class="fine">{waters(q["waters"])} · {origin(q)}</p>'
            f'<ol type="A">{lis}</ol>'
            f'<details><summary>Show answer</summary><p><b>Answer: {LETTERS[a]}. {esc(q["choices"][a])}</b></p>'
            f'<p>{esc(q["explanation"])}</p><p class="fine">Source: {esc(q["citation"])}</p></details></div>')

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-wrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def practice():
    order = ["general", "steering", "lights", "sound", "inland"]
    names = {"general": "General and definitions", "steering": "Steering and sailing rules", "lights": "Lights and shapes",
             "sound": "Sound and fog signals", "inland": "Inland-only rules"}
    body = [f"<section><p>This free practice test has {len(FREE)} questions from the study app's free set. "
            f"The full bank has {N} questions: {OFF} official questions from the Coast Guard's published sample examinations, used word for word, and {ORIG} questions written for this site from the rule text. "
            f"The official questions are published free by the Coast Guard on the {NMC}. Questions that depend on an official illustration are not included, because those illustration pages say further reproduction is prohibited without permission.</p>"
            "<p>Each question is tagged Inland only, International only, or Inland &amp; International, and is marked as an official sample question or written for this site.</p></section>"]
    i = 0
    for sec in order:
        qs = [q for q in FREE if q["section"] == sec]
        if not qs:
            continue
        body.append(f"<section><h2>{names[sec]}</h2>")
        for q in qs:
            i += 1
            body.append(qblock(i, q))
        body.append("</section>")
    body.append('<section><h2>Keep practicing</h2><p>The <a href="./index.html">study app</a> has a free 16-question diagnostic and these free practice questions with instant feedback. '
                f'Nav Rules Pro ($19, one payment) unlocks all {N} questions in the app, unlimited timed 50-question practice exams, weak-area review, and missed-question review.</p></section>')
    return page("rules-of-the-road-practice-test",
        "Free Rules of the Road Practice Test with Answers | Nav Rules Field Prep",
        f"Free Rules of the Road practice test: {len(FREE)} questions with answers and explanations, including official Coast Guard sample questions, tagged Inland or International.",
        "Free practice test", "Free Rules of the Road Practice Test with Answers",
        f"{len(FREE)} free practice questions on the Inland and International Navigation Rules. Choose an answer, then open Show answer to see the explanation and the rule.",
        "".join(body))

def guide():
    body = "<section><h2>Rules of the Road exam modules</h2><p>The National Maritime Center Deck and Engineering Guide (August 2014) lists these Rules of the Road modules. Each module has 50 questions. The guide says the mariner must complete each module within three and a half hours.</p>" + table(
        ["Module", "Questions", "Passing score"], [
        ["Q100 Rules of the Road: Inland and International", "50", "90"],
        ["Q300 Rules of the Road: Inland", "50", "90"],
        ["Q301 Rules of the Road: Inland (Limited Operator Uninspected Passenger Vessel)", "50", "80"],
        ["Q450 Navigation and Rules of the Road (Able Seaman)", "50", "70"]]) + """<p>Exam content varies by credential. Which Rules of the Road module you take depends on the credential and route. For example, the guide notes that Inland Rules of the Road modules result in a geographic COLREGS limitation on the credential. Check the module list for your credential and your Approval to Test letter.</p>
<p>A passing score of 90 on a 50-question module means 45 correct answers. This site's timed practice exams use 50 questions, a 3.5-hour timer, and a 90% pass mark, matching the Q100 and Q300 modules.</p></section>
<section><h2>What the exam covers</h2><p>Rules of the Road questions come from the Navigation Rules: the Inland Navigation Rules in 33 CFR Part 83 and its annexes, and the International Regulations for Preventing Collisions at Sea, 1972 (COLREGs). The main groups are:</p><ul>
<li><a href="./inland-vs-international-rules.html">Where the Inland and International Rules differ</a>, such as meeting and overtaking signals and the downbound vessel on the Great Lakes and Western Rivers.</li>
<li>Steering and sailing rules: look-out, safe speed, risk of collision, narrow channels, meeting, crossing, and overtaking.</li>
<li><a href="./navigation-lights-and-day-shapes.html">Navigation lights and day shapes</a>.</li>
<li><a href="./sound-and-fog-signals.html">Sound signals, including fog signals</a>.</li>
</ul></section>
<section><h2>Official sample examinations</h2><p>The Coast Guard no longer publishes the examination questions themselves. Its examinations FAQ says that, under Section 315 of the Coast Guard Authorization Act of 2015, the Coast Guard ceased public disclosure of examination questions and illustrations, and instead provides sample examinations. Those sample examinations are free on the """ + NMC + f""".</p>
<p>This site includes {OFF} questions from the Q100, Q300, and Q301 sample examinations, word for word. Each official question was checked against the current rule text, and two were left out because the keyed answer conflicts with the current rules. Questions that need an illustration were left out.</p></section>
<section><h2>How to study</h2><ol>
<li>Read the <a href="./inland-vs-international-rules.html">Inland vs International differences</a> and note which module you are taking.</li>
<li>Learn the <a href="./navigation-lights-and-day-shapes.html">lights and day shapes</a> and the <a href="./sound-and-fog-signals.html">sound signals</a>.</li>
<li>Take the free 16-question diagnostic in the <a href="./index.html">study app</a> to see which topic needs work.</li>
<li>Work through the <a href="./rules-of-the-road-practice-test.html">free practice test</a>, reading the cited rule for any question you miss.</li>
</ol></section>"""
    faqs = [
        ("How many questions are on the Rules of the Road exam?", "The NMC Deck and Engineering Guide lists 50 questions for each Rules of the Road module: Q100, Q300, Q301, and Q450."),
        ("What score do I need to pass the Rules of the Road exam?", "The guide lists a passing score of 90 for Q100 and Q300, 80 for Q301 (Limited OUPV), and 70 for Q450 (Able Seaman). Exam content varies by credential."),
        ("How long is a Rules of the Road exam module?", "The guide says the mariner must complete each module within three and a half hours."),
    ]
    return page("oupv-six-pack-exam-guide",
        "Rules of the Road Exam Guide: Questions and Passing Scores | Nav Rules Field Prep",
        "Rules of the Road exam guide for OUPV, Six-Pack, and deck credentials: 50 questions per module, passing scores of 90, 80, or 70, and a 3.5-hour limit, from the NMC guide.",
        "Exam guide", "Rules of the Road Exam Guide",
        "The Coast Guard Rules of the Road modules have 50 questions each. The NMC Deck and Engineering Guide lists a passing score of 90 for Q100 and Q300, 80 for Q301 (Limited OUPV), and 70 for Q450 (Able Seaman). Exam content varies by credential.",
        body, faqs)

def inland():
    rows = [
        ["Meeting and crossing signals", "One short blast means “I intend to leave you on my port side”; two short blasts mean “I intend to leave you on my starboard side.” The other vessel answers with the same signal if in agreement. Inland Rule 34(a).",
         "One short blast means “I am altering my course to starboard”; two short blasts mean “I am altering my course to port.” International Rule 34(a)."],
        ["Signal lights", "The maneuvering light may be an all-round white or yellow light, visible at least 2 miles. Inland Rule 34(b).",
         "The maneuvering light is an all-round white light, visible at least 5 miles. International Rule 34(b)."],
        ["Overtaking signals", "When in sight of one another (not limited to narrow channels): one short blast to overtake on the other vessel's starboard side; two short blasts to overtake on her port side. The vessel being overtaken sounds a similar signal if in agreement. Inland Rule 34(c).",
         "In a narrow channel or fairway when the vessel being overtaken must take action: two prolonged blasts followed by one short blast to overtake on her starboard side; two prolonged followed by two short to overtake on her port side. Agreement is one prolonged, one short, one prolonged and one short blast. International Rule 34(c)."],
        ["Downbound vessel with a following current", "On the Great Lakes, Western Rivers, or waters specified by the Secretary, a power-driven vessel proceeding downbound with a following current has the right-of-way over an upbound vessel. Inland Rules 9(a)(ii) and 14(d).",
         "No such provision. International Rules 9(a) and 14(a)."],
        ["Crossing a river", "On the Great Lakes, Western Rivers, or water specified by the Secretary, a power-driven vessel crossing a river keeps out of the way of a power-driven vessel ascending or descending the river. Inland Rule 15(b).",
         "No such provision. International Rule 15."],
        ["Head-on situation", "“Unless otherwise agreed,” each vessel alters to starboard. Inland Rule 14(a).", "Each vessel alters to starboard so that each passes on the port side of the other. International Rule 14(a)."],
        ["Pushing ahead or towing alongside", "Two towing lights in a vertical line, and no sternlight, except for a composite unit. Inland Rule 24(c). On the Western Rivers (except below the Huey P. Long Bridge) the two masthead lights are not required. Inland Rule 24(j).",
         "Two masthead lights in a vertical line, sidelights, and a sternlight. International Rule 24(c)."],
        ["Vessel pushed ahead or towed alongside", "A vessel being pushed ahead, not part of a composite unit, shows sidelights and a special flashing light at the forward end. Inland Rule 24(f).",
         "A vessel being pushed ahead, not part of a composite unit, shows sidelights at the forward end. International Rule 24(f)."],
        ["Constrained by draft", "Inland Rule 28 is reserved. There is no constrained-by-draft signal.", "A vessel constrained by her draft may show three all-round red lights in a vertical line, or a cylinder. International Rule 28."],
        ["Leaving a dock or berth", "A power-driven vessel leaving a dock or berth sounds one prolonged blast. Inland Rule 34(g).", "No such provision in International Rule 34."],
        ["Agreement by radiotelephone", "If vessels reach agreement, for example by radiotelephone, they are not obliged to sound the whistle signals, but may do so. Inland Rule 34(h).", "No such provision in International Rule 34."],
    ]
    body = "<section><h2>Side-by-side differences</h2><p>The Inland Navigation Rules apply on the inland waters of the United States, which include the navigable waters shoreward of the demarcation lines and the Great Lakes on the United States side of the International Boundary (Inland Rules 1(a) and 3(q)). The International Rules apply on the high seas and in all waters connected with the high seas and navigable by seagoing vessels (International Rule 1(a)). Most rules are the same. These are the differences that Rules of the Road questions often test.</p>" + table(["Topic", "Inland", "International"], rows) + "</section>"
    body += """<section><h2>Other Inland provisions</h2><ul>
<li>A special flashing light is a yellow light flashing 50 to 70 times per minute over an arc of 180 to 225 degrees, placed as far forward as practicable on the tow. Inland Rule 21(g).</li>
<li>On the Great Lakes, a power-driven vessel may carry an all-round white light in lieu of the second masthead light and sternlight. Inland Rule 23(e).</li>
<li>Navigation lights and shapes may be lowered if necessary to pass under a bridge. Inland Rule 20(f).</li>
<li>Law enforcement vessels may display a flashing blue light when engaged in direct law enforcement or public safety activities. 33 CFR 88.05.</li>
<li>Vessels engaged in government sanctioned public safety activities may display an alternately flashing red and yellow light. It conveys no special privilege. 33 CFR 88.07.</li>
</ul></section>"""
    faqs = [("What does one short blast mean under the Inland Rules?", "Under Inland Rule 34(a), one short blast means “I intend to leave you on my port side.” Under International Rule 34(a), one short blast means “I am altering my course to starboard.”"),
            ("Do the Inland Rules have a constrained-by-draft signal?", "No. Inland Rule 28 is reserved. International Rule 28 lets a vessel constrained by her draft show three all-round red lights in a vertical line, or a cylinder.")]
    return page("inland-vs-international-rules",
        "Inland vs International Rules of the Road: Key Differences | Nav Rules Field Prep",
        "Inland vs International Rules of the Road differences: whistle signals, overtaking signals, downbound right-of-way, pushing lights, and constrained by draft, each cited to its rule.",
        "Reference", "Inland vs International Rules of the Road",
        "The biggest exam differences are the whistle signals: Inland one and two short blasts state an intention about which side you will pass, while International one and two short blasts announce a course change to starboard or port. The table below lists the differences, each with its rule.",
        body, faqs)

def lights():
    lrows = [
        ["Power-driven vessel underway", "Masthead light forward, a second masthead abaft and higher if 50 m or more, sidelights, and a sternlight", "Rule 23(a)"],
        ["Towing astern", "Two masthead lights in a vertical line, or three if the tow exceeds 200 m; sidelights; sternlight; towing light above the sternlight", "Rule 24(a)"],
        ["Sailing vessel underway", "Sidelights and sternlight; may add red over green all-round lights at or near the masthead", "Rule 25(a), (c)"],
        ["Vessel engaged in trawling", "Green over white all-round lights", "Rule 26(b)"],
        ["Vessel engaged in fishing other than trawling", "Red over white all-round lights", "Rule 26(c)"],
        ["Vessel not under command", "Two all-round red lights in a vertical line", "Rule 27(a)"],
        ["Vessel restricted in her ability to maneuver", "Red, white, red all-round lights in a vertical line", "Rule 27(b)"],
        ["Vessel constrained by her draft (International only)", "May show three all-round red lights in a vertical line", "International Rule 28"],
        ["Pilot vessel on pilotage duty", "White over red all-round lights at or near the masthead", "Rule 29(a)"],
        ["Vessel at anchor", "All-round white light forward and a second, lower all-round white light aft; a vessel under 50 m may show one", "Rule 30(a), (b)"],
        ["Vessel aground", "Anchor lights plus two all-round red lights in a vertical line", "Rule 30(d)"],
    ]
    srows = [
        ["Vessel at anchor", "One ball", "Rule 30(a)"],
        ["Vessel not under command", "Two balls in a vertical line", "Rule 27(a)"],
        ["Vessel aground", "Three balls in a vertical line", "Rule 30(d)"],
        ["Vessel restricted in her ability to maneuver", "Ball, diamond, ball in a vertical line", "Rule 27(b)"],
        ["Towing, length of tow over 200 m", "Diamond shape", "Rule 24(a), (e)"],
        ["Vessel constrained by her draft (International only)", "Cylinder", "International Rule 28"],
        ["Vessel under sail and also propelled by machinery", "Cone, apex downward", "Rule 25(e)"],
        ["Vessel engaged in fishing", "Two cones, apexes together, in a vertical line", "Rule 26"],
    ]
    body = "<section><h2>Diagrams</h2><p>These simple diagrams were drawn for this site. They show the arrangement and colors of the identifying lights and the day shapes. They are not official illustrations and are not to scale.</p>" + diagrams.figure_html() + "</section>"
    body += "<section><h2>Navigation lights</h2>" + table(["Vessel", "Lights", "Rule"], lrows) + "</section>"
    body += "<section><h2>Day shapes</h2>" + table(["Vessel", "Shape", "Rule"], srows) + "</section>"
    body += """<section><h2>Colors and arcs</h2><ul>
<li>A masthead light is white and shows over an arc of 225 degrees. Rule 21(a).</li>
<li>Sidelights are green on the starboard side and red on the port side, each showing over 112.5 degrees. Rule 21(b).</li>
<li>A sternlight is white and shows over 135 degrees. Rule 21(c).</li>
<li>A towing light is yellow and shows over 135 degrees. Rule 21(d).</li>
<li>An all-round light shows over 360 degrees. Rule 21(e).</li>
<li>A flashing light flashes at 120 flashes or more per minute. Rule 21(f).</li>
</ul></section>"""
    return page("navigation-lights-and-day-shapes",
        "Navigation Lights and Day Shapes Chart | Nav Rules Field Prep",
        "Navigation lights and day shapes for Rules of the Road study: towing, trawling, fishing, not under command, restricted in ability to maneuver, pilot, anchor, and aground, with diagrams and rule citations.",
        "Reference", "Navigation Lights and Day Shapes",
        "Red over white means fishing other than trawling, and green over white means trawling (Rule 26). Two red lights mean not under command, and red, white, red means restricted in ability to maneuver (Rule 27). The diagrams and tables below cover the lights and day shapes, each with its rule.",
        body)

def sound():
    m = [
        ["One short blast", "Inland: “I intend to leave you on my port side” (Inland Rule 34(a)). International: “I am altering my course to starboard” (International Rule 34(a))."],
        ["Two short blasts", "Inland: “I intend to leave you on my starboard side” (Inland Rule 34(a)). International: “I am altering my course to port” (International Rule 34(a))."],
        ["Three short blasts", "“I am operating astern propulsion.” Rule 34(a)."],
        ["Overtaking, Inland", "One short blast: overtake on your starboard side. Two short blasts: overtake on your port side. Inland Rule 34(c)."],
        ["Overtaking, International", "Two prolonged and one short: overtake on your starboard side. Two prolonged and two short: overtake on your port side. Agreement: one prolonged, one short, one prolonged, one short. International Rule 34(c)."],
        ["At least five short and rapid blasts", "Doubt about the intentions or actions of the other vessel. Rule 34(d)."],
        ["One prolonged blast", "Nearing a bend or an area where vessels may be obscured. It is answered with a prolonged blast. Rule 34(e)."],
        ["One prolonged blast (Inland)", "A power-driven vessel leaving a dock or berth. Inland Rule 34(g)."],
    ]
    f = [
        ["Power-driven vessel making way", "One prolonged blast", "Rule 35(a)"],
        ["Power-driven vessel underway but stopped", "Two prolonged blasts, about 2 seconds apart", "Rule 35(b)"],
        ["Not under command, restricted in ability to maneuver, sailing, fishing, towing or pushing (and, internationally, constrained by draft)", "One prolonged followed by two short blasts", "Rule 35(c)"],
        ["Vessel towed, if manned (the last vessel if more than one)", "One prolonged followed by three short blasts", "Rule 35(e)"],
        ["Vessel at anchor", "Bell rung rapidly for about 5 seconds at intervals of not more than 1 minute; gong after the bell if 100 m or more", "Rule 35(g)"],
        ["Vessel aground", "The anchor bell signal (and gong if 100 m or more), with three distinct strokes on the bell immediately before and after the rapid ringing", "Rule 35(h)"],
        ["Pilot vessel on pilotage duty", "May add an identity signal of four short blasts", "Rule 35(k)"],
    ]
    body = "<section><h2>Blast lengths</h2><p>A short blast is about 1 second. A prolonged blast is from 4 to 6 seconds. Rule 32(b) and (c).</p></section>"
    body += "<section><h2>Maneuvering and warning signals</h2>" + table(["Signal", "Meaning"], m) + "</section>"
    body += "<section><h2>Sound signals in restricted visibility</h2><p>These signals are used in or near an area of restricted visibility, by day or night. The whistle signals are sounded at intervals of not more than 2 minutes. Rule 35.</p>" + table(["Vessel", "Signal", "Rule"], f) + "</section>"
    body += """<section><h2>Distress signals</h2><p>Annex IV lists distress signals, including a gun or other explosive signal at intervals of about a minute, a continuous sounding with any fog-signaling apparatus, rockets or shells throwing red stars, the Morse code signal SOS, the spoken word “Mayday,” and flames on the vessel. Annex IV, 33 CFR Part 87.</p></section>"""
    faqs = [("What does five short blasts mean?", "At least five short and rapid blasts mean the vessel is in doubt about the intentions or actions of the other vessel, or doubts whether sufficient action is being taken to avoid collision. Rule 34(d)."),
            ("What fog signal does a power-driven vessel making way sound?", "One prolonged blast at intervals of not more than 2 minutes. Rule 35(a).")]
    return page("sound-and-fog-signals",
        "Sound Signals and Fog Signals Chart | Nav Rules Field Prep",
        "Sound signals and fog signals for Rules of the Road study: short and prolonged blasts, Inland and International maneuvering signals, overtaking signals, and restricted visibility signals, each cited.",
        "Reference", "Sound Signals and Fog Signals",
        "A short blast lasts about 1 second and a prolonged blast lasts 4 to 6 seconds (Rule 32). In fog, a power-driven vessel making way sounds one prolonged blast at least every 2 minutes (Rule 35(a)). The tables below list the maneuvering and fog signals, each with its rule.",
        body, faqs)

def sources():
    body = f"""<section><p>The questions, explanations, and reference pages on this site were checked against these official sources on December 30, 2026. Rules can change, so check the current text before relying on it.</p><ul>
<li><a href="https://www.dco.uscg.mil/Portals/9/NMC/pdfs/examinations/q100_ror_inland-international.pdf" rel="noopener noreferrer" target="_blank">NMC sample examination Q100, Rules of the Road: Inland and International</a></li>
<li><a href="https://www.dco.uscg.mil/Portals/9/NMC/pdfs/examinations/q300_rules_of_the_road-inland.pdf" rel="noopener noreferrer" target="_blank">NMC sample examination Q300, Rules of the Road: Inland</a></li>
<li><a href="https://www.dco.uscg.mil/Portals/9/NMC/pdfs/examinations/q301_rules_of_the_road-inland.pdf" rel="noopener noreferrer" target="_blank">NMC sample examination Q301, Rules of the Road: Inland</a></li>
<li><a href="https://www.dco.uscg.mil/nmc/examinations/" rel="noopener noreferrer" target="_blank">National Maritime Center examinations page</a></li>
<li><a href="https://www.dco.uscg.mil/Portals/9/NMC/pdfs/examinations/deck_engineering_guide_as_of_3_24_14.pdf" rel="noopener noreferrer" target="_blank">NMC Deck and Engineering Guide, August 2014 (module question counts and passing scores)</a></li>
<li><a href="https://www.ecfr.gov/current/title-33/chapter-I/subchapter-E" rel="noopener noreferrer" target="_blank">eCFR, 33 CFR Subchapter E, Inland Navigation Rules (Parts 83 to 88), as of December 28, 2026</a></li>
<li><a href="https://www.navcen.uscg.gov/navigation-rules-amalgamated" rel="noopener noreferrer" target="_blank">USCG Navigation Center, Navigation Rules Amalgamated</a></li>
<li><a href="https://www.navcen.uscg.gov/sites/default/files/pdf/navRules/Handbook/Nav%20Rules%20Handbook_Corrected_08-12-2024.pdf" rel="noopener noreferrer" target="_blank">USCG Navigation Rules and Regulations Handbook, corrected August 2024 (International Rules)</a></li>
</ul></section>
<section><h2>Questions on this site</h2><p>The bank has {N} questions. {OFF} are official questions from the NMC sample examinations, reproduced word for word and labeled as official. {ORIG} were written for this site from the rule text and labeled as written for this site. Every question shows the rule it is based on.</p>
<p>The official sample questions are published free by the Coast Guard on the {NMC}. Works of the U.S. federal government are not subject to copyright protection in the United States (17 U.S.C. 105). The illustration pages of the sample examinations say “Adapted for testing purposes only. Further reproduction prohibited without permission,” so no official illustration is reproduced here, and questions that depend on one are left out. The diagrams on this site were drawn for this site.</p>
<p>Two official questions were left out after checking them against the current rules: one keyed an answer for “Inland Waters” that conflicts with Inland Rule 3(q), and one keyed an answer about a masthead light displaced from the centerline that no current rule states.</p></section>
<section><h2>Free and Pro</h2><p>The reference pages, the free practice test, the diagnostic, and a set of practice questions in each topic are free. Nav Rules Pro is a one-time purchase of $19. It pays for the practice tools, not for the official questions, which the Coast Guard publishes free.</p></section>"""
    return page("sources", "Sources | Nav Rules Field Prep",
        "Official Coast Guard sources used for Nav Rules Field Prep: NMC sample examinations, the NMC Deck and Engineering Guide, the Inland Rules on eCFR, and the International Rules.",
        "Sources", "Sources", "Where the questions and reference pages on this site come from. Last checked December 30, 2026.", body)

def notfound():
    return page("404", "Page not found | Nav Rules Field Prep", "This page does not exist on Nav Rules Field Prep.",
        "404", "Page not found", "That page does not exist. Try one of the study pages below.",
        '<section><p><a href="./index.html">Go to the study app</a></p></section>', robots="noindex")

if __name__ == "__main__":
    out = {
        "rules-of-the-road-practice-test.html": practice(),
        "oupv-six-pack-exam-guide.html": guide(),
        "inland-vs-international-rules.html": inland(),
        "navigation-lights-and-day-shapes.html": lights(),
        "sound-and-fog-signals.html": sound(),
        "sources.html": sources(),
        "404.html": notfound(),
    }
    for name, html in out.items():
        (ROOT / name).write_text(html)
    print("wrote", ", ".join(out), "free", len(FREE))
