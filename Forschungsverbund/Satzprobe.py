"""Python 3, Standardbibliothek. Aus dem Ordner der Satzmatrix starten."""
from pathlib import Path
import csv
from itertools import product, permutations
from fractions import Fraction

def check(ok, label):
    if not ok:
        raise ValueError(label)

with Path(__file__).with_name("Satzmatrix.csv").open(encoding="utf-8") as f:
    rows=list(csv.DictReader(f,delimiter=";"))
module=["M01","M02","M03","M04","M05","M06","M-K01"]
check(len(rows)==398 and len({r["Quelle"] for r in rows})==398,"Zeilen")
for r in rows:
    check(r["Deklarationskopf"].startswith("theorem "+r["Satz"]+" "), r["Nr"])
    check(r["Quelle"].endswith("/"+r["Datei"]+"#L"+r["Zeile"]),r["Quelle"])
    check(all(r[k] in {"Modellvergleich","kein direkter Anschluss"} for k in module),r["Nr"])
counts=[sum(r[k]=="Modellvergleich" for r in rows) for k in module]
check(counts==[5,8,3,4,2,5,4],"Zuordnungen")
print(len(rows),"Zeilen,",len(rows)*len(module),"Statusfelder,",sum(counts),"Modellverweise")
print(len({r['Satz'] for r in rows}),"Kurznamen,",len({r['Deklarationskopf'] for r in rows}),"verschiedene Kopftexte")

# R-04 und U01. Alle Abbildungen von drei Punkten in drei Punkte.
X=range(3)
fragen=list(product((0,1),repeat=3))
alle=einzel=0
for t in product(X,repeat=3):
    rekonstruktion=any(all(r[t[x]]==x for x in X) for r in product(X,repeat=3))
    injektiv=len(set(t))==3
    antworten=[]
    for q in fragen:
        ueber_t=any(all(g[t[x]]==q[x] for x in X) for g in fragen)
        konstant=all(t[x]!=t[y] or q[x]==q[y] for x,y in product(X,repeat=2))
        check(ueber_t==konstant,"U01")
        antworten.append(ueber_t)
        einzel+=int(ueber_t)
    check(all(antworten)==injektiv==rekonstruktion,"R-04")
    alle+=int(all(antworten))
print("U01:",einzel,"von 216 Einzelkombinationen tragfähig. Alle Fragen:",alle,"von 27 Abbildungen.")

# Abstrakte Gegenproben, keine Tests der Millennium-Aussagen.
check(10-4==6 and 10-6==4 and all(11-x!=x for x in range(1,11)),"Spiegel")
check(1**2+1**2 != (1+1)**2,"Quadrat")
check((10-3)%2==1 and 3+7==10 and 7-3==4,"Existenz")
check([0,1,2][:2]==[0,1,3][:2] and [0,1,2]!=[0,1,3],"Stichprobe")
check(all(Fraction(1,n)>Fraction(1,n+1)>0 for n in range(1,1001)),"Lücke")
check(not any(all(p[j]//3==p[(j+1)%6]//3 for j in range(6))
              for p in permutations(range(6))),"Zyklen")
print("Gegenbeispiele im angegebenen Modell bestanden.")
