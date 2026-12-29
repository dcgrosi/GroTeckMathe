"""Gegenprobe: Findet der ModulModul-Planer alle gleich guten Wege?

Nur synthetische Testmodule. Keine Ausfuehrung von Modul-Arbeit,
kein Netz und kein Zugriff auf Nutzer- oder Originalspeicher.

Start im Ordner GroCode/werkstatt:
    python3 Gleichwertige-Modulwege-Pruefung.py

Die unabhaengige Gegenprobe sammelt alle kuerzesten Wege. Der bestehende
Planer liefert weiterhin nur einen Weg; die bekannte Luecke wird sichtbar
gemeldet, ohne den bisherigen CI-Lauf absichtlich zu blockieren.
"""
from collections import deque
from werkstatt import ModulModul, mod


def check(name, bedingung):
    if not bedingung:
        raise AssertionError(name)
    print("PASS | " + name)


def names(plan):
    return tuple(m.name for m in plan)


def alle_kuerzesten_wege(planer, gegeben, gesucht):
    """Unabhaengige Gegenprobe: alle Wege mit minimaler Modulanzahl sammeln.

    Gleiche Zielzustaende werden nicht verworfen, wenn sie in gleicher
    Tiefe ueber unterschiedliche Modulfolgen erreicht werden.
    """
    start = frozenset(gegeben)
    warteschlange = deque([(start, ())])
    kuerzeste_tiefe = {start: 0}
    ergebnisse = []
    ziel_tiefe = None

    while warteschlange:
        hat, weg = warteschlange.popleft()
        tiefe = len(weg)
        if ziel_tiefe is not None and tiefe > ziel_tiefe:
            break

        if gesucht in hat:
            ziel_tiefe = tiefe
            ergebnisse.append(names(weg))
            continue

        for modul in sorted(planer.module, key=lambda m: m.name):
            if not modul.erlaubt:
                continue
            if not modul.eingang <= hat or modul.ausgang in hat:
                continue

            neuer_zustand = hat | {modul.ausgang}
            neue_tiefe = tiefe + 1
            bekannte_tiefe = kuerzeste_tiefe.get(neuer_zustand)

            # Gleiche Tiefe: weiteren Weg behalten.
            # Groessere Tiefe: diesen Umweg nicht erneut verfolgen.
            if bekannte_tiefe is None:
                kuerzeste_tiefe[neuer_zustand] = neue_tiefe
                warteschlange.append((neuer_zustand, weg + (modul,)))
            elif bekannte_tiefe == neue_tiefe:
                warteschlange.append((neuer_zustand, weg + (modul,)))

    return sorted(set(ergebnisse))


def main():
    gegeben = {"frage"}

    # Fall 1: Zwei verschiedene Direktmodule erzeugen dasselbe Ziel.
    direkt = [
        mod("WEG_A", ["frage"], "antwort", "Direktweg A",
            lambda d: d["frage"]),
        mod("WEG_B", ["frage"], "antwort", "Direktweg B",
            lambda d: d["frage"]),
    ]
    planer = ModulModul(direkt)
    bekannte_direktwege = alle_kuerzesten_wege(planer, gegeben, "antwort")
    gefunden = names(planer.plan(gegeben, "antwort"))

    erwartet_direkt = [("WEG_A",), ("WEG_B",)]
    check("Unabhaengige Suche findet beide kuerzesten Direktwege",
          bekannte_direktwege == erwartet_direkt)
    check("Bestehender Planer liefert einen davon korrekt",
          gefunden in bekannte_direktwege)

    # Fall 2: Zwei unterschiedliche zweistufige Wege treffen am selben
    # Zielzustand ein.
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
    planer2 = ModulModul(mehrstufig)
    bekannte_mehrwege = alle_kuerzesten_wege(planer2, gegeben, "antwort")
    gefunden2 = names(planer2.plan(gegeben, "antwort"))

    erwartet_mehrwege = [
        ("A_START", "A_ZIEL"),
        ("B_START", "B_ZIEL"),
    ]
    check("Unabhaengige Suche findet beide kuerzesten Mehrfachwege",
          bekannte_mehrwege == erwartet_mehrwege)
    check("Bestehender Planer liefert einen davon korrekt",
          gefunden2 in bekannte_mehrwege)

    # Fall 3: Die bisherige Einzelauswahl bleibt reproduzierbar.
    umgekehrt = ModulModul(list(reversed(direkt)))
    gefunden_umgekehrt = names(umgekehrt.plan(gegeben, "antwort"))
    check("Bisherige Einzelauswahl bleibt reproduzierbar",
          gefunden_umgekehrt == gefunden)

    # Die unabhaengige Suche weist die Alternativen konkret nach.
    luecken = sum((
        len(bekannte_direktwege) > 1 and len((gefunden,)) < len(bekannte_direktwege),
        len(bekannte_mehrwege) > 1 and len((gefunden2,)) < len(bekannte_mehrwege),
    ))
    print("GEFUNDENE WEGE | direkt: " + repr(bekannte_direktwege))
    print("GEFUNDENE WEGE | mehrstufig: " + repr(bekannte_mehrwege))
    print(f"ERGEBNIS | 5 Gegenproben PASS; {luecken} konkrete "
          "Alternativen-Luecken erkannt.")
    print("HINWEIS | Der vorhandene Planer wurde nicht veraendert.")


if __name__ == "__main__":
    main()
