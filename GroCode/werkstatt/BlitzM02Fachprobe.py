from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
from GroDenKiBeziehungsSuchkern import Suchkern
with TemporaryDirectory() as d:
    kern=Suchkern(Path(d)/'netz.sqlite')
    for k in ('M02','SPIEGEL','MITTE','NULLSTELLEN'):
        kern.punkt(k,k,k,'GroMillM02Auswahl.lean','bestätigt')
    kanten=[['M02','Modell','SPIEGEL'],['SPIEGEL','Auswahl','MITTE'],['MITTE','Übertragung','NULLSTELLEN'],['M02','Vollständigkeit','NULLSTELLEN']]
    for i,(a,b,c) in enumerate(kanten):
        kern.beziehung('B'+str(i),a,c,b,'Rückweg',b,'GroMillM02Auswahl.lean','bestätigt' if i<2 else 'offen')
    assert kern.weg('M02','MITTE',fachlich=True,nur_bestaetigt=True)
    assert not kern.weg('M02','NULLSTELLEN',fachlich=True,nur_bestaetigt=True)
    journal=Path(d)/'blitz.jsonl'
    meldungen=[[b,'bestätigt','GroMillM02Auswahl.lean: endliches Modell'] for b in kanten[:2]]
    r=nutze(journal,'M02-1','M02','M02','NULLSTELLEN',kanten,meldungen)['nachher']
    assert r['aufwand']==1 and len(r['kleinste'])==2
    for maske in range(512):
        z=[n for n in range(1,10) if maske & (1<<(n-1))]
        k=lambda n:(2*n-10)**2
        minimum=[n for n in z if all(k(n)<=k(m) for m in z)]
        assert (not z) or (all(k(n)==0 for n in z)==(not any(k(n)>0 for n in z)))
        assert minimum==([] if not z else [n for n in z if k(n)==min(map(k,z))])
    print('M02: 512 Auswahlmengen; zwei minimale offene Wege; kein bestätigter Weg zu tatsächlichen Nullstellen')
    kern.schliessen()
