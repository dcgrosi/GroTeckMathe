from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
from GroDenKiBeziehungsSuchkern import Suchkern
# Originale: GroNeunerachse.md, Schattenketten-Positionsformel.md, R-04.
leiter=[1,2]
for _ in range(1944): leiter.append(sum(leiter[-2:]))
for n in range(1,1945):
    rest=leiter[n]-1; teile=[]
    for a in reversed(leiter[:n]):
        if a<=rest: teile.append(a); rest-=a
    assert rest==0
    k=len(teile); b=teile[-1]
    assert 2*k-2+b==n
for potenz in range(2,7):
    m=3**potenz; L=8*3**(potenz-1); a,b=2,3
    ring=[]
    for n in range(1,L+1):
        ring.append((a,b)); a,b=b,(a+b)%m
    assert (a,b)==(2,3) and len(set(ring))==L
    assert [i+1 for i,(a,b) in enumerate(ring) if a==0]==[L//2-2,L-2]
    for i,(a,b) in enumerate(ring):
        assert ring[(i+L//2)%L]==((-a)%m,(-b)%m)
    # Positionen in einem endlichen Fenster von 1944: Schatten plus Umlauf.
    fasern={}
    for n in range(1944): fasern.setdefault(ring[n%L],[]).append(n)
    assert max(map(len,fasern.values()))==1944//L
    assert len({(ring[n%L],n//L) for n in range(1944)})==1944
    print('Ring',L,'minimale Zusatzwerte',1944//L)
with TemporaryDirectory() as d:
    kern=Suchkern(Path(d)/'netz.sqlite')
    kanten=[['GroNeunerachse','Ringposition','Schattenketten-Positionsformel'],['Schattenketten-Positionsformel','Rückweg','R-04']]
    for k in ('GroNeunerachse','Schattenketten-Positionsformel','R-04'): kern.punkt(k,k,k,'Eigene Ringmodelle','bestätigt')
    for i,(a,b,c) in enumerate(kanten): kern.beziehung(str(i),a,c,b,'Rückweg',b,'Eigene Ringmodelle','bestätigt')
    assert kern.weg('GroNeunerachse','R-04',fachlich=True,nur_bestaetigt=True)
    r=nutze(Path(d)/'blitz.jsonl','RING','RING','GroNeunerachse','R-04',kanten,[[b,'bestätigt','Endliches Ringfenster'] for b in kanten])['nachher']
    assert r['aufwand']==0
    kern.schliessen()
print('1944 Schattenpositionen; fünf Ringstufen; Blitz 0 offene Beziehungen im Modell')
