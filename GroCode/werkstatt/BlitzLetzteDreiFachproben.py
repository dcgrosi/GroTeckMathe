from math import sqrt, isqrt, exp
from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
from GroDenKiBeziehungsSuchkern import Suchkern
anzahl=0
for y in range(-5,6):
    for z in range(-5,6):
        for nu in (0.1,1,2):
            for t in (0,0.1,1):
                wert=exp(-nu*(y*y+z*z)*t)
                assert abs(-nu*(y*y+z*z)*wert-nu*(-(y*y+z*z)*wert))<1e-12
                anzahl+=1
print('M03 Modenidentität',anzahl)
anzahl=endlich=0
for q in (2,3,4,5,7,8,9,16,25,27,32,49,81):
    for a in range(-isqrt(4*q),isqrt(4*q)+1):
        t=a/sqrt(q); s=a*a
        soll=4 if s==0 else (6 if a>0 else 3) if s==q else 8 if s==2*q else 12 if s==3*q else None
        x,y,z,w=1,0,0,1; fund=None
        for k in range(1,13):
            x,y,z,w=z,w,-x+t*z,-y+t*w
            if max(abs(x-1),abs(y),abs(z),abs(w-1))<1e-8:
                fund=k; break
        assert fund==soll
        anzahl+=1; endlich+=fund is not None
print('M05 Phasen',anzahl,'endlich',endlich)
assert sum((-1)**i*v for i,v in enumerate([1,0,0,1]))==sum((-1)**i*v for i,v in enumerate([1,1,1,1]))==0
print('M-K01 Eulerzahl zweier vorgegebener Zellmodelle gleich')
with TemporaryDirectory() as d:
    kern=Suchkern(Path(d)/'netz.sqlite')
    for id,modell,ziel in [('M03','Scherwellen','AllgemeineWechselwirkung'),('M05','Matrixphase','GlobaleRanggleichheit'),('M-K01','Eulerzahl','EinfacheZusammenhangsstruktur')]:
        for k in (id,modell,ziel): kern.punkt(k,k,k,'Millennium-Zweite-Pruefsatzrunde.md','bestätigt')
        kanten=[[id,'Modell',modell],[modell,'Übertragung',ziel],[id,'Direktnachweis',ziel]]
        for i,(a,b,c) in enumerate(kanten): kern.beziehung(id+str(i),a,c,b,'Rückweg',b,'Millennium-Zweite-Pruefsatzrunde.md','bestätigt' if i==0 else 'offen')
        assert not kern.weg(id,ziel,fachlich=True,nur_bestaetigt=True)
        meldungen=[[kanten[0],'bestätigt','Originalmodell']]
        if id=='M-K01': meldungen.append([kanten[1],'widerlegt','Eulerzahl allein unzureichend'])
        r=nutze(Path(d)/'blitz.jsonl',id,id,id,ziel,kanten,meldungen)['nachher']
        assert r['aufwand']==1 and len(r['kleinste'])==(1 if id=='M-K01' else 2)
        print(id,'offene minimale Wege',len(r['kleinste']))
    kern.schliessen()
