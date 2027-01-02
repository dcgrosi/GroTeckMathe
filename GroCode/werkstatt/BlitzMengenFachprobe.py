from math import gcd,prod
from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
def primmenge(n):
    menge=set(); p=2
    while p*p<=n:
        while n%p==0: menge.add(p); n//=p
        p+=1
    if n>1: menge.add(n)
    return menge
mengen=[{i for i in range(6) if maske>>i&1} for maske in range(64)]
for a in mengen:
    for b in mengen:
        assert len(a|b)==len(a)+len(b)-len(a&b)
        assert len(a)+len(b)-len(a|b)==len(a&b)
anzahl=0
for a in range(1,101):
    for b in range(1,101):
        if gcd(a,b)!=1: continue
        c=a+b; A,B,C=map(primmenge,(a,b,c))
        assert not (A&B or B&C or A&C)
        assert prod(A|B|C)==prod(A)*prod(B)*prod(C)
        assert len(A|B|C)==len(A)+len(B)+len(C)
        anzahl+=1
# Gleiche Primmenge, unterschiedliche Exponenten: kein eindeutiger Rückweg.
assert primmenge(2)==primmenge(8) and 2!=8
with TemporaryDirectory() as d:
    kanten=[['R-01','Schnittkorrektur','U02'],['U02','DisjunktePrimfaktoren','R-07'],['R-07','GlobaleSchranke','ABC']]
    r=nutze(Path(d)/'blitz.jsonl','MENGE','MENGE','R-01','ABC',kanten,[[b,'bestätigt','Endliches Modell'] for b in kanten[:-1]])['nachher']
    assert r['aufwand']==1
print('4096 Mengenpaare;',anzahl,'teilerfremde Zahlenpaare; ABC-Schranke offen')
