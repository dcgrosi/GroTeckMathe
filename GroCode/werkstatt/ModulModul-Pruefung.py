"""Gegenprobe fuer den vorhandenen ModulModul-Planer.
Nur kuenstliche Testmodule; keine Nutzerdaten, kein Netz, kein Speicher.
Start im Ordner GroCode/werkstatt:
    python3 ModulModul-Pruefung.py
"""
from werkstatt import ModulModul, mod


def check(name, bedingung):
    if not bedingung:
        raise AssertionError(name)
    print("PASS | " + name)


def main():
    # 1. Ein direkter Weg wird gefunden.
    direkt = ModulModul([
        mod("DIREKT", ["frage"], "antwort", "Direktweg",
            lambda d: d["frage"])
    ])
    check("Direkter Weg", [m.name for m in direkt.plan({"frage"}, "antwort")] == ["DIREKT"])

    # 2. Ein mehrstufiger Weg wird in richtiger Reihenfolge gefunden.
    kette = ModulModul([
        mod("SCHRITT1", ["frage"], "zwischen", "Erster Schritt",
            lambda d: d["frage"]),
        mod("SCHRITT2", ["zwischen"], "antwort", "Zweiter Schritt",
            lambda d: d["zwischen"]),
    ])
    check("Mehrstufiger Weg", [m.name for m in kette.plan({"frage"}, "antwort")] ==
          ["SCHRITT1", "SCHRITT2"])

    # 3. Der Planer bevorzugt weniger Module, nicht einen laengeren Umweg.
    kurz = ModulModul([
        mod("UMWEG1", ["frage"], "x", "Umweg",
            lambda d: d["frage"]),
        mod("UMWEG2", ["x"], "antwort", "Umweg",
            lambda d: d["x"]),
        mod("DIREKT", ["frage"], "antwort", "Direkt",
            lambda d: d["frage"]),
    ])
    check("Kuerzester Modulweg", [m.name for m in kurz.plan({"frage"}, "antwort")] == ["DIREKT"])

    # 4. Ein fehlender Eingang und ein Zyklus ohne Startwert ergeben keine Loesung.
    luecke = ModulModul([
        mod("BRAUCHT_X", ["x"], "antwort", "Nicht verfuegbar",
            lambda d: d["x"])
    ])
    check("Fehlender Eingang bleibt LUECKE", luecke.plan({"frage"}, "antwort") is None)
    kreis = ModulModul([
        mod("A", ["b"], "a", "Kreis", lambda d: d["b"]),
        mod("B", ["a"], "b", "Kreis", lambda d: d["a"]),
    ])
    check("Kreis ohne Startwert bleibt LUECKE", kreis.plan(set(), "a") is None)

    # 5. Gesperrte Module duerfen nicht in den Plan.
    gesperrt = ModulModul([
        mod("GESPERRT", ["frage"], "antwort", "Nicht erlaubt",
            lambda d: d["frage"], erlaubt=False)
    ])
    check("Gesperrtes Modul wird ausgelassen", gesperrt.plan({"frage"}, "antwort") is None)

    # 6. Bereits vorhandenes Ziel braucht keine Aktivierung.
    check("Vorhandenes Ziel braucht keinen Modulschritt", kette.plan({"antwort"}, "antwort") == ())

    # 7. Planung fuehrt keine Modul-Arbeit aus.
    aufrufe = []
    nur_plan = ModulModul([
        mod("NICHT_AUSFUEHREN", ["frage"], "antwort", "Planprobe",
            lambda d: aufrufe.append(d["frage"]))
    ])
    nur_plan.plan({"frage"}, "antwort")
    check("Planung fuehrt keine Arbeit aus", aufrufe == [])

    # 8. Bei gleich kurzen Wegen wird nur ein alphabetisch erster Weg geliefert.
    gleich = ModulModul([
        mod("ZWEI", ["frage"], "antwort", "Gleichwertig", lambda d: d["frage"]),
        mod("EINS", ["frage"], "antwort", "Gleichwertig", lambda d: d["frage"]),
    ])
    check("Gleichstand wird reproduzierbar aufgeloest",
          [m.name for m in gleich.plan({"frage"}, "antwort")] == ["EINS"])
    check("Gleich gute Alternativen werden nicht gesammelt", len(gleich.plan({"frage"}, "antwort")) == 1)

    # 9. Ausfuehrung verlangt die Wurzel und meldet aktive/schlafende Module.
    try:
        direkt.ausfuehren({"frage": "Hallo"}, "antwort")
    except ValueError:
        wurzel_ok = True
    else:
        wurzel_ok = False
    check("Wurzelpflicht", wurzel_ok)
    ergebnis = direkt.ausfuehren({"WURZEL": "DENNIS", "frage": "Hallo"}, "antwort")
    check("Ergebnis des ausgewaehlten Moduls", ergebnis["ergebnis"] == "Hallo")
    check("Aktive Module werden benannt", ergebnis["aktiv"] == ["DIREKT"])

    # 10. Harte Grenzen fuer Kennungen und Umfang bleiben wirksam.
    try:
        ModulModul([
            mod("DOPPELT", [], "a", "Test", lambda d: 1),
            mod("DOPPELT", [], "b", "Test", lambda d: 2),
        ])
    except ValueError:
        doppelt_ok = True
    else:
        doppelt_ok = False
    check("Doppelte Modulkennung wird abgewiesen", doppelt_ok)

    try:
        ModulModul([
            mod(str(i), [], "ausgang_" + str(i), "Test", lambda d: 1)
            for i in range(21)
        ])
    except ValueError:
        grenze_ok = True
    else:
        grenze_ok = False
    check("Mehr als 20 Module werden begrenzt", grenze_ok)

    print("15/15 ModulModul-Gegenproben bestanden.")


if __name__ == "__main__":
    main()

# Zusatz: Der vollstaendige Verbundlauf liegt in werkstatt.py und wird separat in CI gestartet.
