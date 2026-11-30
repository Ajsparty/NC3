"""Build the printable scorecard page (one self-contained HTML file) from scorecard_<year>.csv.

Used by 05_scorecard.ipynb. The page has no external dependencies: open it in any browser,
or print it to PDF (letter, landscape) from the browser's print dialog.
"""
from __future__ import annotations

import html
import re
from datetime import date
from pathlib import Path

import pandas as pd

SECTIONS = {
    "Footprint": "How big is each institution in the regional economy?",
    "Retention": "How much of its payroll and taxes stays in the region and the host cities?",
    "Benefit": "What do residents near the job centers have?",
    "Impact": "What does the baseline imply for change?",
}
REPO_URL = "https://github.com/Ajsparty/NC3"


def _e(x) -> str:
    """HTML-escape a cell; blanks and NaN become an em dash."""
    if x is None or (isinstance(x, float) and pd.isna(x)) or str(x).strip() in ("", "nan"):
        return "—"
    return html.escape(str(x))

# Plain-language labels for the method and source codes stored in scorecard_<year>.csv
PLAIN = {
    "QCEW Ingham own2 total - own2 92": "QCEW: state-government jobs in Ingham outside public administration",
    "LEAP/ACFR T15": "Employer headcount (City of Lansing ACFR)",
    "QCEW own2 92, 3 counties (Eaton imputed)": "QCEW: state public administration, three counties",
    "QCEW own3 NAICS 92": "QCEW: local general government (cities, counties, townships)",
    "QCEW Eaton 3361 + Ingham (336-3363)": "QCEW: auto-manufacturing stand-in",
    "QCEW own3 all industries": "QCEW: all local government, including schools",
    "Sum of preferred E1": "Sum of preferred employment estimates",
    "Sum of alternative E1": "Sum of alternative employment estimates",
    "QCEW residual (high est.)": "QCEW average pay, state jobs outside public administration",
    "QCEW high est.": "QCEW average pay, auto manufacturing",
    "QCEW own2 92 (Ingham+Clinton; Eaton suppressed)": "QCEW average pay, state public administration",
    "QCEW own3 92 (core)": "QCEW average pay, local general government",
    "All transportation equipment (NAICS 336)": "QCEW average pay, all transportation equipment",
    "MSU (QCEW residual)": "QCEW ownership series",
    "GM auto cluster (336)": "QCEW auto industry",
    "State Gov (own2 PA)": "QCEW ownership series",
    "Local Gov core (own3 PA)": "QCEW ownership series",
    "LEAP headcount": "Employer headcount (City of Lansing ACFR)",
    "ACS-calibrated": "Where workers live: ACS commuting flows",
    "ACS-calibrated residence": "Where workers live: ACS commuting flows",
    "LODES as published": "Where workers live: LODES as published",
    "LODES residence": "Where workers live: LODES as published",
    "LODES": "Where workers live: LODES as published",
    "BS&A tax bills + ACFR estimate for Grand River": "Tax bills (BS&A) plus ACFR estimate for Grand River",
    "ACS 5-year (± 90% margin of error)": "ACS 5-year, ± 90% margin of error",
    "ACS tracts within 2 km (or nearest 3)": "ACS tracts within 2 km of the site",
    "Comparison": "Region, non-student tracts",
    "90% significance test (notebook 04)": "Tested at 90% confidence",
    "Classification without significance test (notebook 03)": "Without a significance test",
    "Location quotients, 4-digit private detail": "Location quotients, 4-digit industry detail",
    "Notebook 02 model on the preferred E1 payroll; city rates 1% residents / 0.5% non-residents":
        "Model: city rates of 1% (residents) and 0.5% (non-residents) applied to preferred payroll",
    "Notebook 04 translator": "Per-100-jobs translator (notebook 04)",
}


def _p(x) -> str:
    """Plain-language, escaped version of a method or source label."""
    return _e(PLAIN.get(str(x).strip(), x))


def _verdict_class(v) -> str:
    v = "" if pd.isna(v) else str(v)
    for key, cls in [("Robust", "robust"), ("Directional", "directional"),
                     ("Not supported", "notsupported"), ("Inconclusive", "inconclusive")]:
        if v.startswith(key):
            return cls
    return "other" if v.strip() else "none"


def _first_number(s) -> float | None:
    m = re.search(r"-?\d[\d,]*\.?\d*", str(s))
    return float(m.group().replace(",", "")) if m else None


def _rows(sc: pd.DataFrame, code: str) -> pd.DataFrame:
    return sc[sc["indicator"].str.match(rf"{code}\b")]


def _range(sc: pd.DataFrame, code: str, col: str) -> str:
    vals = [_first_number(v) for v in _rows(sc, code)[col]]
    vals = [v for v in vals if v is not None]
    return f"{min(vals):.0f}–{max(vals):.0f}%"


def _headlines(sc: pd.DataFrame) -> list[tuple[str, str, str]]:
    """(big number, what it means, alternative) for the tiles at the top of the page."""
    e2 = _rows(sc, "E2").iloc[0]
    w2 = _rows(sc, "W2").iloc[0]
    t4 = sc[sc["indicator"].str.startswith("T4 GM + State")].iloc[0]
    x1 = _rows(sc, "X1").iloc[0]
    pct = lambda s: re.search(r"\d+%", str(s)).group()
    return [
        (pct(e2["preferred"]), f"of regional jobs are at the Big 4 ({e2['preferred'].split('(')[1].rstrip(')')})",
         f"Alternative: {pct(e2['alternative'])}"),
        (_range(sc, "W1", "preferred"), "of Big 4 jobs are held by residents of the three counties",
         f"Alternative: {_range(sc, 'W1', 'alternative')}"),
        (_range(sc, "W1b", "preferred"), "of Big 4 jobs are held by residents of the city where the job is",
         f"Alternative: {_range(sc, 'W1b', 'alternative')}"),
        (pct(w2["preferred"]), f"of Big 4 payroll goes to workers outside the region ({w2['preferred'].split(' (')[0]})",
         f"Alternative: {pct(w2['alternative'])}"),
        (t4["preferred"], f"of Lansing's {re.search(r'[$][0-9.]+M', str(t4['note'])).group()} city income tax comes from GM and State workers",
         f"Alternative: {t4['alternative']}"),
        (x1["preferred"], "of the region's export jobs are state government, including MSU",
         f"Alternative: {x1['alternative']}"),
    ]


CSS = """
:root{--ink:#1d2321;--muted:#5f6b66;--line:#d9dfdc;--brand:#18453b;--brand-soft:#e8f0ed;--gold:#b8892d;
--g-bg:#e3f2e5;--g-fg:#1d6b39;--a-bg:#fbf0d9;--a-fg:#8a5a00;--r-bg:#fbe7e7;--r-fg:#a12828;--n-bg:#eeeeec;--n-fg:#55595a}
*{box-sizing:border-box}
body{margin:0;background:#f5f6f4;color:var(--ink);font:14px/1.45 "Segoe UI",Calibri,Arial,sans-serif}
.page{max-width:1100px;margin:0 auto;padding:32px 24px 48px;background:#fff}
header{border-bottom:3px solid var(--brand);padding-bottom:14px;margin-bottom:18px}
.kicker{color:var(--gold);font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:12px}
h1{margin:4px 0 6px;font-size:28px;color:var(--brand);line-height:1.15}
.sub{color:var(--muted);margin:0}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0 20px}
.tile{border:1px solid var(--line);border-top:4px solid var(--brand);border-radius:6px;padding:12px 14px}
.tile .big{font-size:30px;font-weight:700;color:var(--brand);line-height:1.1}
.tile .what{margin:4px 0 6px}
.tile .alt{color:var(--muted);font-size:12px}
.read{background:var(--brand-soft);border-radius:6px;padding:12px 16px;margin-bottom:22px}
.read h2{font-size:15px;margin:0 0 6px;color:var(--brand)}
.read p{margin:0 0 8px}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:13px}
.chip{display:inline-block;padding:2px 8px;border-radius:10px;font-size:12px;font-weight:600;white-space:nowrap}
.robust{background:var(--g-bg);color:var(--g-fg)}.directional{background:var(--a-bg);color:var(--a-fg)}
.notsupported{background:var(--r-bg);color:var(--r-fg)}.inconclusive,.other{background:var(--n-bg);color:var(--n-fg)}
.vtext{display:block;font-size:12px;color:var(--muted);margin-top:3px}
section{margin-top:26px;break-inside:auto}
section h2{font-size:20px;color:var(--brand);margin:0}
section .q{color:var(--muted);margin:2px 0 10px}
.wrap{overflow-x:auto}
table{width:100%;border-collapse:collapse;font-size:13px}
th{text-align:left;font-size:11px;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);border-bottom:2px solid var(--line);padding:6px 8px}
td{vertical-align:top;border-bottom:1px solid var(--line);padding:7px 8px}
tr{break-inside:avoid}
td.ind{width:24%}td.who{width:15%}td.val{width:21%}td.ver{width:19%}
.ind b{display:block}.src{display:block;color:var(--muted);font-size:11px;margin-top:3px}
.val b{font-size:14px}.meth{display:block;color:var(--muted);font-size:11px;margin-top:2px}
.note{display:block;font-style:italic;color:var(--muted);font-size:11px;margin-top:3px}
footer{margin-top:30px;border-top:1px solid var(--line);padding-top:12px;color:var(--muted);font-size:12px}
footer p{margin:0 0 6px}
@media (max-width:760px){.tiles{grid-template-columns:1fr}.page{padding:20px 16px}table{min-width:680px}}
@media print{@page{size:letter landscape;margin:0.4in}body{background:#fff;font-size:10px}.page{padding:0;max-width:none}
header{margin-bottom:10px;padding-bottom:8px}h1{font-size:20px}.tiles{grid-template-columns:repeat(6,1fr);gap:6px;margin:8px 0 10px}
.tile{padding:6px 8px}.tile .big{font-size:18px}.tile .what{font-size:9.5px}.read{padding:8px 12px;margin-bottom:10px}
section{margin-top:12px}section h2{font-size:15px;break-after:avoid}section .q{margin:0 0 4px}table{font-size:9.5px}
td{padding:3px 6px}th{padding:3px 6px}.meth,.src,.note,.vtext{font-size:8.5px}.val b{font-size:10px}footer{margin-top:12px}}
"""


def build_scorecard_html(sc: pd.DataFrame, year: int = 2025) -> str:
    tiles = "".join(
        f'<div class="tile"><div class="big">{_e(big)}</div><div class="what">{_e(what)}</div>'
        f'<div class="alt">{_e(alt)}</div></div>' for big, what, alt in _headlines(sc))

    sections = []
    for name, question in SECTIONS.items():
        part = sc[sc["section"] == name]
        body = []
        for indicator, grp in part.groupby("indicator", sort=False):
            n = len(grp)
            src = grp["source"].dropna().iloc[0] if grp["source"].notna().any() else ""
            for i, (_, r) in enumerate(grp.iterrows()):
                cls = _verdict_class(r["verdict"])
                label = {"robust": "Robust", "directional": "Directional", "notsupported": "Not supported",
                         "inconclusive": "Inconclusive"}.get(cls)
                if label:
                    detail = str(r["verdict"])[len(label):].lstrip(": ").strip()
                    verdict = f'<span class="chip {cls}">{label}</span>' + (f'<span class="vtext">{_e(detail)}</span>' if detail else "")
                elif cls == "other":
                    verdict = f'<span class="chip other">{_e(r["verdict"])}</span>'
                else:
                    verdict = "—"
                note = f'<span class="note">{_e(r["note"])}</span>' if _e(r["note"]) != "—" else ""
                first = (f'<td class="ind" rowspan="{n}"><b>{_e(indicator)}</b><span class="src">Source: {_p(src)}</span></td>'
                         if i == 0 else "")
                alt = (f'<b>{_e(r["alternative"])}</b><span class="meth">{_p(r["alternative_method"])}</span>'
                       if _e(r["alternative"]) != "—" else "—")
                body.append(f'<tr>{first}<td class="who">{_e(r["institution_or_place"])}</td>'
                            f'<td class="val"><b>{_e(r["preferred"])}</b><span class="meth">{_p(r["preferred_method"])}</span>{note}</td>'
                            f'<td class="val">{alt}</td><td class="ver">{verdict}</td></tr>')
        sections.append(
            f'<section><h2>{name}</h2><p class="q">{question}</p><div class="wrap"><table>'
            f'<thead><tr><th>Indicator</th><th>Institution or place</th><th>Preferred estimate</th>'
            f'<th>Alternative estimate</th><th>Verdict</th></tr></thead><tbody>{"".join(body)}</tbody></table></div></section>')

    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Big 4 Community Wealth Scorecard {year}</title><style>{CSS}</style></head>
<body><div class="page">
<header><div class="kicker">Lansing Growth Fund · CMSE 495 Team NC3</div>
<h1>Big 4 Community Wealth Scorecard, {year} baseline</h1>
<p class="sub">Michigan State University, General Motors, State Government and Local Government in Greater Lansing
(Clinton, Eaton and Ingham counties). Built from public data only.</p></header>
<div class="tiles">{tiles}</div>
<div class="read"><h2>How to read this scorecard</h2>
<p>Public sources often measure the same thing in different ways. Instead of a range, each indicator gives a
<b>preferred estimate</b> (the most direct method, the number to quote) and an <b>alternative estimate</b>
(a second defensible method). The verdict says whether the conclusion holds under both.</p>
<div class="legend"><span><span class="chip robust">Robust</span> holds under both methods</span>
<span><span class="chip directional">Directional</span> same direction, very different size</span>
<span><span class="chip notsupported">Not supported</span> the methods disagree on the conclusion</span>
<span><span class="chip inconclusive">Inconclusive</span> cannot be judged with public data</span></div></div>
{"".join(sections)}
<footer><p>Before calling a year-to-year change real, apply the rules in <code>notebooks/outputs/impact_change_rules.csv</code>.
Indicators marked Not supported or Inconclusive are not used in headline statements.</p>
<p>Generated on {date.today():%B %d, %Y} by <code>notebooks/05_scorecard.ipynb</code> from
<code>notebooks/outputs/scorecard_{year}.csv</code>. Code and instructions: <a href="{REPO_URL}">{REPO_URL}</a>.</p></footer>
</div></body></html>"""


def write_scorecard_page(sc: pd.DataFrame, path: Path, year: int = 2025) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_scorecard_html(sc, year), encoding="utf-8")
    return path
