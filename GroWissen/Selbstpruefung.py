"""Abgleich des Registers mit dem geprüften Stand und Test der Fehlererkennung."""
import csv
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ORT = Path(__file__).resolve().parent
KOPF = ["Zeile", "ID_A", "ID_B", "Fach_A", "Fach_B", "Suchfrage"]
ref = json.loads((ORT / "Sollstand.json").read_text(encoding="utf-8"))
namen = ref["Faecher"]
soll = {nr: (sorted([(x, namen[x]), (y, namen[y])]), ref["Fragen"][i])
        for nr, (x, y, i) in ref["Zeilen"].items()}


def stimmt(daten):
    gesehen = set()
    for nr, x, y, a, b, frage in daten:
        if nr in gesehen or soll.get(nr) != (sorted([(x, a), (y, b)]), frage):
            return False
        gesehen.add(nr)
    return gesehen == set(soll)


def basis(daten):
    with tempfile.TemporaryDirectory() as tmp:
        ziel = Path(tmp)
        (ziel / "pruefen.py").write_bytes((ORT / "pruefen.py").read_bytes())
        with (ziel / "Fachpaare.csv").open("w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter=";").writerows([KOPF] + daten)
        lauf = subprocess.run([sys.executable, "-I", "pruefen.py"], cwd=ziel,
                              capture_output=True, timeout=10)
        if lauf.returncode and b"ValueError:" not in lauf.stderr:
            raise RuntimeError(lauf.stderr)
        return lauf.returncode == 0


def main():
    with (ORT / "Fachpaare.csv").open(encoding="utf-8", newline="") as f:
        kopf, *daten = csv.reader(f, delimiter=";")
    if kopf != KOPF or not stimmt(daten) or not basis(daten):
        raise SystemExit("Abweichung im Ausgangsregister")
    daten.sort(key=lambda r: int(r[0]))
    print("351 Zeilen stimmen mit dem Sollstand überein.")
    for fall in ("Doppelpaar", "Selbstbezug", "Fehlende Zeile", "Fachname",
                 "Doppelte Nummer", "Leere Frage", "Fragen vertauscht",
                 "Umgekehrte Reihenfolge", "Seitenwechsel"):
        d = [r.copy() for r in daten]
        if fall == "Doppelpaar":
            d[1][1:] = d[0][1:]
        elif fall == "Selbstbezug":
            d[0][2], d[0][4] = d[0][1], d[0][3]
        elif fall == "Fehlende Zeile":
            d.pop()
        elif fall == "Fachname":
            d[0][3] += "?"
        elif fall == "Doppelte Nummer":
            d[1][0] = d[0][0]
        elif fall == "Leere Frage":
            d[0][5] = ""
        elif fall == "Fragen vertauscht":
            d[0][5], d[2][5] = d[2][5], d[0][5]
        elif fall == "Umgekehrte Reihenfolge":
            d.reverse()
        else:
            d[0][1:5] = [d[0][2], d[0][1], d[0][4], d[0][3]]
        erwartet = fall in ("Umgekehrte Reihenfolge", "Seitenwechsel")
        alt, neu = basis(d), stimmt(d)
        print(f"{fall}: Basis={alt}, mit Sollabgleich={alt and neu}")
        if (alt and neu) != erwartet:
            raise SystemExit("Unerwartetes Ergebnis bei " + fall)


if __name__ == "__main__":
    main()
