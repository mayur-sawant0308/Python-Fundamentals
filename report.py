"""Generate a responsive HTML report from the same set logic (no extra libraries)."""
from html import escape
from data import STUDENTS, DEGREE_CORE
from registration import check_requests, timetable_clashes, compare_students, degree_check, fmt

CSS = """
:root{--bg:#f4f6f8;--card:#fff;--ink:#1d2733;--ok:#1e8e3e;--bad:#c5221f;--warn:#b06000;--accent:#2457c5}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.5}
header{background:var(--accent);color:#fff;padding:1.5rem 4%}h1{margin:0;font-size:clamp(1.3rem,4vw,2rem)}
main{width:min(1100px,92%);margin:1.5rem auto;display:grid;gap:1.2rem;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
section{background:var(--card);border-radius:10px;padding:1.2rem;box-shadow:0 1px 4px rgba(0,0,0,.12)}
section.wide{grid-column:1/-1}h2{margin-top:0;font-size:1.2rem}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:420px}
th,td{padding:.5rem .6rem;border-bottom:1px solid #e1e5ea;text-align:left}th{background:#eef2f8}
.OK{color:var(--ok);font-weight:700}.MISSING{color:var(--bad);font-weight:700}.OTHER{color:var(--warn);font-weight:700}
.clash{background:#fff3e0;border-left:4px solid var(--warn);padding:.4rem .7rem;margin-top:.5rem;border-radius:4px}
code{background:#eef2f8;padding:.1rem .35rem;border-radius:4px}
"""

def _cls(status):
    return "OK" if status == "OK" else "MISSING" if status == "MISSING PREREQS" else "OTHER"

def build_report(path):
    cards = []
    for name, d in STUDENTS.items():
        rows = ""
        for c, r in check_requests(d["completed"], d["requested"]).items():
            rows += (f"<tr><td>{escape(c)}</td><td class='{_cls(r['status'])}'>{r['status']}</td>"
                     f"<td>{escape(fmt(r['missing']))}</td></tr>")
        clash = "".join(f"<div class='clash'>Clash in {s}: <code>{escape(fmt(cs))}</code></div>"
                        for s, cs in timetable_clashes(d["requested"]).items())
        cards.append(f"<section><h2>{escape(name)}</h2><p>Completed: <code>{escape(fmt(d['completed']))}</code></p>"
                     f"<div class='scroll'><table><tr><th>Course</th><th>Status</th><th>Missing</th></tr>{rows}</table></div>{clash}</section>")
    cmp_rows = "".join(f"<tr><td>{k}</td><td>{escape(fmt(v))}</td></tr>"
                       for k, v in compare_students(STUDENTS['Asha']['requested'], STUDENTS['Bilal']['requested']).items())
    deg_rows = ""
    for n, d in STUDENTS.items():
        r = degree_check(d["completed"], DEGREE_CORE)
        ok = r["core <= completed (issubset)"]
        deg_rows += (f"<tr><td>{n}</td><td class='{'OK' if ok else 'MISSING'}'>{'Complete' if ok else 'Incomplete'}</td>"
                     f"<td>{escape(fmt(r['still needed (core - completed)']))}</td></tr>")
    html = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>Elective Registration Report</title><style>{CSS}</style></head><body>"
            f"<header><h1>Elective Registration Checker</h1><p>Set-based prerequisite, clash and degree validation</p></header><main>"
            + "".join(cards) +
            f"<section class='wide'><h2>Asha vs Bilal (requested courses)</h2><div class='scroll'><table><tr><th>Operation</th><th>Result</th></tr>{cmp_rows}</table></div></section>"
            f"<section class='wide'><h2>Degree core: <code>{escape(fmt(DEGREE_CORE))}</code></h2><div class='scroll'><table><tr><th>Student</th><th>Core status</th><th>Still needed</th></tr>{deg_rows}</table></div></section>"
            "</main></body></html>")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
