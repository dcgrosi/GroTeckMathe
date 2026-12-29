"""Zwei Knoten mit derselben Eingabe. Alle binären Tabellen auf vier Eingaben."""
from itertools import product
from collections import Counter
X=range(4)
tab=list(product((0,1), repeat=4))
ergebnis=Counter()
for u,v,q in product(tab,repeat=3):
    def reicht(z):
        return all(z[i]!=z[j] or q[i]==q[j] for i,j in product(X,repeat=2))
    paar=tuple(2*u[i]+v[i] for i in X)
    gemeinsam=any(all(g[paar[i]]==q[i] for i in X) for g in tab)
    if gemeinsam != reicht(paar):
        raise ValueError((u,v,q))
    if reicht(u) or reicht(v):
        if not gemeinsam:
            raise ValueError("Einzelergebnis verloren")
        ergebnis["Ein Knoten genügt"]+=1
    elif gemeinsam:
        ergebnis["Erst gemeinsam"]+=1
    else:
        ergebnis["Auch zusammen unzureichend"]+=1
    if not reicht(u) and reicht(tuple(2*a+f for a,f in zip(u,v))) and all(
        u[i]!=u[j] or v[i]==v[j] for i,j in product(X,repeat=2)):
        raise ValueError("Abgeleitete Kopie hat angeblich neue Information")
print(sum(ergebnis.values()),dict(ergebnis))
