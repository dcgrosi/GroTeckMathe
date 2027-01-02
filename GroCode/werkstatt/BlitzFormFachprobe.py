from math import lcm
from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
# p²=p+1, exakte Koeffizienten (u,v) für u+vp.
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def R(v): return (v[1],add(mul((0,1),v[1]),neg(v[0])))
def Q(v): return add(add(mul(v[0],v[0]),mul(v[1],v[1])),neg(mul((0,1),mul(*v))))
for a in range(-10,11):
    for b in range(-10,11):
        v=((a,0),(b,0)); w=v
        for n in range(1,11):
            w=R(w); assert Q(w)==Q(v)
            if n==5: assert w==tuple(map(neg,v))
        assert w==v
# Synchrones Produktmodell, nicht räumliche Geometrie.
L=lcm(5,48)
assert L==240
bahn=[(n%5,n%48) for n in range(L)]
assert len(set(bahn))==L
assert all(bahn[(n+1)%L]==((a+1)%5,(b+1)%48) for n,(a,b) in enumerate(bahn))
assert all((n%5,(n+24)%48)!=bahn[n] for n in range(L))
with TemporaryDirectory() as d:
    kanten=[['R-02','Algebra','Fünferphase'],['R-06','Modell','48erPhase'],['Fünferphase','Synchronprodukt','U04'],['48erPhase','Synchronprodukt','U04'],['U04','Raumübertragung','RäumlicheSchließung']]
    r=nutze(Path(d)/'blitz.jsonl','FORM','FORM','R-02','RäumlicheSchließung',kanten,[[b,'bestätigt','Definiertes Phasenmodell'] for b in kanten[:-1]])['nachher']
    assert r['aufwand']==1
print('441 exakte Algebrafälle; 240 Produktphasen; räumliche Schließung offen')
