"""Assemble the auditor package for ENOVA2 (Storavatnet FPV Utredning, Enova 25/30755).

The package is a folder of separately numbered files, the way the neighbour
project ../fjordgata30 delivers to the auditor: a cover document, the project
accounts as PDF and spreadsheet, the final report and the basis documents.

    python scripts/build_enova2_revisorpakke.py [--stotte ../stotte] [--out temp/enova2_revisorpakke]

Reads from ../stotte (never writes there):
  out/sunlit_sea/reports/ENOVA2/enova2_prosjektregnskap.md and .xlsx
  background/laws/funders/enova/kontrollhandlinger_v3.pdf
  legacy/sunlitsea/enova2/ (signed grant letter, extension application, Enova's mail)
Reads from this repo: the cover document, the final report and the request to Enova
under funding/deliverables/.
Writes only into the output folder. PDFs are made with scripts/md_to_sunlit_report.py.
The spreadsheet and the original PDFs are copied unchanged.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DELIV = REPO / "funding" / "deliverables"


def pdf(src: Path, dst: Path) -> None:
    cmd = [sys.executable, str(REPO / "scripts" / "md_to_sunlit_report.py"), str(src), "-o", str(dst)]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0 or not dst.is_file():
        tail = (res.stdout + res.stderr)[-1500:]
        raise SystemExit(f"PDF failed for {src.name}:\n{tail}")


def tilpass(text: str, fil: Path) -> str:
    """Apply this repo's own wording to the prose of the accounts from ../stotte.

    ../stotte delivers the accounts as a draft: the figures, tables and controls are
    theirs, the words addressed to Enova and the auditor are settled here. The file
    lists replacements as {"finn": ..., "erstatt": ..., "grunn": ...}. A replacement
    may only touch running text: a line of a table (starting with "|") is refused,
    so no figure can be changed here. A text that is not found is reported, not an
    error, since ../stotte may have changed the sentence in the meantime.
    """
    if not fil.is_file():
        return text
    for t in json.loads(fil.read_text(encoding="utf-8")).get("tilpasninger", []):
        finn, erstatt = t["finn"], t["erstatt"]
        if any(ln.lstrip().startswith("|") for ln in (finn + "\n" + erstatt).splitlines()):
            raise SystemExit(f"tilpasning refused, it touches a table row: {finn[:60]}")
        if finn in text:
            text = text.replace(finn, erstatt)
            print(f"  wording adjusted: {finn[:60]}...")
        else:
            print(f"  wording NOT found (already changed in ../stotte?): {finn[:60]}...")
    return text


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--stotte", type=Path, default=REPO.parent / "stotte")
    ap.add_argument("--out", type=Path, default=REPO / "temp" / "enova2_revisorpakke")
    args = ap.parse_args()
    st, out = args.stotte.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    for gammel_fil in out.iterdir():
        if gammel_fil.is_file() and "soknad_og_endringsmelding" not in gammel_fil.name:
            gammel_fil.unlink()
    work = out / "_arbeid"
    work.mkdir(parents=True, exist_ok=True)

    acc_dir = st / "out" / "sunlit_sea" / "reports" / "ENOVA2"
    acc_md = acc_dir / "enova2_prosjektregnskap.md"
    legacy = st / "legacy" / "sunlitsea" / "enova2"

    # The accounts carry no frontmatter of their own: add title, language and no contents page.
    # They are mostly wide tables: landscape pages and a smaller type size.
    body = acc_md.read_text(encoding="utf-8")
    body = tilpass(body, REPO / "stotte" / "tilpasning" / "enova2_prosjektregnskap.json")
    lines = body.splitlines()
    if lines and lines[0].startswith("# "):
        lines = lines[1:]  # the title comes from the frontmatter below
    # The wide invoice and hours tables start on a page of their own; otherwise the
    # table head is set above the section heading at a page break.
    lines = [("\\newpage\n\n" + ln) if ln.startswith(("## 5.", "## 6.", "## Vedlegg A")) else ln for ln in lines]
    staged_text = ('---\ntitle: "Prosjektregnskap – Storavatnet FPV Utredning"\n'
                   'subtitle: "Enova, sak 25/30755"\nlang: nb\ntoc: false\nlandscape: true\n---\n\n'
                   '\\footnotesize\n\\setlength{\\tabcolsep}{3pt}\n\n' + "\n".join(lines) + "\n")
    staged = work / "prosjektregnskap.md"
    staged.write_text(staged_text, encoding="utf-8")

    # The request to Enova is a plain-text mail: keep its lines, give it a title.
    req = (DELIV / "2026-11-27_enova2_anmodning_kostnader_for_oppstart.md").read_text(encoding="utf-8")
    req_lines = [ln.rstrip() for ln in req.splitlines()]
    req_md = ('---\ntitle: "Anmodning til Enova om kostnader fra før avtalt start"\nlang: nb\ntoc: false\n---\n\n'
              + "\n".join((ln + "  ") if ln else "" for ln in req_lines) + "\n")
    staged_req = work / "anmodning.md"
    staged_req.write_text(req_md, encoding="utf-8")

    pdf(DELIV / "2026-12-30_enova2_revisorpakke.md", out / "1_revisorpakke_enova2.pdf")
    pdf(staged, out / "2_prosjektregnskap_enova2.pdf")
    shutil.copyfile(acc_dir / "enova2_prosjektregnskap.xlsx", out / "3_prosjektregnskap_enova2.xlsx")
    # The bank proof is made in ../stotte and copied unchanged when it exists.
    bank = acc_dir / "enova2_kontoutskrift_betalinger.pdf"
    if bank.is_file():
        shutil.copyfile(bank, out / "4_kontoutskrift_betalinger_enova2.pdf")
    pdf(DELIV / "2026-12-30_enova2_sluttrapport.md", out / "5_sluttrapport_enova2.pdf")
    shutil.copyfile(st / "background" / "laws" / "funders" / "enova" / "kontrollhandlinger_v3.pdf",
                    out / "6_enova_avtalte_kontrollhandlinger.pdf")
    shutil.copyfile(legacy / "Signert tilskuddsbrev i retur.pdf", out / "7_tilskuddsbrev_signert.pdf")
    shutil.copyfile(legacy / "Soknad_utvidet_prosjektperiode.pdf", out / "8_soknad_utvidet_prosjektperiode.pdf")
    shutil.copyfile(legacy / "enova_mail.txt", out / "8_enovas_vedtak_forlengelse.txt")
    pdf(staged_req, out / "9_anmodning_kostnader_for_oppstart.pdf")

    shutil.rmtree(work)
    mangler = acc_dir / "enova2_prosjektregnskap_mangler.md"
    print(f"package: {out}")
    for p in sorted(out.iterdir()):
        if p.is_file():
            print(f"  {p.name}  {p.stat().st_size} bytes")
    print(f"accounts generated: {acc_md.stat().st_mtime:.0f} (epoch), "
          f"'mangler' file present: {mangler.is_file()}")
    if not (out / "4_kontoutskrift_betalinger_enova2.pdf").is_file():
        print("  not in the package: 4_kontoutskrift_betalinger_enova2.pdf "
              "(enova2_kontoutskrift_betalinger.pdf is not made in ../stotte yet)")
    if not (out / "10_soknad_og_endringsmelding.pdf").is_file():
        print("  not in the package: 10_soknad_og_endringsmelding.pdf (from Enova's portal)")

if __name__ == "__main__":
    main()
