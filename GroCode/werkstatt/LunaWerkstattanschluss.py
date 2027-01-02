from pathlib import Path
import runpy, csv, tempfile
from blitz import nutze
ort = Path(__file__).resolve().parent
wurzel = ort.parents[1]
luna = runpy.run_path(str(ort / "Luna-1.29-TEST.py"))
def tabelle(name):
    with (wurzel / "Forschungsverbund" / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter=";"))
karten = tabelle("Aufgaben.csv")
faecher = {f["ID"]: f for f in tabelle("Fachmodule.csv")}
assert len(karten)==27 and len(faecher)==34
verwaltung = luna["Modulverwaltung"](str(ort / "luna_module"))
eintrag = verwaltung.finde("modul_ubu_lernen")
assert eintrag and verwaltung.einschalten(eintrag, eintrag["sha256"])
with tempfile.TemporaryDirectory() as ordner:
    for karte in karten:
        kennung = karte["ID"]
        speicher = luna["Speicher"](str(Path(ordner)/(kennung+".db")))
        try:
            tuer = luna["Tuer"](speicher, module=verwaltung)
            kanten = []
            meldungen = []
            for fach in karte["Fachmodule"].split():
                f = faecher[fach]
                bezug = [kennung,"Fachmodul",fach]
                kanten.append(bezug)
                meldungen.append([bezug,"bestätigt",karte["Quelle"]])
                kanten.append([fach,"fachlicher Nachweis",kennung+":Antwort"])
                satz = "Lerne: "+kennung+" | Fachmodul | "+fach
                eingang = eintrag["code"].verstehe(satz)
                assert eintrag["code"].verarbeite(eingang)["luna_lernvorschlag"]["wert"]==fach
                print(kennung, fach, repr(tuer.eingabe_text(satz)))
                if tuer.offen():
                    print("Freigabe nicht erteilt",repr(tuer.eingabe_text("nein")))
                tuer = luna["Tuer"](speicher, module=verwaltung)
            ergebnis = nutze(Path(ordner)/"blitz.jsonl",kennung,kennung,kennung,kennung+":Antwort",kanten,meldungen)["nachher"]
            assert ergebnis["aufwand"]==1
            print(kennung,"Fachwege",len(ergebnis["kleinste"]),"offener Nachweis",ergebnis["aufwand"])
        finally:
            speicher.schliessen()
print("27 Rätselkarten; 34 Fachmodule im Register; UBU und Blitz angeschlossen")
