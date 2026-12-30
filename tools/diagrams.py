"""Original simple diagrams of navigation lights and day shapes, drawn for this site."""
COL = {"W": "#fff6d6", "R": "#e23b3b", "G": "#2fbf6a", "Y": "#f2d23b"}

def lights(seq, caption_id):
    # seq is either a list of colors (single vertical line) or a tuple of (forward_list, aft_list)
    if isinstance(seq, tuple):
        fwd, aft = seq
        rows = max(len(fwd), len(aft))
        h = 40 + 34 * rows + 46
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 {h}" role="img" aria-labelledby="{caption_id}">',
                 f'<rect width="200" height="{h}" fill="#04101a"/>',
                 f'<line x1="72" y1="14" x2="72" y2="{h-40}" stroke="#8fa3b3" stroke-width="3"/>',
                 f'<line x1="138" y1="36" x2="138" y2="{h-40}" stroke="#8fa3b3" stroke-width="2.5"/>',
                 f'<path d="M32 {h-40}h136l-16 26H48z" fill="#c9d6df"/>']
        for i, c in enumerate(fwd):
            y = 34 + 34 * i
            parts.append(f'<circle cx="72" cy="{y}" r="12" fill="{COL[c]}" stroke="#04101a" stroke-width="2"/>')
        aft_top = (h - 40) - 22 - 34 * (len(aft) - 1)
        for i, c in enumerate(aft):
            y = aft_top + 34 * i
            parts.append(f'<circle cx="138" cy="{y}" r="12" fill="{COL[c]}" stroke="#04101a" stroke-width="2"/>')
        parts.append("</svg>")
        return "".join(parts)
    h = 40 + 34 * len(seq) + 46
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 {h}" role="img" aria-labelledby="{caption_id}">',
             f'<rect width="200" height="{h}" fill="#04101a"/>',
             f'<line x1="100" y1="14" x2="100" y2="{h-40}" stroke="#8fa3b3" stroke-width="3"/>',
             f'<path d="M40 {h-40}h120l-16 26H56z" fill="#c9d6df"/>']
    for i, c in enumerate(seq):
        y = 34 + 34 * i
        parts.append(f'<circle cx="100" cy="{y}" r="12" fill="{COL[c]}" stroke="#04101a" stroke-width="2"/>')
    parts.append("</svg>")
    return "".join(parts)

def shape(kind, caption_id):
    h = 190
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 {h}" role="img" aria-labelledby="{caption_id}">',
             f'<rect width="200" height="{h}" fill="#0e2233"/>',
             '<line x1="100" y1="8" x2="100" y2="150" stroke="#8fa3b3" stroke-width="3"/>',
             '<path d="M40 150h120l-16 26H56z" fill="#c9d6df"/>']
    fill = '#050505'
    def ball(y): return f'<circle cx="100" cy="{y}" r="15" fill="{fill}" stroke="#dfe8ee" stroke-width="1.5"/>'
    def diamond(y): return f'<polygon points="100,{y-20} 120,{y} 100,{y+20} 80,{y}" fill="{fill}" stroke="#dfe8ee" stroke-width="1.5"/>'
    def cone_down(y): return f'<polygon points="82,{y-16} 118,{y-16} 100,{y+16}" fill="{fill}" stroke="#dfe8ee" stroke-width="1.5"/>'
    def cone_up(y): return f'<polygon points="82,{y+16} 118,{y+16} 100,{y-16}" fill="{fill}" stroke="#dfe8ee" stroke-width="1.5"/>'
    def cyl(y): return f'<rect x="84" y="{y-20}" width="32" height="40" fill="{fill}" stroke="#dfe8ee" stroke-width="1.5"/>'
    items = {
        "ball": [ball(40)],
        "two-balls": [ball(34), ball(74)],
        "three-balls": [ball(30), ball(66), ball(102)],
        "ball-diamond-ball": [ball(30), diamond(68), ball(106)],
        "diamond": [diamond(44)],
        "cylinder": [cyl(44)],
        "cone-down": [cone_down(44)],
        "cones-apex": [cone_down(38), cone_up(70)],
    }[kind]
    parts += items
    parts.append("</svg>")
    return "".join(parts)

LIGHT_FIGS = [
    ("pd", ["W"], "Power-driven vessel underway", "One white masthead light (a second masthead light abaft and higher if 50 m or more). Sidelights and sternlight are also required but not drawn here. Rule 23(a)."),
    ("tow", (["W", "W"], ["Y", "W"]), "Towing astern, tow 200 m or less", "Two white masthead lights in a vertical line forward, and a yellow towing light above the white sternlight at the stern. Sidelights not drawn. Rule 24(a)."),
    ("towlong", (["W", "W", "W"], ["Y", "W"]), "Towing astern, tow over 200 m", "Three white masthead lights in a vertical line forward, and a yellow towing light above the white sternlight at the stern. Sidelights not drawn. Rule 24(a)."),
    ("trawl", ["G", "W"], "Trawling", "Green over white, all-round. Rule 26(b)."),
    ("fish", ["R", "W"], "Fishing other than trawling", "Red over white, all-round. Rule 26(c)."),
    ("nuc", ["R", "R"], "Not under command", "Two all-round red lights in a vertical line. Rule 27(a)."),
    ("ram", ["R", "W", "R"], "Restricted in ability to maneuver", "Red, white, red, all-round, in a vertical line. Rule 27(b)."),
    ("cbd", ["R", "R", "R"], "Constrained by draft (International only)", "Three all-round red lights in a vertical line, optional. International Rule 28."),
    ("pilot", ["W", "R"], "Pilot vessel on pilotage duty", "White over red, all-round. Rule 29(a)."),
    ("aground", (["W"], ["R", "R"]), "Aground", "Forward white anchor light (plus a lower aft anchor light if 50 m or more), and two all-round red lights in a vertical line where best seen. Rule 30(d)."),
]
SHAPE_FIGS = [
    ("ball", "At anchor", "One ball. Rule 30(a)."),
    ("two-balls", "Not under command", "Two balls in a vertical line. Rule 27(a)."),
    ("three-balls", "Aground", "Three balls in a vertical line. Rule 30(d)."),
    ("ball-diamond-ball", "Restricted in ability to maneuver", "A ball, a diamond, and a ball in a vertical line. Rule 27(b)."),
    ("diamond", "Towing, tow over 200 m", "A diamond shape where it can best be seen. Rule 24(a), (e)."),
    ("cylinder", "Constrained by draft (International only)", "A cylinder. International Rule 28."),
    ("cone-down", "Sailing vessel under sail and power", "A cone, apex downward. Rule 25(e)."),
    ("cones-apex", "Fishing", "Two cones, apexes together, in a vertical line. Rule 26(b) and (c)."),
]

def figure_html():
    out = ['<div class="diagrams">']
    for key, seq, title, cap in LIGHT_FIGS:
        cid = "fig-l-" + key
        svg = lights(seq, cid).replace("<svg ", f'<svg aria-label="{title}" ', 1)
        out.append(f'<figure>{svg}<figcaption id="{cid}"><b>{title}</b>{cap}</figcaption></figure>')
    out.append('</div><h3>Day shapes</h3><div class="diagrams">')
    for key, title, cap in SHAPE_FIGS:
        cid = "fig-s-" + key
        svg = shape(key, cid).replace("<svg ", f'<svg aria-label="{title}" ', 1)
        out.append(f'<figure>{svg}<figcaption id="{cid}"><b>{title}</b>{cap}</figcaption></figure>')
    out.append("</div>")
    return "".join(out)
