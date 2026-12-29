"""Endliche Tests für U01 und R-04. Python 3, nur Standardbibliothek."""
from collections import Counter
from itertools import product
from pathlib import Path
import csv, sys

def fordere(b, text):
    if not b:
        raise ValueError(text)

def pruefe(originale, schritte, frage):
    """Endliche, nichtleere Eingabeliste. Reine Funktionen, ganzzahlige Zustände.
    Der vollständige Zustand muss alle später lesbaren Hilfsdaten enthalten.
    Rückgabe: (erste Verluststufe ab 1, Zeugenpaar) oder (0, None).
    """
    xs = tuple(originale)
    fordere(len(xs)>0, "Keine Testdaten")
    werte = xs
    soll = tuple(frage(x) for x in xs)
    for i, f in enumerate(schritte, 1):
        werte = tuple(f(y) for y in werte)
        gesehen = {}
        for j,y in enumerate(werte):
            fordere(type(y) is int, "Erwartet ganzzahlige Testzustände")
            k = gesehen.setdefault(y,j)
            if type(soll[k]) is not type(soll[j]) or soll[k]!=soll[j]:
                return i,(xs[k],xs[j])
    return 0,None

def test():
    xs=range(3)
    tab=list(product(xs,repeat=3))
    fragen=list(product((False,True),repeat=3))
    # Unabhängige Kontrolle durch Aufzählung aller Antwortfunktionen g.
    gut={(t,q):any(tuple(g[y] for y in t)==q for g in fragen)
         for t in tab for q in fragen}
    bericht=Counter()
    for a,b,c in product(tab,repeat=3):
        ab=tuple(b[y] for y in a)
        abc=tuple(c[y] for y in ab)
        for q in fragen:
            verlust,paar=pruefe(xs,(a.__getitem__,b.__getitem__,c.__getitem__),q.__getitem__)
            status=[gut[t,q] for t in (a,ab,abc)]
            fordere(status==sorted(status,reverse=True),"Wiedergewinn ohne Zusatzdaten")
            fordere(verlust==(0 if all(status) else status.index(False)+1),"Falsche Stufe")
            if paar:
                x,y=paar
                fordere(abc[x]==abc[y] and q[x]!=q[y],"Ungültiges Zeugenpaar")
            bericht[verlust]+=1
    fordere(sum(bericht.values())==27**3*8,"Bestand")
    print("Drei Module, drei Eingaben, acht Fragen:",sum(bericht.values()))
    print("Erhalten",bericht[0],"| erster Verlust bei 1, 2, 3:",*[bericht[i] for i in (1,2,3)])
    schritte=[lambda x:x%24,lambda r:r%2]
    for name,q,stufe in [("Original",lambda x:x,1),("Platz",lambda x:x%24,2),
                         ("Parität",lambda x:x%2,0)]:
        ergebnis=pruefe([2,4,26],schritte,q)
        fordere(ergebnis[0]==stufe,name)
        print(name,ergebnis)
    fordere(pruefe(xs,[],int)==(0,None),"Leere Kette")
    # Stufe 2 ist auf dem gesamten Alphabet nicht injektiv, auf {0,1} aber schon.
    fordere(pruefe([0,1],[lambda x:x,lambda x:x%2],int)==(0,None),"Erreichbarkeit")
    fordere(pruefe(xs,[lambda x:x]*10000,int)==(0,None),"Lange Kette")
    # Hausservice: Bit 0 Zugang, Bit 1 Auftrag freigegeben.
    machbar=lambda x:int(x==3)
    fordere(pruefe(range(4),[machbar],machbar)==(0,None),"Entscheidung")
    fordere(pruefe(range(4),[machbar],lambda x:x%2)==(1,(0,1)),"Zugangsgrund")
    # Reicht ein Seitenkanal? Zustand 2*Freigabeentscheidung + Zugangsbit.
    erweitert=lambda x:2*machbar(x)+x%2
    fordere(pruefe(range(4),[erweitert,lambda y:y%2],lambda x:x%2)==(0,None),"Zusatzbit")
    fordere(pruefe(range(4),[erweitert,lambda y:y//2],machbar)==(0,None),"Entscheidungsbit")
    fordere(pruefe(range(4),[erweitert],int)==(1,(0,2)),"Kein vollständiger Rückweg")
    print("Beide Einzelfragen mit Zusatzbit erhalten, Original 0 und 2 bleiben ununterscheidbar")
    print("Identität, erreichbare Zustände, 10000 Schritte und Hausservice bestanden")

def register():
    with Path(__file__).with_name("Fachmodule.csv").open(encoding="utf-8") as f:
        module={r["ID"]:r for r in csv.DictReader(f,delimiter=";")}
    with Path(__file__).with_name("Aufgaben.csv").open(encoding="utf-8") as f:
        ziele=list(csv.DictReader(f,delimiter=";"))
    fordere(set(module)=={f"F{i:02}" for i in range(1,35)},"Fächer")
    fordere(len(ziele)==len({r["ID"] for r in ziele})==27,"Aufgaben")
    ids={k for r in ziele for k in r["Fachmodule"].split()}
    fordere(ids==set(module),"Fachzuordnung")
    print("34 Fachmodule, 27 Aufgabenkarten, alle Verweise intern auflösbar")
    for arg in sys.argv[1:]:
        treffer=[r for r in ziele if r["ID"]==arg or arg in r["Fachmodule"].split()]
        fordere(treffer,"Unbekannte Kennung "+arg)
        for r in treffer:
            print(r["ID"],r["Frage"],r["Quelle"],sep=" — ")
            for k in r["Fachmodule"].split():
                m=module[k]
                print(k,m["Fach"],m["Stand"],m["Prueffrage"],sep=" | ")
            print("Grenze:",r["Grenze"])

if __name__=="__main__":
    register()
    if not sys.argv[1:]:
        test()
