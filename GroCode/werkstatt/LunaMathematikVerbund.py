from pathlib import Path
import csv, runpy, tempfile
from werkstatt import ModulModul, mod, Laola
ort=Path(__file__).resolve().parent
wurzel=ort.parents[1]
luna=runpy.run_path(str(ort/"Luna-1.29-TEST.py"))
with (wurzel/"Forschungsverbund/Aufgaben.csv").open(encoding="utf-8-sig") as f:
    karten=list(csv.DictReader(f,delimiter=";"))
with (wurzel/"Forschungsverbund/Fachmodule.csv").open(encoding="utf-8-sig") as f:
    fach={x["ID"]:x for x in csv.DictReader(f,delimiter=";")}
def original(d):
    k=d["karte"]
    pfad=k["Quelle"].split("/blob/",1)[1].split("/",1)[1].split("#")[0]
    datei=wurzel/pfad
    return {"quelle":k["Quelle"],"text":datei.read_text(encoding="utf8"),"grenze":k["Grenze"]}
def zuordnung(d):
    return [fach[x] for x in d["karte"]["Fachmodule"].split()]
def ausgabe(d):
    return {"original":d["original"],"fach":d["fach"]}
verbund=ModulModul([mod("ORIGINAL",["karte"],"original","Original lesen",original),mod("FACH",["karte"],"fach","Fachregister",zuordnung),mod("AUSGABE",["original","fach"],"antwort","Quellen zusammenführen",ausgabe)])
with tempfile.TemporaryDirectory() as tmp:
    s=luna["Speicher"](str(Path(tmp)/"probe.db"))
    v=luna["Modulverwaltung"](str(ort/"luna_module"))
    e=v.finde("modul_ubu_lernen")
    assert v.einschalten(e,e["sha256"])
    t=luna["Tuer"](s,module=v)
    for k in karten:
        r=verbund.ausfuehren({"WURZEL":"DENNIS","karte":k},"antwort")
        assert r["status"]=="FUND"
        a=r["ergebnis"]
        la=Laola({"ORIGINAL":["LUNA"]})
        meld=la.melden(k["ID"],"ORIGINAL","FUND",a["original"]["quelle"],k["ID"])
        assert meld[0]["station"]=="LUNA"
        print(k["ID"],r["aktiv"],len(a["original"]["text"]),a["original"]["grenze"])
        print(t.eingabe_text("Lerne: "+k["ID"]+" | Quelle | "+a["original"]["quelle"]))
        if t.offen(): print(t.eingabe_text("nein"))
        t=luna["Tuer"](s,module=v)
    s.schliessen()
print("27 Originalquellen mit ModulModul und Laola an Luna angeboten")
