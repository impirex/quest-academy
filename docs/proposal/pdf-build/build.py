#!/usr/bin/env python3
"""Build a designed PDF of the QUEST revised roadmap proposal (navy / white / black)."""
import re, subprocess, sys
from datetime import date, timedelta
from pathlib import Path
import markdown

SRC = Path(sys.argv[1])
OUT_PDF = Path(sys.argv[2])
WORK = Path(__file__).parent
HTML = WORK / "proposal.html"

md_text = SRC.read_text(encoding="utf-8")

# ---------- markdown preprocessing ----------
def prep(md: str) -> str:
    out, prev = [], ""
    for line in md.split("\n"):
        # nested lists: 2-space indent -> 4-space indent (Python-Markdown)
        m = re.match(r"^( +)([-*]|\d+\.) ", line)
        if m:
            n = len(m.group(1))
            line = " " * (n * 2) + line[n:]
        is_item = re.match(r"^\s*([-*]|\d+\.) ", line)
        prev_item = re.match(r"^\s*([-*]|\d+\.) ", prev)
        if is_item and prev.strip() and not prev_item and not prev.startswith(" "):
            out.append("")
        if line.startswith("|") and prev.strip() and not prev.startswith("|"):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)

def md2html(s: str) -> str:
    return markdown.markdown(prep(s), extensions=["tables", "sane_lists"])

# strip front matter (everything before the first ---)
body = md_text.split("\n---\n", 1)[1]
raw_sections = re.split(r"^## ", body, flags=re.M)[1:]
sections = []
for chunk in raw_sections:
    title, _, content = chunk.partition("\n")
    content = re.sub(r"\n---\s*$", "", content.strip())
    sections.append((title.strip(), content.strip()))

def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")

# ---------- helpers for specific sections ----------
def render_timeline(content: str) -> str:
    parts = re.split(r"^### ", content, flags=re.M)
    html = [md2html(parts[0])] if parts[0].strip() else []
    html.append('<div class="tl">')
    for p in parts[1:]:
        head, _, rest = p.partition("\n")
        when, _, what = head.partition(" — ")
        html.append(
            f'<div class="tl-item"><div class="tl-dot"></div>'
            f'<div class="tl-head"><span class="tl-date">{when.strip()}</span>'
            f'<span class="tl-title">{what.strip()}</span></div>'
            f'<div class="tl-body">{md2html(rest)}</div></div>'
        )
    html.append("</div>")
    return "\n".join(html)

def render_generic(content: str) -> str:
    return md2html(content)

def postprocess(html: str) -> str:
    html = html.replace("<blockquote>", '<blockquote class="callout">')
    # keep heading with what follows
    return html

# ---------- Gantt ----------
AX0 = date(2026, 12, 1)
AX1 = date(2027, 4, 1)  # exclusive
TOTAL = (AX1 - AX0).days

def d(s):
    m, dd = map(int, s.split("-"))
    y = 2026 if m == 12 else 2027
    return date(y, m, dd)

def pct(dt):
    return (dt - AX0).days / TOTAL * 100

MON = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def fmt_range(a, b=None):
    if b is None or a == b:
        return f"{a.day} {MON[a.month]}"
    if a.month == b.month:
        if a.day == 1 and (b + timedelta(days=1)).day == 1:
            return f"{MON[a.month]} {b.year}"
        return f"{a.day}–{b.day} {MON[a.month]}"
    return f"{a.day} {MON[a.month]} – {b.day} {MON[b.month]}"

GANTT = [
    ("Foundations", [
        ("Access, Moodle login design & API contract", "build", "12-01", "12-07"),
        ("Choose Persian / Arabic text-extraction tool", "test", "12-01", "12-07"),
    ]),
    ("Digital Library", [
        ("Build library MVP, login & processing pipeline", "build", "12-08", "12-21"),
        ("50 pilot books through the pipeline", "milestone", "12-14", None),
        ("Load the first batch of books", "build", "12-22", "12-31"),
        ("Close the library & final test", "build", "01-04", "01-12"),
        ("Management review of the library", "test", "01-07", "01-08"),
        ("Pipeline code freeze", "milestone", "01-08", None),
        ("Automated book processing (background)", "background", "01-08", "02-02"),
    ]),
    ("Student Portal", [
        ("Phase 1 — accreditation scope", "build", "01-13", "01-22"),
        ("Testing, bug fixes & accreditation evidence", "test", "01-25", "01-29"),
        ("Finish processing, demo rehearsal & reserve", "test", "01-30", "02-02"),
        ("VET Istanbul visit", "key", "02-03", "02-06"),
        ("Phase 2 · feedback, design & shared components", "build", "02-08", "02-12"),
        ("Phase 2 · assignment & exam extension forms", "build", "02-15", "02-19"),
        ("Phase 2 · leave & withdrawal, test & release", "build", "02-22", "02-26"),
    ]),
    ("March 2027", [
        ("Smart library section", "build", "03-01", "03-31"),
        ("Portal phase 3 — course registration*", "flex", "03-01", "03-31"),
        ("Bug fixes & support", "support", "03-01", "03-31"),
    ]),
    ("QUEST Inputs & Decisions", [
        ("Access, QUEST email & staging environment", "input", "12-04", None),
        ("Draft accreditation checklist", "input", "12-07", None),
        ("Book classification structure (taxonomy)", "input", "12-11", None),
        ("Final accreditation checklist — locks phase 1 scope", "input", "12-15", None),
        ("Copyright list, smart-section approval & roles list", "input", "12-18", None),
        ("Phase 1 form fields & responsible staff", "input", "01-05", None),
        ("GDPR document review & policy approval", "input", "01-14", None),
        ("Full form rules for phase 2", "input", "02-10", None),
        ("Next term's registration date", "input", "02-28", None),
    ]),
]

def gantt_html() -> str:
    # axis: months + Monday week ticks
    months = []
    cur = AX0
    while cur < AX1:
        nxt = date(cur.year + (cur.month == 12), cur.month % 12 + 1, 1)
        end = min(nxt, AX1)
        months.append((cur, end))
        cur = nxt
    month_cells = "".join(
        f'<div class="g-month" style="left:{pct(a):.3f}%;width:{pct(b)-pct(a):.3f}%">'
        f'{["","January","February","March","April","May","June","July","August","September","October","November","December"][a.month]} {a.year}</div>'
        for a, b in months)
    mondays, dt = [], AX0
    while dt < AX1:
        if dt.weekday() == 0:
            mondays.append(dt)
        dt += timedelta(days=1)
    week_cells = "".join(
        f'<div class="g-week" style="left:{pct(m):.3f}%">{m.day}</div>' for m in mondays)

    # overlay grid
    overlay = []
    for m in mondays:
        overlay.append(f'<div class="ov-week" style="left:{pct(m):.3f}%"></div>')
    for a, _ in months[1:]:
        overlay.append(f'<div class="ov-month" style="left:{pct(a):.3f}%"></div>')
    hol0, hol1 = date(2026, 12, 25), date(2027, 1, 4)
    overlay.append(f'<div class="ov-holiday" style="left:{pct(hol0):.3f}%;width:{pct(hol1)-pct(hol0):.3f}%"></div>')
    v0, v1 = date(2027, 2, 3), date(2027, 2, 7)
    overlay.append(f'<div class="ov-vet" style="left:{pct(v0):.3f}%;width:{pct(v1)-pct(v0):.3f}%"></div>')
    fz = date(2027, 1, 8)
    overlay.append(f'<div class="ov-freeze" style="left:{pct(fz):.3f}%"></div>')

    rows = []
    for gname, tasks in GANTT:
        rows.append(f'<div class="g-row g-group"><div class="g-label">{gname}</div>'
                    f'<div class="g-dates"></div><div class="g-track"></div></div>')
        for name, kind, s, e in tasks:
            a = d(s)
            b = d(e) if e else None
            if kind in ("milestone", "input"):
                mark = f'<div class="g-ms g-{kind}" style="left:{(pct(a)+pct(a+timedelta(days=1)))/2:.3f}%"></div>'
            else:
                mark = (f'<div class="g-bar g-{kind}" style="left:{pct(a):.3f}%;'
                        f'width:{pct(b+timedelta(days=1))-pct(a):.3f}%"></div>')
            rows.append(f'<div class="g-row g-{kind}-row"><div class="g-label">{name}</div>'
                        f'<div class="g-dates">{fmt_range(a, b)}</div>'
                        f'<div class="g-track">{mark}</div></div>')

    legend = """
    <div class="g-legend">
      <span><i class="lg lg-build"></i>Build</span>
      <span><i class="lg lg-test"></i>Testing, review &amp; evidence</span>
      <span><i class="lg lg-background"></i>Automated background processing</span>
      <span><i class="lg lg-support"></i>Support</span>
      <span><i class="lg lg-flex"></i>Timing set by registration date</span>
      <span><i class="lg lg-key"></i>Key event</span>
      <span><i class="lgm lgm-ms"></i>Milestone</span>
      <span><i class="lgm lgm-input"></i>QUEST input due</span>
      <span><i class="lg lg-holiday"></i>Christmas &amp; New Year</span>
      <span><i class="lg lg-freeze"></i>Pipeline freeze</span>
    </div>"""

    return f"""
    <div class="gantt">
      <div class="g-head">
        <div class="g-label g-hlabel">Work package</div>
        <div class="g-dates g-hlabel">Dates</div>
        <div class="g-axis"><div class="g-months">{month_cells}</div><div class="g-weeks">{week_cells}</div></div>
      </div>
      <div class="g-body">
        <div class="g-overlay">{''.join(overlay)}</div>
        {''.join(rows)}
      </div>
    </div>
    {legend}
    <p class="g-note">* Phase 3 runs within March; its exact order relative to the smart section is set by the next term's registration date (due 28 Feb). Week columns start on Mondays.</p>
    """

# ---------- assemble ----------
BREAK_BEFORE = {"Student Portal", "Assumptions, Capacity and Company Commitments", "Decisions Taken"}

section_html = []
num = 0
for title, content in sections:
    num += 1
    inner = render_timeline(content) if title == "Timeline" else render_generic(content)
    inner = postprocess(inner)
    if title == "Summary":
        inner = inner.replace("</p>", "</p>" + """
        <div class="kpis">
          <div class="kpi"><b>4</b><span>months of delivery<br>Dec 2026 – Mar 2027</span></div>
          <div class="kpi"><b>1,200</b><span>books through the<br>processing pipeline</span></div>
          <div class="kpi"><b>3</b><span>student portal<br>phases</span></div>
          <div class="kpi"><b>60 h</b><span>minimum monthly<br>team capacity</span></div>
        </div>""", 1)
        inner = inner.replace("<p>Core principle:", '<p class="lead">Core principle:', 1)
    cls = "sec" + (" brk" if title in BREAK_BEFORE else "")
    section_html.append(
        f'<section class="{cls}" id="{slug(title)}">'
        f'<div class="eyebrow">{num:02d}</div><h2>{title}</h2>{inner}</section>')
    if title == "Summary":
        num += 1
        section_html.append(
            f'<section class="gantt-page" id="gantt"><div class="eyebrow">{num:02d}</div>'
            f'<h2>Roadmap Gantt Chart</h2>'
            f'<p class="g-intro">Delivery schedule from 1 December 2026 to 31 March 2027. The library is closed first, then the portal is built; bulk book processing runs in the background from 8 January.</p>'
            f'{gantt_html()}</section>')

css = (WORK / "style.css").read_text()
import base64
LOGO = "data:image/png;base64," + base64.b64encode((WORK / "logo_white.png").read_bytes()).decode()

doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>QUEST Academy — Proposed Plan: Digital Library and Student Portal</title>
<style>{css}</style></head>
<body>
<section class="cover">
  <div class="cv-top">
    <div class="cv-brand">QUEST ACADEMY</div>
    <div class="cv-tag"><span>Proposal by</span><img class="cv-logo" src="{LOGO}" alt="Imperial Tech"></div>
  </div>
  <div class="cv-main">
    <div class="cv-eyebrow">Revised Roadmap Proposal</div>
    <h1>Digital Library<br>&amp; Student Portal</h1>
    <p class="cv-sub">Proposed delivery plan for the digital library, the book-processing pipeline and the student portal, from December 2026 to March 2027.</p>
  </div>
  <div class="cv-line">
    <div class="cv-track">
      <div class="cv-seg" style="left:0;width:25.6%"><span>Dec</span><em>Library</em></div>
      <div class="cv-seg" style="left:25.6%;width:25.6%"><span>Jan</span><em>Close library · Portal phase 1</em></div>
      <div class="cv-seg" style="left:51.2%;width:23.1%"><span>Feb</span><em>VET visit · Portal phase 2</em></div>
      <div class="cv-seg" style="left:74.3%;width:25.7%"><span>Mar</span><em>Smart section · Phase 3</em></div>
      <div class="cv-vet" style="left:54.1%"><b>VET Istanbul</b><small>3–6 Feb</small></div>
    </div>
  </div>
  <div class="cv-meta">
    <div><span>Prepared by</span><b>Imperial Tech team</b></div>
    <div><span>Basis</span><b>60-Day Roadmap and the IT meeting of 25 November 2026</b></div>
    <div><span>Delivery period</span><b>1 December 2026 – 31 March 2027</b></div>
    <div><span>Key milestone</span><b>VET Istanbul visit, 3–6 February 2027</b></div>
  </div>
</section>
{''.join(section_html)}
<section class="closing">
  <div class="cl-box">
    <img class="cl-logo" src="{LOGO}" alt="Imperial Tech">
    <div class="cv-brand">QUEST ACADEMY</div>
    <p>Digital Library &amp; Student Portal — Revised Roadmap Proposal</p>
    <p class="cl-small">Prepared by the Imperial Tech team · November 2026</p>
  </div>
</section>
</body></html>"""

HTML.write_text(doc, encoding="utf-8")

chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                "--run-all-compositor-stages-before-draw", "--virtual-time-budget=4000",
                f"--print-to-pdf={OUT_PDF}", HTML.as_uri()],
               check=True, capture_output=True)
print("wrote", OUT_PDF)
