from heapq import heappush,heappop
from pathlib import Path
from tempfile import TemporaryDirectory
from blitz import nutze
T=(6,7,5,0,1,2,3,4)
S=tuple(reversed(range(8)))
Ti=(3,4,5,6,7,2,0,1)
I=tuple(range(8))
def suche(t,s):
    kosten={I:0}; warteschlange=[(0,I)]
    while warteschlange:
        k,v=heappop(warteschlange)
        if k!=kosten[v]: continue
        for schritt,preis in ((T,t),(S,s)):
            w=tuple(schritt[x] for x in v)
            if k+preis<kosten.get(w,float('inf')):
                kosten[w]=k+preis; heappush(warteschlange,(k+preis,w))
    return kosten[Ti],len(kosten)
for t in range(1,21):
    for s in range(1,21):
        k,n=suche(t,s)
        assert k==min(5*t,t+2*s)
print('400 Gewichtspaare; erreichbare Permutationen',n)
with TemporaryDirectory() as d:
    kanten=[['R-05','GewichteterRückweg','GroSudoku'],['GroSudoku','Komplexitätsübertragung','M01']]
    r=nutze(Path(d)/'blitz.jsonl','KOSTEN','KOSTEN','R-05','M01',kanten,[])['nachher']
    assert r['aufwand']==2
print('Sudoku-Übertragung und allgemeine Komplexität offen')
