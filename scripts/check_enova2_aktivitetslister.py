"""Check the two activity lists against stotte's hours list and voucher plan.

Usage: python scripts/check_enova2_aktivitetslister.py <enova2_timer.csv> <enova2_bilag.csv> <hours_person_month.csv> <plan.md>
"""
import csv
import re
import sys
from collections import defaultdict

timer, bilag, fasit, plan = sys.argv[1:5]
ok = True


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


mine = defaultdict(float)
rows = read(timer)
for r in rows:
    mine[(r["maaned"], r["person"])] += float(r["timer"])
    if r["type"] != "lønn":
        ok = False
        print("type:", r)
    if r["aktivitetsbokstav"] not in list("ABCDEFGHIJKL") + [""]:
        ok = False
        print("bokstav:", r)
    if bool(r["forslag_aktivitet"]) != bool(r["aktivitetsbokstav"]):
        ok = False
        print("tekst uten bokstav eller omvendt:", r["maaned"], r["person"])

want = {(r["maaned"], r["person"]): float(r["timer"]) for r in read(fasit)}
for k in sorted(set(mine) | set(want)):
    if abs(mine.get(k, 0) - want.get(k, 0)) > 1e-9:
        ok = False
        print("timer avviker:", k, mine.get(k), want.get(k))

print(f"timer: {len(rows)} rader, {len(mine)} personmåneder, {sum(mine.values()):g} t "
      f"(fasit {len(want)} personmåneder, {sum(want.values()):g} t)")
tomme = [(r["maaned"], r["person"], r["timer"]) for r in rows if not r["forslag_aktivitet"]]
print("uten tekst:", tomme)
lengder = sorted(len(r["forslag_aktivitet"]) for r in rows if r["forslag_aktivitet"])
print("tegn min/median/maks:", lengder[0], lengder[len(lengder) // 2], lengder[-1])
per_bokstav = defaultdict(float)
for r in rows:
    per_bokstav[r["aktivitetsbokstav"] or "-"] += float(r["timer"])
print("timer per bokstav:", dict(per_bokstav))

with open(plan, encoding="utf-8") as f:
    planned = re.findall(r"^\| (\d+-2025) \|", f.read(), flags=re.M)
b = read(bilag)
got = [r["bilag"] for r in b]
if set(got) != set(planned) or len(set(got)) != len(got):
    ok = False
    print("bilag avviker:", sorted(set(planned) - set(got)), sorted(set(got) - set(planned)))
print(f"bilag: {len(got)} rader (plan {len(set(planned))}), uten tekst: {[r['bilag'] for r in b if not r['beskrivelse']]}")
print("OK" if ok else "FEIL")
