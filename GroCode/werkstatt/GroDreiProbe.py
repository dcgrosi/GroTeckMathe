"""Isolated test of GroDrei with the original workshop and relationship graph."""
from pathlib import Path
from tempfile import TemporaryDirectory
from GroDrei import senden, empfangen, werkstatt_modul
from werkstatt import ModulModul, Suchkern, mod


def schritt(p, m):
    x, y = p[1], sum(p) % m
    if x % 3 == 2 and (2*y-3*x) % m == 0:
        return 4*x % m, 4*y % m
    return x, y


def umlauf(m):
    oben = unten = (2, 3)
    for t in range(8*m*m):
        assert empfangen(**senden(m, oben, t)) == unten, (m, t)
        oben = schritt(oben, 3*m)
        unten = schritt(unten, m)
    assert oben == unten == (2,3)
    return 8*m*m


def probe():
    with TemporaryDirectory() as d:
        kern = Suchkern(Path(d)/"probe.db")
        try:
            def ablegen(daten):
                phase = daten["phase"]
                wert = daten["unteres_paar"]
                ziel = f"ZIEL-{phase}"
                quelle = "GT-BOX-DREI: synthetische Probe 27 auf 9"
                kern.punkt(ziel, str(wert), "Zielpaar", quelle, "bestätigt")
                kern.beziehung(f"WEG-{phase}", "PAAR", ziel, f"Phase {phase}",
                               "PAAR", "Korrektur", quelle, "bestätigt")
                return wert
            kern.punkt("PAAR", "(2,3)", "Reduziertes Paar", "GT-BOX-DREI", "bestätigt")
            kette = ModulModul([werkstatt_modul(), mod("ZETTEL", ["phase","unteres_paar"],
                                                     "belegt","Testkarte anlegen",ablegen)])
            basis = dict(WURZEL="DENNIS",m=9,paar=(2,3))
            assert kette.ausfuehren(basis,"belegt")["status"] == "LUECKE"
            for q, soll in enumerate(((2,3),(8,3),(5,3))):
                r = kette.ausfuehren(dict(basis,phase=q),"belegt")
                assert r["ergebnis"] == soll and r["aktiv"] == ["GT-BOX-DREI","ZETTEL"]
                ziel = f"ZIEL-{q}"
                weg = kern.weg("PAAR", ziel, fachlich=True, nur_bestaetigt=True)
                assert weg == ["PAAR",f"WEG-{q}",ziel], weg
                assert kern.weg(ziel,"PAAR",fachlich=True,nur_bestaetigt=True) == weg[::-1]
                print(weg, soll)
            assert kern.pruefe() in ([], True, None), kern.pruefe()
        finally:
            kern.schliessen()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ohne -O starten")
    for args in [(9,(2,3),3),(9,(0,3),0),(12,(2,3),0),(9,(2,3),True),(9,(-1,3),1)]:
        try:
            empfangen(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    probe()
    print("PASS",sum(umlauf(m) for m in (9,27,81,243)))
