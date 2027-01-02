from pathlib import Path
import csv, runpy, tempfile, shutil, json
ort=Path(__file__).resolve().parent
wurzel=ort.parents[1]
with (wurzel/"Forschungsverbund/Aufgaben.csv").open(encoding="utf-8-sig") as f:
    karten=list(csv.DictReader(f,delimiter=";"))
bericht=[]
for k in karten:
    with tempfile.TemporaryDirectory() as tmp:
        basis=Path(tmp)
        shutil.copyfile(ort/"Luna-1.29-TEST.py",basis/"Luna.py")
        luna=runpy.run_path(str(basis/"Luna.py"))
        s=luna["Speicher"](str(basis/"probe.db"))
        t=luna["Tuer"](s)
        pfad=k["Quelle"].split("/blob/",1)[1].split("/",1)[1].split("#")[0]
        text=(wurzel/pfad).read_text(encoding="utf8")
        datei=Path(t._texte_ordner())/"Originalprobe.txt"
        datei.write_text(text,encoding="utf8")
        vorher=s.zaehle()
        antwort=t.eingabe_text("lerne aus Originalprobe")
        lernen=t._lern_laden()
        nachher=s.zaehle()
        assert vorher==nachher
        befund=dict(kennung=k["ID"],quelle=k["Quelle"],antwort=antwort,pruefliste=lernen["pruef"],erklaerliste=lernen["erklaer"],speicher_unveraendert=True)
        bericht.append(befund)
        print(k["ID"],len(lernen["pruef"]),len(lernen["erklaer"]),antwort[:250])
        s.schliessen()
assert len(bericht)==27
(ort/"LunaOriginaltextbefunde.json").write_text(json.dumps(bericht,ensure_ascii=False,indent=2),encoding="utf8")
print("27 Originaltexte durch Lunas eigenen Lernweg")
