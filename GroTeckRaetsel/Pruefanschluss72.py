"""GroTeck | 72er-Pruefanschluss | 29.12.2026
Isolierter Adapter; keine automatische Originalkorrektur.
"""
def D(x): return 1+(x-1)%9
def codebuch():
    f=[0,1]
    for _ in range(2,80): f.append(D(f[-1]+f[-2]))
    out={}
    for n in range(1,73):
        k=(n+1)//2
        b=1 if n%2 else 2
        a,c=f[n+2:n+4]
        out[n]=tuple(map(D,(k+b,b-k,a-1,c-1,a+c,c-a,k)))
    return out
def abstand(a,b):
    return sum(x!=y for x,y in zip(a,b))
def pruefen(anzeige, umfang="einzeln"):
    if len(anzeige)!=7 or any(type(x) is not int or not 1<=x<=9 for x in anzeige):
        return {"status":"STOPP","grund":"Eingang"}
    if umfang!="einzeln":
        return {"status":"STOPP","grund":"Fehlerumfang"}
    kandidaten=[(n,w) for n,w in codebuch().items() if abstand(w,anzeige)<=1]
    if len(kandidaten)!=1:
        return {"status":"OFFEN","kandidaten":len(kandidaten)}
    n,w=kandidaten[0]
    return {"status":"VORSCHLAG","position":n,"anzeige":w,"original_geaendert":False}
def test():
    from itertools import combinations
    c=codebuch()
    assert min(abstand(a,b) for a,b in combinations(c.values(),2))==3
    count=0
    for n,w in c.items():
        assert pruefen(w)["position"]==n
        for j in range(7):
            for v in range(1,10):
                if v==w[j]: continue
                r=list(w);r[j]=v
                e=pruefen(r)
                assert e["position"]==n and e["anzeige"]==w and not e["original_geaendert"]
                count+=1
    assert pruefen([1]*7,"ungeklaert")["status"]=="STOPP"
    assert pruefen([0]*7)["status"]=="STOPP"
    print(count,"Einzelfehler")
if __name__=="__main__": test()
# GroTeck | 72er-Pruefanschluss | 29.12.2026
