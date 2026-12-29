"""Lokale Gegenproben mit Python 3. Keine externen Zugriffe."""
import csv
from itertools import permutations, product
from pathlib import Path
from fractions import Fraction

def pruefe(bedingung, hinweis):
    if not bedingung:
        raise ValueError(hinweis)

def auswahl(kandidaten):
    # (Name, Aufwand, fünf explizite Prüfwerte)
    erlaubt = [(name, k) for name, k, f in kandidaten
               if len(f) == 5 and all(b is True for b in f)]
    if not erlaubt:
        return []
    minimum = min(k for name, k in erlaubt)
    return [name for name, k in erlaubt if k == minimum]

ja = (True,) * 5
for f in product((False, True), repeat=5):
    pruefe(auswahl([("A", 1, f)]) == (["A"] if f == ja else []), f)
pruefe(auswahl([("zu kurz", 1, ja[:4]+(False,)), ("B", 3, ja), ("C", 3, ja)]) == ["B","C"], "Gleichstand")
pruefe(auswahl([]) == [] and auswahl([("A",1,(1,)*5)]) == [], "Leere oder falscher Typ")
print("Filter 32/32, Gleichstand, Lücke und Typgrenze bestanden")

# U01. Alle binären Darstellungen und Fragen auf vier Objekten.
beleg = 0
for h,q in product(list(product(range(2),repeat=4)),repeat=2):
    gleich = all(h[i] != h[j] or q[i] == q[j] for i,j in product(range(4),repeat=2))
    faktorisierbar = any(tuple(g[x] for x in h) == q for g in product(range(2),repeat=2))
    pruefe(gleich == faktorisierbar, (h,q))
    beleg += gleich
print("U01: 256 Vergleiche, davon hinreichend",beleg)
T = dict(zip(range(2,10), [8,9,7,2,3,4,5,6]))
def umkehr(w,x):
    y=x
    for b in w:
        y = T[y] if b=="T" else 11-y
    return T[y]==x
gut = ["".join(w) for n in range(4) for w in product("ST",repeat=n)
       if all(umkehr(w,x) for x in T)]
pruefe(gut==["STS"],gut)
print("R-05: alle 15 Wörter bis Länge 3 geprüft, nur STS")
def kante(i,j):
    return i!=j and i//3==j//3
pruefe(not any(all(kante(p[i],p[(i+1)%6]) for i in range(6))
              for p in permutations(range(6))),"U04")
print("U04: keine der 720 Zuordnungen erhält alle Ringkanten")
for n in range(8736):
    q,r=divmod(n,24)
    pruefe(24*q+r==n and 0<=r<24,"Position")
pruefe(2%24==26%24 and 2!=26,"Verlust")
print("U03: 8736 Rückwege mit Umlauf, Kollision ohne Umlauf")
X={Fraction(1,4),Fraction(3,4)}
pruefe({1-x for x in X}==X and all(1-x!=x for x in X),"M02")
pruefe(all(Fraction(1,n)>0 and Fraction(1,n+1)<Fraction(1,n) for n in range(1,1001)),"M06")
print("M02 und M06: Gegenproben zu Schlussregeln bestanden")
N=1_000_000
p=bytearray([1])*N
p[0:2]=bytes(2)
for k in range(2,1001):
    if p[k]:
        p[k*k::k]=bytes(len(p[k*k::k]))
zw=[k for k in range(2,N-2) if p[k] and p[k+2]]
pruefe(len(zw)==8169 and [k for k in zw if (k+1)%6]==[3],"Zwillinge")
print("8168 von 8169 Mitten durch 6 teilbar")
basis=Path(__file__).parent
with (basis/"Fachfragen.csv").open(encoding="utf-8") as datei:
    zeilen=list(csv.DictReader(datei,delimiter=";"))
with (basis/"Fachpaare.csv").open(encoding="utf-8") as datei:
    original=list(csv.DictReader(datei,delimiter=";"))
pruefe(len(original)==len(zeilen) and all(
    (a["Zeile"],a["Fach_A"],a["Fach_B"],a["Suchfrage"]) ==
    (b["Originalzeile"],b["Fach_A"],b["Fach_B"],b["Originalfrage"])
    for a,b in zip(original,zeilen)), "Originalvergleich")
paare={frozenset((r["Fach_A"],r["Fach_B"])) for r in zeilen}
pruefe(len(paare)==len(zeilen)==351 and len(set.union(set(),*paare))==27 and all(len(x)==2 for x in paare),"Paare")
pruefe(all(r["RUECKWEG"]=="Fachpaare.csv#L"+str(i) and int(r["Originalzeile"])==i for i,r in enumerate(zeilen,2)),"Rückweg")
pruefe(sum(r["ERGEBNIS"]=="Offene Querfrage" for r in zeilen)==31,"Querfragen")
print("351 Paare, 27 Fachnamen, 31 markierte Querfragen")
