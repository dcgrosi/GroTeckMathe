"""GroTeck Hausmeisterservice · GroWissen 04 · isolierte Auswahlprüfung."""
import csv
import sys
import tempfile
from pathlib import Path
from types import ModuleType

# Anzahl Wege, bestätigte Wege, Fehler, beobachtete Wahl beider Module
faelle = [
    (1, "", "", "A", "A"),
    (1, "", "A", "A", "-"),
    (1, "A", "A", "A", "-"),
    (2, "", "", "-", "-"),
    (2, "A", "", "A", "A"),
    (2, "AB", "", "-", "-"),
    (2, "A", "B", "A", "-"),
    (2, "A", "A", "-", "-"),
]


def messen(ordner):
    # Der echte Netzwerkbestand bleibt außerhalb dieses Tests.
    basis = ModuleType("probe")
    basis.nodes = {"A", "B"}
    basis.angebote = {}
    basis.tor = lambda *werte: "WEITER" if all(werte) else "VORLEGEN"
    basis.waehle = lambda *args: {"modul": next(iter(basis.angebote))}
    sys.modules["probe"] = basis
    sys.path.insert(0, str(ordner.resolve()))
    import erfahrung
    import laufzeitwahl
    with tempfile.TemporaryDirectory() as tmp:
        for i, (n, gut, fehler, _, _) in enumerate(faelle):
            p = Path(tmp) / str(i)
            angebote = {k: {"Flur"} for k in "AB"[:n]}
            for wert, wege in [("BESTAETIGT", gut), ("FEHLER", fehler)]:
                for k in wege:
                    erfahrung.merken(p, "Flur", k, wert, "Probe")
            a = erfahrung.wahl(p, "Flur", angebote)[1]
            b = laufzeitwahl.auswahl(p, "Flur", angebote, "DENNIS", True)["modul"]
            yield (a or "-", b or "-")


def main():
    with Path(__file__).with_name("Fachpaare.csv").open(encoding="utf-8") as f:
        ids = {r["Zeile"]: (r["ID_A"], r["ID_B"]) for r in csv.DictReader(f, delimiter=";")}
    if ids["14"] != ("CS", "ECO") or ids["27"] != ("CS", "F-STAT"):
        raise ValueError("Fachbezug geändert")
    daten = [r[3:] for r in faelle]
    if len(sys.argv) == 2:
        aktuell = list(messen(Path(sys.argv[1])))
        if aktuell != daten:
            raise ValueError(("Neue Messergebnisse", aktuell))
        print("Beide Originalmodule isoliert nachgemessen")
    else:
        print("Auswertung der gespeicherten Beobachtungen")
    for j in range(2):
        auswahl = [i for i, r in enumerate(daten) if r[j] != "-"]
        konflikt = [i+1 for i in auswahl if daten[i][j] in faelle[i][2]]
        print(("Erfahrungswahl", "Laufzeitwahl")[j], len(auswahl), "Auswahlen, Konfliktfälle", konflikt)
    print("Abweichende Fälle", [i+1 for i, (a,b) in enumerate(daten) if a != b])


if __name__ == "__main__":
    main()
