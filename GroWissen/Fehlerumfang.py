"""GroTeck Hausmeisterservice · GroWissen 05 · keine Auftragsfreigabe."""
import csv
from pathlib import Path
from Modulprobe import faelle

def vorschlag(wege, gut, fehler, umfang):
    if fehler and umfang != "einzeln":
        return "-"
    frei = set(wege) - set(fehler)
    if len(wege) == 1 and frei:
        return wege
    bestaetigt = frei.intersection(gut)
    return next(iter(bestaetigt)) if len(bestaetigt) == 1 else "-"


def main():
    with Path(__file__).with_name("Fachpaare.csv").open(encoding="utf-8") as f:
        ids = {r["Zeile"]: (r["ID_A"], r["ID_B"]) for r in csv.DictReader(f, delimiter=";")}
    for nr, paar in {"14": ("CS","ECO"), "27": ("CS","F-STAT"), "274": ("ECO","F-STAT")}.items():
        if ids.get(nr) != paar:
            raise ValueError(nr)
    # Erwartete Vorschläge je Fall vor dem Vergleich festgelegt.
    soll = ["A", "-", "-", "-", "A", "-", "A--", "-"]
    if len(faelle) != len(soll):
        raise ValueError("Fallzahl geändert")
    konflikte = [[], [], []]
    rueckfragen = [[], [], []]
    zahl = 0
    for i, (n, gut, fehler, alt, laufzeit) in enumerate(faelle):
        umfang = ["einzeln", "gemeinsam", "ungeklärt"] if fehler else ["kein Fehler"]
        for j, art in enumerate(umfang):
            erwartet = soll[i][j] if i == 6 else soll[i]
            neu = vorschlag("AB"[:n], gut, fehler, art)
            fall = (i+1, art)
            if neu != erwartet:
                raise ValueError(fall)
            for k, wahl in enumerate((alt, laufzeit, neu)):
                if wahl != erwartet:
                    (rueckfragen if wahl == "-" else konflikte)[k].append(fall)
            print(fall, alt, laufzeit, neu)
            zahl += 1
    print(zahl, "Varianten")
    for k, name in enumerate(("Erfahrung", "Laufzeit", "Entwurf")):
        print(name, "abweichende Auswahl", len(konflikte[k]), "zusätzliche Vorlage", len(rueckfragen[k]))


if __name__ == "__main__":
    main()
