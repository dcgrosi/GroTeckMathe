import importlib.util,json,collections,pathlib
p=pathlib.Path(__file__).parent
s=importlib.util.spec_from_file_location('gro',p/'grocode-interpreter-2026-12-09.py');g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
h=(p/'GroWurzelauskunft-Spiegelwesen-2026-12-18.html').read_text(); b=json.JSONDecoder().raw_decode(h[h.index('const BASE=')+11:])[0]
adj={n['kennung']:[] for n in b['KNOTEN']}
for e in b['BEZIEHUNGEN']:
 adj[e['a']].append(e['b']);adj[e['b']].append(e['a'])
class Anschluss(g.Läufer):
 def rufe(self,name,w,z):
  if name=='vorhanden':return w[0] in adj
  if name=='beginnen':self.q=collections.deque(w);self.prev={w[0]:None};return True
  if name=='offen':return bool(self.q)
  if name=='naechster':return self.q.popleft()
  if name=='anzahl':return len(adj[w[0]])
  if name=='nachbar':return adj[w[0]][int(w[1])]
  if name=='besucht':return w[0] in self.prev
  if name=='einreihen':self.q.append(w[0]);self.prev[w[0]]=w[1];return True
  return super().rufe(name,w,z)
a=Anschluss();a.laufe(g.lese('\n'.join((p/f).read_text() for f in ['GroDenKiModulwahl08.gro','GroDenKiSuchwahl07.gro','Kugelweg.gro'])))
def weg(x,y,root=True,permit=True):
 status=a.rufe('kugelweg',[root,x,y,permit],1);r=[]
 if status=='FUND':
  while y is not None:r.insert(0,y);y=a.prev[y]
 return status,r
def original(x,y):
 q=[x];prev={x:None}
 for v in q:
  if v==y:
   r=[]
   while v is not None:r.insert(0,v);v=prev[v]
   return r
  for n in adj[v]:
   if n not in prev:prev[n]=v;q.append(n)
 return []
if __name__=='__main__':
 count=0
 for x in adj:
  for y in adj:
   assert weg(x,y)[1]==original(x,y),(x,y);count+=1
 assert weg('DENNIS','BN-P001',False)[0]=='STOPP:WURZEL'
 assert weg('DENNIS','BN-P001',True,False)[0]=='VORLEGEN'
 assert weg('DENNIS','unbekannt')[0]=='LUECKE'
 print(count,'Wegvergleiche identisch; 3 Sperr-/Lueckenproben bestanden')
