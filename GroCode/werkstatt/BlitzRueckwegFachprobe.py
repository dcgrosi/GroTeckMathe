from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
from GroDenKiBeziehungsSuchkern import Suchkern
# U01: gleiche Darstellung muss gleiche Antwort liefern.
# U03: gemeinsamer Rest modulo 234 eindeutig.
# GroNeunRaetsel: Original GT-NEUN-CRT-0101.
for r in range(26):
    for t in range(9):
        x=r+26*((r-t)%9)
        assert 0<=x<234 and x%26==r and x%9==t
        assert sum(n%26==r and n%9==t for n in range(234))==1
zul=[]
for m in range(1,19):
    antwort={}
    reicht=True
    for n in range(234):
        schluessel=(n%26,n%m)
        if schluessel in antwort and antwort[schluessel]!=n%9: reicht=False
        antwort[schluessel]=n%9
    if reicht: zul.append(m)
assert zul==[9,11,15,17,18]
from math import lcm
for m in range(1,19):
    periode=lcm(26,m)
    assert (m in zul)==(periode>=234 or periode%9==0)
    assert (periode%9==0)==(m%9==0)
    if m%9: assert periode%26==0 and periode%m==0 and periode%9!=0
print('Endliche Kandidaten',zul,'unbeschränkt',[m for m in range(1,19) if m%9==0])
assert min(zul)==9
with TemporaryDirectory() as d:
    kern=Suchkern(Path(d)/'netz.sqlite')
    for k in ('U01','U03','GroNeunRaetsel','Zusatzrest9'):
        kern.punkt(k,k,k,'GT-NEUN-CRT-0101','bestätigt')
    kanten=[['GroNeunRaetsel','Hinreichend','U01'],['U01','Rückweg','U03'],['U03','MinimalerZusatz','Zusatzrest9']]
    for i,(a,b,c) in enumerate(kanten):
        kern.beziehung(str(i),a,c,b,'Rückweg',b,'GT-NEUN-CRT-0101','bestätigt')
    assert kern.weg('GroNeunRaetsel','Zusatzrest9',fachlich=True,nur_bestaetigt=True)
    r=nutze(Path(d)/'blitz.jsonl','NEUN','NEUN','GroNeunRaetsel','Zusatzrest9',kanten,[[b,'bestätigt','234 Restpaare und 18 Zusatzrestkandidaten'] for b in kanten])['nachher']
    assert r['aufwand']==0
    kern.schliessen()
print('U01/U03/GroNeunRaetsel: 234 Restpaare, 18 Zusatzrestkandidaten, Minimum 9, Blitz 0 offene Beziehungen')
