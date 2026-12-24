from pathlib import Path
import itertools, runpy
b=Path(__file__).parent
org=b
gro=runpy.run_path(str(org/'grocode-interpreter-2026-12-09.py'))
kern=runpy.run_path(str(org/'werkstatt'/'GroDenKiBeziehungsSuchkern.py'))
probe=runpy.run_path(str(b/'Anschlussprobe-2026-12-24.py'))['pruefanschluss']
texte=[(org/n).read_text() for n in ('GroDenKiModulwahl08.gro','GroDenKiSuchwahl07.gro','Kugelweg.gro')]
for a,z,w,e in itertools.product(('A','B','C','D','AB','BC','FEHLT'),('A','B','C','D','AB','BC','FEHLT'),(True,False),(True,False)):
 r=probe(gro,kern,texte,a,z,w,e)
 soll='STOPP:WURZEL' if not w else 'LUECKE' if 'FEHLT' in (a,z) else 'VORLEGEN' if not e else 'FUND' if a==z or (a!='D' and z!='D') else 'LUECKE'
 assert r['status']==soll,(a,z,w,e,r,soll)
print('196/196 Kombinationen PASS; inklusive Richtungs-, Durchlass-, Weg- und Daten-Gegenprobe')
print(probe(gro,kern,texte,'A','C',True,True))
print(probe(gro,kern,texte,'C','A',True,True))
