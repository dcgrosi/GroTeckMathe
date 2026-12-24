"""GT-GROCODE-ANSCHLUSS-01, 24.12.2026
Navi: separater Datenadapter für vorhandene GroCode-Funktionen und Suchkern.
Nur künstliche Testdaten im RAM. Keine Freigabe, kein Zugriff auf Dennis' Daten.
Originale werden nicht verändert.
"""
from collections import deque

def pruefanschluss(gro, suchkern, modultexte, start, ziel, wurzel, erlaubt):
    # Der vorhandene Suchkern stellt die Quelldaten bereit; dieselbe
    # fachliche Projektion wie Suchkern.weg(fachlich=True).
    kern = suchkern['Suchkern'](':memory:')
    try:
        for x in ('A','B','C','D'):
            kern.punkt(x,x,'Künstlicher Prüfpunkt','Anschlussprobe','bestätigt')
        for k,a,b in (('AB','A','B'),('BC','B','C')):
            kern.beziehung(k,a,b,'Prüfbezug','Rückbezug','Künstlicher Prüfbezug',
                            'Anschlussprobe','bestätigt')
        vorher = kern.alle()
        obj = {o['kennung']:o for o in vorher if o['status']!='abgehakt'}
        graph = {k:set() for k in obj}
        for k,o in obj.items():
            if o['art']=='Beziehung' and 'DENNIS' not in (o['a'],o['b']):
                if o['a'] in obj and o['b'] in obj:
                    for gegen in (o['a'],o['b']):
                        graph[k].add(gegen);graph[gegen].add(k)
        graph.pop('DENNIS',None)
        graph = {k:sorted(v) for k,v in graph.items()}
        schlange=deque(); eltern={}; zuletzt=[None]
        def beginnen(x):
            schlange.clear();eltern.clear();eltern[x]=None;schlange.append(x)
            zuletzt[0]=None;return True
        def naechster():
            zuletzt[0]=schlange.popleft();return zuletzt[0]
        def einreihen(x,y):
            if x in eltern:return False
            eltern[x]=y;schlange.append(x);return True
        datenfunktionen={
            'vorhanden':lambda x:x in graph,'beginnen':beginnen,
            'offen':lambda:bool(schlange),'naechster':naechster,
            'anzahl':lambda x:len(graph[x]),'nachbar':lambda x,i:graph[x][i],
            'besucht':lambda x:x in eltern,'einreihen':einreihen}
        # Nur die acht ausdrücklich als Datenanschluss ausgewiesenen
        # Platzhalter werden zur Laufzeit gebunden; GroCode-Weglogik bleibt original.
        class Anschluss(gro['Läufer']):
            def rufe(self,name,werte,zeile):
                if name in datenfunktionen:return datenfunktionen[name](*werte)
                return super().rufe(name,werte,zeile)
        lauf=Anschluss()
        lauf.laufe(gro['lese']('\n'.join(modultexte)))
        richtung=lauf.rufe('suchwahl',[wurzel,True,False,False,False,False,True,False],1)
        if richtung=='WEG':
            status=lauf.rufe('kugelweg',[wurzel,start,ziel,erlaubt],1)
        else:
            status=richtung
        weg=[]
        if status=='FUND':
            x=zuletzt[0]
            while x is not None:weg.append(x);x=eltern[x]
            weg.reverse()
        vergleich=kern.weg(start,ziel,fachlich=True) if wurzel and erlaubt else []
        if status=='FUND':
            assert weg==vergleich, 'Abweichung zum originalen Suchkern'
        elif status=='LUECKE':
            assert not vergleich, 'Ein Weg wurde übersehen'
        assert kern.alle()==vorher, 'Quelldaten verändert'
        return {'richtung':richtung,'status':status,'weg':weg}
    finally:
        kern.schliessen()
