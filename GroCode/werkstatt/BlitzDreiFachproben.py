from math import sin, pi
from itertools import product
for mask in range(512):
    a = [i for i in range(1,10) if mask & (1 << (i-1))]
    k = lambda i: (i-5)**2
    best = [i for i in a if all(k(i)<=k(j) for j in a)]
    assert best == ([] if not a else [i for i in a if k(i)==min(map(k,a))])
print("M01",512)
count=0
for m,n in product(range(13),repeat=2):
    for k in range(m+n+2):
        pairs={(i,j) for i in range(m+1) for j in range(n+1) if i+j==k}
        assert pairs=={(i,k-i) for i in range(max(0,k-n),min(m,k)+1)}
        assert {(m-i,n-j) for i,j in pairs}=={(i,j) for i in range(m+1) for j in range(n+1) if i+j==m+n-k}
        count+=1
print("M04",count)
for n in range(3,10001):
    gap=4*sin(pi/n)**2
    assert 16 <= n*n*gap <= 4*pi*pi
print("M06",9998)

from tempfile import TemporaryDirectory
from pathlib import Path
from blitz import nutze
from GroDenKiBeziehungsSuchkern import Suchkern
with TemporaryDirectory() as d:
    kern=Suchkern(Path(d)/'netz.sqlite')
    for id,modell,ziel in [('M01','Auswahl','Laufzeitschranke'),('M04','Indexzerlegung','AlgebraischeDarstellung'),('M06','Ringabstand','Kontinuumsabstand')]:
        for k in (id,modell,ziel): kern.punkt(k,k,k,'GT-MILL-DREI-3012','bestätigt')
        kanten=[[id,'Modell',modell],[modell,'Übertragung',ziel],[id,'Direktnachweis',ziel]]
        for i,(a,b,c) in enumerate(kanten): kern.beziehung(id+str(i),a,c,b,'Rückweg',b,'GT-MILL-DREI-3012','bestätigt' if i==0 else 'offen')
        assert not kern.weg(id,ziel,fachlich=True,nur_bestaetigt=True)
        ergebnis=nutze(Path(d)/'blitz.jsonl',id,id,id,ziel,kanten,[[kanten[0],'bestätigt','GT-MILL-DREI-3012 Modell']])['nachher']
        assert ergebnis['aufwand']==1 and len(ergebnis['kleinste'])==2
        print(id,'zwei offene minimale Wege')
    kern.schliessen()
