"""Build the two syllabus images for the course-review deck as HTML pages, then
render them with headless Chrome:

    python3 syllabus_images.py && sh render.sh

1. readings-timeline: every assigned reading on schedule.md, placed by the year
   it was written or first published, on a true-scale axis. Colors were checked
   with the dataviz skill's validate_palette.js against the slide surface
   #0d1412 (dark mode, all checks pass).
2. portrait-sheet: every author on the reading list, in syllabus order, with an
   initials tile where no photo has been found yet.

Dates are the year written (ancient works: approximate composition date) or
first published, NOT the edition the course uses. The reading list is
schedule.md as of 2026-11-28; the 10.2 "Readings on AI and History" are not
itemized there and are left out.
"""
import html, os

OUT = os.path.join(os.path.dirname(__file__), "pages")
os.makedirs(OUT, exist_ok=True)

# (author, year, kind) — kind P = primary (📜, and Kuhn and Chakrabarty, marked 📙), S = overview (📗)
READINGS = [
    ("Herodotus", -430, "P"), ("Thucydides", -400, "P"), ("Sima Qian", -94, "P"),
    ("Livy", -27, "P"), ("Bede", 731, "P"), ("Anglo-Saxon Chronicle", 890, "P"),
    ("al-Biruni", 1030, "P"), ("Machiavelli", 1513, "P"), ("Voltaire", 1751, "P"),
    ("Kant", 1784, "P"), ("Humboldt", 1821, "P"), ("Ranke", 1824, "P"),
    ("Marx", 1848, "P"), ("Braudel", 1958, "P"), ("Carr", 1961, "P"), ("Kuhn", 1962, "P"),
    ("Thompson", 1963, "P"), ("Ginzburg", 1976, "P"), ("Said", 1978, "P"),
    ("Anderson", 1983, "P"), ("Vansina", 1985, "P"), ("Scott", 1986, "P"),
    ("Jenkins", 1991, "P"), ("Chatterjee", 1993, "P"), ("Trouillot", 1995, "P"),
    ("Chakrabarty", 2009, "P"), ("Hannah-Jones", 2019, "P"),
    ("Siskind", 1992, "S"), ("Rosenberg", 1992, "S"), ("Cronon", 1993, "S"),
    ("Hayden", 1995, "S"), ("Shapin", 1996, "S"), ("Loewen", 1999, "S"),
    ("Green and Troup", 1999, "S"), ("Wallace", 2005, "S"), ("Belasco", 2008, "S"),
    ("Smithsonian", 2011, "S"), ("Popkin", 2016, "S"), ("Maza", 2017, "S"),
    ("Serwer", 2019, "S"), ("Friedersdorf", 2020, "S"), ("Gibbs", 2026, "S"),
]
LABELLED = {"Herodotus", "Sima Qian", "Bede", "al-Biruni", "Machiavelli", "Marx"}

GOLD, AQUA = "#c98500", "#199e70"
INK, MUTED, RULE, BG = "#e6ece4", "#9fb1a3", "#33443d", "#0d1412"
FONTS = ("@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@1,9..144,600"
         "&family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;500&display=swap');")


def timeline():
    W, H = 1680, 800                      # tight margins: the slide shows it full width
    x0, x1, y0 = 70, 1610, 690           # plot left, right, baseline
    lo, hi = -500, 2050
    X = lambda yr: x0 + (yr - lo) / (hi - lo) * (x1 - x0)
    r, gap = 11, 2                        # 22px dots with a 2px surface ring
    placed = []                           # beeswarm: stack upward until clear
    for name, yr, kind in sorted(READINGS, key=lambda t: (t[1], t[2])):
        cx, cy = X(yr), y0 - r - 6
        while any((cx - px) ** 2 + (cy - py) ** 2 < (2 * r + gap) ** 2 for px, py, *_ in placed):
            cy -= 2 * r + gap
        placed.append((cx, cy, name, yr, kind))

    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    s.append(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    # axis: baseline and century ticks every 500 years
    s.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{RULE}" stroke-width="2"/>')
    for yr in range(-500, 2001, 500):
        lab = f"{-yr} BCE" if yr < 0 else ("1 CE" if yr == 0 else str(yr))
        if yr == 0:
            lab = "0"
        s.append(f'<line x1="{X(yr):.1f}" y1="{y0}" x2="{X(yr):.1f}" y2="{y0+12}" stroke="{RULE}" stroke-width="2"/>')
        s.append(f'<text x="{X(yr):.1f}" y="{y0+44}" fill="{MUTED}" font-family="JetBrains Mono" font-size="24" text-anchor="middle">{lab}</text>')
    # the 1950 line and the count after it
    after = [p for p in placed if p[3] >= 1950]
    s.append(f'<line x1="{X(1950):.1f}" y1="{y0}" x2="{X(1950):.1f}" y2="140" stroke="{MUTED}" stroke-width="2" stroke-dasharray="6 8"/>')
    s.append(f'<text x="{X(1950)-18:.1f}" y="160" fill="{INK}" font-family="Inter" font-weight="600" font-size="34" text-anchor="end">{len(after)} of {len(placed)} written after 1950</text>')
    for cx, cy, name, yr, kind in placed:
        c = GOLD if kind == "P" else AQUA
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{c}" stroke="{BG}" stroke-width="{gap}"/>')
        if name in LABELLED:
            top = min(py for px, py, *_ in placed if abs(px - cx) < 2 * r)
            s.append(f'<text x="{cx:.1f}" y="{top-r-14:.1f}" fill="{INK}" font-family="Inter" font-size="26" text-anchor="middle">{html.escape(name)}</text>')
    # legend, top left
    np = sum(1 for p in placed if p[4] == "P")
    ns = len(placed) - np
    s.append(f'<text x="{x0}" y="70" fill="{MUTED}" font-family="JetBrains Mono" font-size="24" letter-spacing="3">ASSIGNED READINGS · BY YEAR WRITTEN</text>')
    s.append(f'<circle cx="{x0+11}" cy="112" r="11" fill="{GOLD}"/><text x="{x0+32}" y="121" fill="{INK}" font-family="Inter" font-size="28">Primary source ({np})</text>')
    s.append(f'<circle cx="{x0+331}" cy="112" r="11" fill="{AQUA}"/><text x="{x0+352}" y="121" fill="{INK}" font-family="Inter" font-size="28">Overview ({ns})</text>')
    s.append(f'<text x="{x0}" y="{H-22}" fill="{MUTED}" font-family="JetBrains Mono" font-size="20">One dot per work on schedule.md; a work assigned twice appears once. Ancient dates are approximate.</text>')
    s.append("</svg>")
    page = f"<!doctype html><meta charset=utf-8><style>{FONTS} html,body{{margin:0;background:{BG}}}</style>{''.join(s)}"
    open(f"{OUT}/readings-timeline.html", "w").write(page)
    open(f"{OUT}/readings-timeline.size", "w").write(f"{W},{H}")
    return len(after), len(placed), np, ns


# Every author on schedule.md, in order of first appearance. The image path is
# relative to slides/ for portraits already used in a deck, or "P:<name>" for a
# file in _diagram-scripts/portraits/. None draws an initials tile: drop a
# photo into portraits/ under that name and set the path to fill it in.
SLIDES = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
PDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portraits")
PORTRAITS = [
    ("Wallace", "2005", "P:wallace", "50% 30%"),
    ("Gibbs", "2026", "P:gibbs", "50% 25%"),
    ("Carr", "1961", "P:carr", "50% 25%"),
    ("Popkin", "2016", "P:popkin", "50% 20%"),
    ("Herodotus", "c. 430 BCE", "big-picture-review/images/herodotus-bust-met.jpg", "50% 30%"),
    ("Thucydides", "c. 400 BCE", "greeks-evidence-and-purpose/images/thucydides-bust-rom.jpg", "50% 30%"),
    ("Livy", "c. 27 BCE", "P:livy", "50% 12%"),
    ("Sima Qian", "c. 94 BCE", "linguistic-turn/images/sima-qian-portrait.jpg", "50% 25%"),
    ("A.-S. Chronicle", "890s–1154", "big-picture-review/images/asc-msd-tiberius-b-iv.jpg", "50% 30%"),
    ("Bede", "731", "P:bede", "50% 30%"),
    ("al-Biruni", "c. 1030", "P:biruni", "50% 30%"),
    ("Machiavelli", "1513", "big-picture-review/images/machiavelli-santi-di-tito.jpg", "50% 20%"),
    ("Voltaire", "1751", "enlightenment-progress-2/images/voltaire-largilliere-portrait.jpg", "50% 20%"),
    ("Kant", "1784", "enlightenment-progress-2/images/kant-portrait-c1790.jpg", "50% 25%"),
    ("Humboldt", "1821", "scientific-history/images/humboldt-lawrence-portrait.jpg", "50% 20%"),
    ("Ranke", "1824", "big-picture-review/images/ranke-jebens-portrait-1875.jpg", "50% 20%"),
    ("Green", "1999", "P:green", "50% 25%"),
    ("Troup", "1999", None, ""),
    ("Marx", "1848", "marx-structural-history/images/marx-mayall-1875.jpg", "50% 20%"),
    ("Engels", "1848", "marx-structural-history/images/engels-c1860.jpg", "50% 25%"),
    ("Braudel", "1958", "annales-longue-duree/images/braudel-portrait.jpg", "50% 25%"),
    ("Maza", "2017", "P:maza", "50% 25%"),
    ("Thompson", "1963", "history-from-below/images/thompson-1980.jpg", "50% 25%"),
    ("Vansina", "1985", "history-from-below/images/vansina-portrait.jpg", "50% 25%"),
    ("Scott", "1986", "gender/images/scott-2013-portrait.jpg", "50% 25%"),
    ("Ginzburg", "1976", "P:ginzburg", "50% 30%"),
    ("Anderson", "1983", "inventing-nations/images/anderson-cornell.jpg", "50% 25%"),
    ("Chatterjee", "1993", "inventing-nations/images/chatterjee-fukuoka.jpg", "50% 25%"),
    ("Trouillot", "1995", "P:trouillot", "46% 30%"),
    ("Said", "1978", "P:said", "50% 25%"),
    ("Jenkins", "1991", "linguistic-turn/images/jenkins-2013.jpg", "50% 25%"),
    ("Loewen", "1999", "public-space/images/loewen-skyline-2015.jpg", "50% 20%"),
    ("Hayden", "1995", "public-space/images/hayden-terry.jpg", "50% 25%;transform:scale(1.25)"),  # CC BY-NC-ND; used as a fair-use thumbnail
    ("Hannah-Jones", "2019", "1619-project/images/hannah-jones-abraji-2018.jpg", "50% 25%"),
    ("Serwer", "2019", "P:serwer", "50% 25%"),
    ("Friedersdorf", "2020", "P:friedersdorf", "50% 25%"),
    ("Shapin", "1996", "P:shapin", "50% 30%"),
    ("Kuhn", "1962", "P:kuhn", "50% 25%"),
    ("Rosenberg", "1992", "P:rosenberg", "50% 20%"),
    ("Cronon", "1993", "P:cronon", "50% 20%"),
    ("Chakrabarty", "2009", "P:chakrabarty", "50% 25%"),
    ("Belasco", "2008", "P:belasco", "50% 25%"),
    ("Siskind", "1992", None, ""),
    ("Gambino", "2011", "P:gambino", "50% 30%"),
]


def src(p):
    if p is None:
        return None
    if p.startswith("P:"):
        f = os.path.join(PDIR, p[2:] + ".jpg")
        return f if os.path.exists(f) else None
    return os.path.join(SLIDES, p)


def tile(n, y, p, pos):
    f = src(p)
    if f:
        pic = f'<div class=frame><img src="file://{f}" style="object-position:{pos}"></div>'
    else:
        initials = "".join(w[0] for w in n.replace("-", " ").split()[:2])
        pic = f'<div class="frame blank"><span>{html.escape(initials)}</span></div>'
    return f'<figure>{pic}<figcaption><b>{html.escape(n)}</b><i>{html.escape(y)}</i></figcaption></figure>'


def portrait_sheet():
    W, H = 1800, 1220  # 70px clear band under the grid for the bleed caption plate
    # Authors with no photo found (Troup, Siskind) are left off the grid.
    tiles = "".join(tile(*t) for t in PORTRAITS if src(t[2]))
    css = f"""{FONTS}
html,body{{margin:0;width:{W}px;height:{H}px;background:{BG};overflow:hidden}}
.grid{{display:grid;grid-template-columns:repeat(9,1fr);gap:14px 14px;padding:22px 30px}}
figure{{margin:0;min-width:0}}
.frame{{overflow:hidden;height:156px;border:1px solid #22302b}}
.blank{{display:flex;align-items:center;justify-content:center;background:#18221f}}
.blank span{{font:600 54px Fraunces,Georgia,serif;font-style:italic;color:#4a5d54}}
img{{display:block;width:100%;height:156px;object-fit:cover;filter:grayscale(1) contrast(1.05)}}
figcaption{{margin-top:6px}}
b{{display:block;font:600 21px Inter,sans-serif;color:{INK};white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
i{{display:block;margin-top:1px;font:400 16px 'JetBrains Mono',monospace;font-style:normal;color:{MUTED}}}"""
    page = f"<!doctype html><meta charset=utf-8><style>{css}</style><div class=grid>{tiles}</div>"
    open(f"{OUT}/portrait-sheet.html", "w").write(page)
    open(f"{OUT}/portrait-sheet.size", "w").write(f"{W},{H}")


if __name__ == "__main__":
    print("timeline: %d of %d after 1950; %d primary, %d overview" % timeline())
    portrait_sheet()
    print("portrait sheet:", len(PORTRAITS), "authors,", sum(1 for t in PORTRAITS if not src(t[2])), "without a photo")
