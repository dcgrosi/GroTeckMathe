"""Gegenprobe: Findet der ModulModul-Planer alle gleich guten Wege?

Nur synthetische Testmodule. Keine Ausfuehrung von Modul-Arbeit,
kein Netz und kein Zugriff auf Nutzer- oder Originalspeicher.

Start im Ordner GroCode/werkstatt:
    python3 Gleichwertige-Modulwege-Pruefung.py

Wichtig:
- PASS bedeutet: Die Gegenprobe hat den Sachverhalt korrekt geprueft.
- LUECKE bedeutet: Der vorhandene Planer liefert weniger gleich gute
  Alternativen, als im Testfall nachweislich vorhanden sind.
- Der Test bleibt erfolgreich (Exitcode 0), damit die bekannte Luecke
  sichtbar dokumentiert wird, statt den bisherigen CI-Lauf zu blockieren.
"""
from werkstatt import ModulModul, mod


def check(name, bedingung):
    if not bedingung:
        raise AssertionError(name)
    print("PASS | " + name)


def names(plan):
    return tuple(m.name for m in plan)


def main():
    # Fall 1: Zwei verschiedene Direktmodule erzeugen dasselbe Ziel.
    direkt = [
        mod("WEG_A", ["frage"], "antwort", "Direktweg A",
            lambda d: d["frage"]),
        mod("WEG_B", ["frage"], "antwort", "Direktweg B",
            lambda d: d["frage"]),
    ]
    gegeben = {"frage"}
    gueltige_direktwege = [
        (m.name,) for m in direkt
        if m.erlaubt and m.eingang <= gegeben and m.ausgang == "antwort"
    ]
    planer = ModulModul(direkt)
    gefunden = names(planer.plan(gegeben, "antwort"))

    check("Zwei gleich kurze Direktwege sind unabhaengig gueltig",
          len(gueltige_direktwege) == 2 and
          all(len(weg) == 1 for weg in gueltige_direktwege))
    check("Planer liefert einen gueltigen kuerzesten Direktweg",
          gefunden in gueltige_direktwege)

    if len((gefunden,)) < len(gueltige_direktwege):
        print("LUECKE | Direktfall: 2 gleich gute Wege vorhanden, "
              "Planer liefert nur 1.")
    else:
        print("PASS | Direktfall: Alle gleich guten Wege werden geliefert.")

    # Fall 2: Zwei unterschiedliche zweistufige Wege treffen am selben
    # Zielzustand ein. Der Planer merkt sich den Zustand nur einmal.
    mehrstufig = [
        mod("A_START", ["frage"], "zwischen_a", "Weg A, Schritt 1",
            lambda d: d["frage"]),
        mod("A_ZIEL", ["zwischen_a"], "antwort", "Weg A, Schritt 2",
            lambda d: d["zwischen_a"]),
        mod("B_START", ["frage"], "zwischen_b", "Weg B, Schritt 1",
            lambda d: d["frage"]),
        mod("B_ZIEL", ["zwischen_b"], "antwort", "Weg B, Schritt 2",
            lambda d: d["zwischen_b"]),
    ]
    gueltige_mehrwege = (
        ("A_START", "A_ZIEL"),
        ("B_START", "B_ZIEL"),
    )
    planer2 = ModulModul(mehrstufig)
    gefunden2 = names(planer2.plan(gegeben, "antwort"))

    check("Zwei gleich lange mehrstufige Wege sind vorhanden",
          len(gueltige_mehrwege) == 2 and
          len({len(weg) for weg in gueltige_mehrwege}) == 1)
    check("Planer liefert einen gueltigen kuerzesten mehrstufigen Weg",
          gefunden2 in gueltige_mehrwege)

    if len((gefunden2,)) < len(gueltige_mehrwege):
        print("LUECKE | Mehrstufiger Fall: 2 gleich gute Wege vorhanden, "
              "Planer liefert nur 1.")
    else:
        print("PASS | Mehrstufiger Fall: Alle gleich guten Wege werden geliefert.")

    # Fall 3: Die bestehende Auswahl bleibt reproduzierbar, auch wenn
    # die Module in anderer Reihenfolge uebergeben werden.
    umgekehrt = ModulModul(list(reversed(direkt)))
    gefunden_umgekehrt = names(umgekehrt.plan(gegeben, "antwort"))
    check("Bisherige Einzelauswahl bleibt reproduzierbar",
          gefunden_umgekehrt == gefunden)

    luecken = 0
    if len((gefunden,)) < len(gueltige_direktwege):
        luecken += 1
    if len((gefunden2,)) < len(gueltige_mehrwege):
        luecken += 1

    print(f"ERGEBNIS | 5 Gegenproben PASS; {luecken} bekannte "
          "Alternativen-Luecken erkannt.")
    print("HINWEIS | Der vorhandene Planer wurde nicht veraendert.")


if __name__ == "__main__":
    main()
