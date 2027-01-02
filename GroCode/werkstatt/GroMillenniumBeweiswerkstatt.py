"""Original-ModulModul benutzen; keine Beweisfreigabe durch FUND."""
from werkstatt import mod, ModulModul
from fractions import Fraction as Bruch

def gegenprobe(d):
    # nu=C=1, L=1/16, A=4; t=1-s², 0<s<=1.
    for n in range(1,1001):
        s=Bruch(1,n)
        Y=4/s
        E=16+16*s
        Z=Y**3/16
        Ystrich=2/s**3
        S=(Ystrich+2*Z)/2
        assert Z>=Y**2/E and Z>=Y
        assert S**4<=Y**3*Z**3
    return {"proben":1000,"allgemein":"Y=4/s, E=16+16s, Z=4/s³, S=5/s³; S^4=625/s^12 <=4096/s^12","grenze":"Skalare Bedingungen reichen nicht"}

def werkstatt():
    return ModulModul([
        mod("GEGENPROBE",["ENERGIE","WIRBELABSCHAETZUNG"],"GEGENMODELL","Exakte rationale Gegenprobe",gegenprobe),
        mod("BEFUND",["GEGENMODELL"],"PRUEFBEFUND","Grenze ausgeben",lambda d:d["GEGENMODELL"]),
        mod("SCHLUSS",["RAEUMLICHER_BEWEIS","PRUEFBEFUND"],"REGULARITAET","Nur mit fehlendem Originalbeweis",lambda d: (_ for _ in ()).throw(NotImplementedError("Fachliche Abnahme erforderlich")),False)
    ])
if __name__=="__main__":
    daten={"WURZEL":"DENNIS","ENERGIE":True,"WIRBELABSCHAETZUNG":True}
    w=werkstatt()
    print(w.ausfuehren(daten,"PRUEFBEFUND"))
    print(w.ausfuehren(daten,"REGULARITAET"))
