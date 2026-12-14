#!/usr/bin/env python3
"""
exposure_register.py — turn Phase-2 findings into the client deliverable artefacts.

Input: a JSON file (a list of finding objects). Use --init to write a template you can
fill in. Output: a Markdown register table, a CSV, and a prioritised takedown task list
with deadlines.

A "finding" is the subject's OWN data found exposed online. This script only formats
findings you provide; it does not search anything.

Usage:
    python exposure_register.py --init findings.json
    python exposure_register.py findings.json --outdir ./out --subject "Mustermann"
"""
import argparse, csv, json, sys, datetime, pathlib

SENS_ORDER = {"Hoch": 0, "High": 0, "Mittel": 1, "Medium": 1, "Niedrig": 2, "Low": 2}

TEMPLATE = [
    {
        "source": "example-people-search.com",
        "url": "https://example-people-search.com/p/12345",
        "data_exposed": "Name, Wohnadresse, Telefonnummer",
        "sensitivity": "Hoch",
        "removal_method": "Opt-out-Formular + Art. 17 E-Mail",
        "legal_basis": "Art. 17 DSGVO",
        "status": "offen",
        "deadline_days": 30,
    }
]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def sens_key(f):
    return SENS_ORDER.get(str(f.get("sensitivity", "")).strip(), 3)


def deadline_date(days):
    try:
        d = int(days)
    except (TypeError, ValueError):
        return ""
    return (datetime.date.today() + datetime.timedelta(days=d)).isoformat()


def write_markdown(findings, out):
    lines = ["# Befundregister / Exposure register", ""]
    lines.append("| # | Quelle/Seite | Exponierte Daten | Sensibilität | Entfernungsweg | Rechtsgrundlage | Status |")
    lines.append("|---|---|---|---|---|---|---|")
    for i, f in enumerate(sorted(findings, key=sens_key), 1):
        src = f.get("source", "")
        url = f.get("url", "")
        src_cell = f"[{src}]({url})" if url else src
        lines.append("| {n} | {src} | {data} | {sens} | {method} | {law} | {status} |".format(
            n=i, src=src_cell, data=f.get("data_exposed", ""),
            sens=f.get("sensitivity", ""), method=f.get("removal_method", ""),
            law=f.get("legal_basis", ""), status=f.get("status", "offen")))
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_csv(findings, out):
    cols = ["source", "url", "data_exposed", "sensitivity", "removal_method",
            "legal_basis", "status", "deadline_days", "deadline_date"]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for row in sorted(findings, key=sens_key):
            r = {c: row.get(c, "") for c in cols}
            r["deadline_date"] = deadline_date(row.get("deadline_days"))
            w.writerow(r)


def write_tasks(findings, out, subject):
    lines = [f"# Maßnahmenplan / Takedown tasks — {subject}".rstrip(" —"), ""]
    buckets = {0: "## Priorität: Hoch", 1: "## Priorität: Mittel", 2: "## Priorität: Niedrig", 3: "## Priorität: Sonstige"}
    for level in sorted(buckets):
        rows = [f for f in findings if sens_key(f) == level]
        if not rows:
            continue
        lines.append(buckets[level])
        for f in rows:
            dd = deadline_date(f.get("deadline_days"))
            frist = f" — Frist: {dd}" if dd else ""
            lines.append(f"- [ ] {f.get('source','')}: {f.get('removal_method','')} "
                         f"({f.get('legal_basis','')}){frist}")
            if f.get("url"):
                lines.append(f"      {f['url']}")
        lines.append("")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("findings", nargs="?", help="findings JSON file")
    ap.add_argument("--init", metavar="PATH", help="write a template findings file and exit")
    ap.add_argument("--outdir", default="./out")
    ap.add_argument("--subject", default="")
    a = ap.parse_args()

    if a.init:
        pathlib.Path(a.init).write_text(json.dumps(TEMPLATE, ensure_ascii=False, indent=2),
                                        encoding="utf-8")
        print(f"Template written to {a.init}")
        return
    if not a.findings:
        ap.error("provide a findings JSON file, or use --init to create one")

    findings = load(a.findings)
    outdir = pathlib.Path(a.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    write_markdown(findings, outdir / "exposure_register.md")
    write_csv(findings, outdir / "exposure_register.csv")
    write_tasks(findings, outdir / "takedown_tasks.md", a.subject)
    hoch = sum(1 for f in findings if sens_key(f) == 0)
    print(f"{len(findings)} findings ({hoch} Hoch) → {outdir}/ "
          "[exposure_register.md, exposure_register.csv, takedown_tasks.md]")


if __name__ == "__main__":
    main()
