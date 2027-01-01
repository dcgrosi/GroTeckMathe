"""GT-DREI: lokale, synthetische Anschlussprobe. Keine dauerhafte Speicherung.
Benötigt das vorhandene modul_ubu_lernen.py aus GroTest/Module/Einzelmodule.
"""
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import modul_ubu_lernen as ubu
from werkstatt import Suchkern, Laola, Lernpuffer, ModulModul, mod, w
from GroDreiKette import kette, referenz


def probe():
    with TemporaryDirectory() as tmp:
        kern = Suchkern(Path(tmp)/"bezug.db")
        puffer = Lernpuffer(Path(tmp)/"lernen.db")
        welle = Laola({"PRUEFUNG": ["RUECKWEG"]})
        netz = w.Kern(10)
        lesungen = []
        def lesen(m, seite, paar):
            # Gleicher Zeichenkern mit festen Gewichten. Keine Wahrheitsentscheidung.
            zeichen = f"{m:03}{int(seite=='nach')}{paar[0]:03}{paar[1]:03}"
            probs, _ = netz.vorwaerts([int(c) for c in zeichen])
            assert all(math.isfinite(v) for row in probs for v in row)
            lesungen.append((m, seite, paar))
        def pruefen(d):
            falsch = (lambda m,q: (q+1)%3 if m == 81 else q) if d["defekt"] else None
            return kette(243,9,d["start"],d["zeit"],soll=d["vergleich"],
                         fehler=falsch,lesen=lesen)
        def vorschlag(d):
            status, weg = d["befund"]
            if status != "GEPRUEFT":
                return None
            satz = f"Lerne: Probe {d['zeit']} | ergibt | {weg[-1][2]}"
            return ubu.verarbeite(ubu.verstehe(satz))["luna_lernvorschlag"]
        plan = ModulModul([
            mod("DREI", ["start","zeit","vergleich","defekt"], "befund","Kette",pruefen),
            mod("UBU", ["befund","zeit"],"vorschlag","Lernvorschlag",vorschlag)])
        try:
            quelle = "GT-DREI synthetische Probe"
            kern.punkt("START","Modul 243","synthetisch",quelle,"bestätigt")
            bahn = {m:(2,3) for m in (243,81,27,9)}
            for t in range(25):
                if t in (0,24):
                    daten = dict(WURZEL="DENNIS",start=bahn[243],zeit=t,vergleich=bahn,defekt=False)
                    assert plan.ausfuehren(dict(daten,defekt=True),"vorschlag")["ergebnis"] is None
                    assert plan.ausfuehren(dict(daten,vergleich={}),"vorschlag")["ergebnis"] is None
                    r = plan.ausfuehren(daten,"vorschlag")["ergebnis"]
                    assert r["wert"] == str(bahn[9])
                    text = " ".join((r["von"],r["wort"],r["wert"]))
                    zid = f"ZIEL-{t}"
                    assert not puffer.anbieten(zid,text,quelle,synthetisch=True)
                    assert puffer.anbieten(zid,text,quelle,ja=True,synthetisch=True)
                    assert not puffer.anbieten(zid,text,quelle,ja=True,synthetisch=True)
                    kern.punkt(zid,r["wert"],text,quelle,"bestätigt")
                    kern.beziehung("WEG-"+zid,"START",zid,"ergibt","START",text,quelle,"bestätigt")
                    assert kern.weg(zid,"START",fachlich=True,nur_bestaetigt=True)==[zid,"WEG-"+zid,"START"]
                    assert welle.melden(zid,"PRUEFUNG",text,quelle,"START")
                    assert not welle.melden(zid,"PRUEFUNG",text,quelle,"START")
                bahn = {m:referenz(p,m) for m,p in bahn.items()}
            assert len(lesungen)==20 and puffer.text().count("Probe")==2
            print("PASS",len(lesungen),"Lesepunkte",puffer.text())
        finally:
            kern.schliessen()
            puffer.schliessen()


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ohne -O starten")
    probe()
