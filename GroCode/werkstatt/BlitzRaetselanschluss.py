# Originalquelle: dcgrosi/GroTest/Module/Einzelmodule/blitz.py, Blob b8c74fb8da4a5dfabfc2d7b78b545f0c035ccff8
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
from blitz import nutze
from GroDenKiBeziehungsSuchkern import Suchkern
basis=Path(__file__).resolve().parents[2]
with (basis/'Forschungsverbund/Aufgaben.csv').open(encoding='utf8') as f:
    aufgaben=list(csv.DictReader(f,delimiter=';'))
with TemporaryDirectory() as d:
    kern=Suchkern(Path(d)/'beziehungen.sqlite')
    kern.punkt('FORMEL','Universalformel','Erhaltung Minimalität Wiederholung','Millennium/Universalformel.md','bestätigt')
    for a in aufgaben:
        k=a['ID']
        kern.punkt(k,k,a['Frage'],a['Quelle'],'bestätigt')
        kern.beziehung('B-'+k,k,'FORMEL','Arbeitsanschluss','Rückweg','Arbeitsentwurf',a['Quelle'],'offen')
        assert kern.weg(k,'FORMEL',fachlich=True)
        assert not kern.weg(k,'FORMEL',fachlich=True,nur_bestaetigt=True)
        bezug=[k,'Arbeitsanschluss','FORMEL']
        ergebnis=nutze(Path(d)/'blitz.jsonl','GT-'+k,'Raetsel',k,'FORMEL',[bezug])['nachher']
        assert ergebnis['aufwand']==1
        assert ergebnis['kleinste']==[[bezug]]
        print(k,ergebnis['aufwand'],ergebnis['kleinste'])
    assert len(aufgaben)==27
    kern.schliessen()
