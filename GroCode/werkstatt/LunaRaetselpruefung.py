from pathlib import Path
import runpy, csv, tempfile
wurzel = Path(__file__).resolve().parents[2]
luna = runpy.run_path(str(Path(__file__).with_name("Luna-1.29-TEST.py")))
with (wurzel / "Forschungsverbund/Aufgaben.csv").open(encoding="utf-8-sig") as datei:
    karten = list(csv.DictReader(datei, delimiter=";"))
assert len(karten) == 27
for karte in karten:
    with tempfile.TemporaryDirectory() as ordner:
        speicher = luna["Speicher"](str(Path(ordner)/"probe.db"))
        try:
            tuer = luna["Tuer"](speicher)
            vorher = speicher.zaehle()
            antwort = tuer.eingabe_text(karte["Frage"])
            nachher = speicher.zaehle()
            print(karte["ID"], karte["Frage"], repr(antwort), "offen:", tuer.offen(), "Speicher:", vorher, nachher)
        finally:
            speicher.schliessen()
print("27 Originalfragen durch Lunas Tuer; keine automatische Freigabe, keine Loesungsbehauptung")
