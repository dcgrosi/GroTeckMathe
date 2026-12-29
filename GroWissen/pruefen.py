import csv
from itertools import combinations
from pathlib import Path

with Path(__file__).with_name("Fachpaare.csv").open(encoding="utf-8") as datei:
    daten = list(csv.DictReader(datei, delimiter=";"))
namen = {}
paare = []
for r in daten:
    for s in ("A", "B"):
        k, f = r["ID_"+s], r["Fach_"+s]
        if not k or not f or namen.setdefault(k, f) != f:
            raise ValueError("Unklare Fachkennung")
    paare.append(tuple(sorted((r["ID_A"], r["ID_B"]))))
soll = set(combinations(sorted(namen), 2))
offen = sum(r["Suchfrage"].startswith("Offene Querfrage") for r in daten)
if len(namen) != 27 or len(paare) != 351 or set(paare) != soll or offen != 31:
    raise ValueError("Register weicht vom Stand 09.12.2026 ab")
print("27 Kennungen, 351 verschiedene Paare, 31 offene Querfragen")
probe = paare.copy()
probe[1] = probe[0]
if len(probe) != 351 or len(soll - set(probe)) != 1 or len(set(probe)) != 350:
    raise ValueError("Gegenprobe fehlgeschlagen")
print("Gegenprobe: 351 Zeilen, 350 verschiedene Paare. Es fehlt", soll - set(probe))
