"""Build stotte/aktivitet/enova2_timer.csv from stotte's hours list, the texts and the key below.

Usage: python scripts/build_enova2_aktivitetsliste.py <enova2_hours_person_month.csv> <out enova2_timer.csv>

The timesheets carry no comments and do not separate the tasks. The owner states
(2026-12-30) that the work was analysis of the operating data from Skiftestjørna and
modelling of grid load, connection charge and grid tariff with battery (activity H),
and adaptation of the solution and the module to what was learned there (activity A).
NOKKEL says how each person-month is divided between the two. It is an estimate, set
here in one place: change the default or add a person to change the division.
"""
import csv
import sys

src, out = sys.argv[1], sys.argv[2]

# Share of a person-month on each activity. "*" is everyone not named.
NOKKEL = {
    "*": {"H": 0.7, "A": 0.3},  # the owner's estimate, 2026-12-31
    # "Ron Wilson": {"H": 0.0, "A": 1.0},
}

H_TEKST = ("Analyse av driftsdata fra pilotanlegget på Skiftestjørna, der solceller, batteri og ladestasjon står bak "
           "samme måler. Dataene ble brukt til å modellere nettbelastningen fra et større anlegg og virkningen på "
           "anleggsbidrag og nettleie, med ulike profiler for produksjon og forbruk sammen med batteri.")

A_START = ("Tilpasning av løsningen for et større anlegg etter erfaringene fra Skiftestjørna: jording, overvåking med "
           "sensorer og kamera, og håndtering av feil. ")
P2 = "en kapslet enhet av panelramme og glass"
A_PERIODE = {
    "2025-01": f"I perioden ble den andre prototypen av modulen konstruert og bygget, {P2}.",
    "2025-05": f"I perioden ble den andre prototypen av modulen produsert, {P2}, og et foreløpig datablad ble utarbeidet.",
    "2025-07": "I perioden ble prototype 3 av modulen konstruert for støping hos produsent, med revidert hengsel støpt på.",
    "2025-08": "I perioden ble prototype 3 simulert termisk, og en lys variant av polyuretanen ble valgt for støping parallelt med den mørke.",
    "2025-09": "I perioden ble produksjonen av prototype 3 hos produsenten forberedt og fulgt opp.",
    "2025-10": "I perioden ble funnene fra evalueringen av prototype 3 hos produsenten gjennomgått og omsatt i endringer for neste prototyp.",
    "2025-11": "I perioden fikk prototype 4 revidert hengselgeometri, bedre tetting og justert panelhøyde.",
}
for m in ("2025-02", "2025-03", "2025-04"):
    A_PERIODE[m] = A_PERIODE["2025-01"]
A_PERIODE["2025-06"] = A_PERIODE["2025-05"]

C_TEKST = ("Vedlikehold på pilotanlegget på Skiftestjørna (105 kWp) for å holde datainnsamlingen til nettberegningene i gang. "
           "Erfaringene ble tatt med videre i konseptet for drift og vedlikehold av et større anlegg.")

# Hours with a record of their own, taken out before the key is applied.
# Taeo Laue has hours on every day 21-28 February 2025 incl. the weekend, the days of the
# maintenance at Skiftestjørna in the previous Enova project's report: 8+10+8+8+8+8+8 = 58 h.
FASTE = {("2025-02", "Taeo Laue"): [(58.0, C_TEKST, "C")]}

# Person-months left without text and letter: no source says what the hours were.
TOMME = {("2025-12", "Per Lindberg")}

TEKST = {"H": lambda m: H_TEKST, "A": lambda m: A_START + A_PERIODE[m]}


def fmt(h):
    return f"{h:.2f}".rstrip("0").rstrip(".")


with open(src, encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["maaned", "person", "type", "timer", "forslag_aktivitet", "aktivitetsbokstav"])
    for r in rows:
        key = (r["maaned"], r["person"])
        h = float(r["timer"])
        if key in TOMME:
            w.writerow([r["maaned"], r["person"], "lønn", fmt(h), "", ""])
            continue
        rest = h
        for hh, txt, letter in FASTE.get(key, []):
            w.writerow([r["maaned"], r["person"], "lønn", fmt(hh), txt, letter])
            rest -= hh
        andeler = NOKKEL.get(r["person"], NOKKEL["*"])
        assert abs(sum(andeler.values()) - 1) < 1e-9, r["person"]
        brukt = 0.0
        deler = [(b, a) for b, a in andeler.items() if a > 0]
        for i, (bokstav, andel) in enumerate(deler):
            # the last part takes what is left, so the parts always sum to the month's hours
            # parts are rounded to half hours, as the timesheets are kept
            hh = round(rest - brukt, 2) if i == len(deler) - 1 else round(rest * andel * 2) / 2
            brukt += hh
            w.writerow([r["maaned"], r["person"], "lønn", fmt(hh), TEKST[bokstav](r["maaned"]), bokstav])
print("ok", len(rows))
