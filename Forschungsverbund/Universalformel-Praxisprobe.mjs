// GT-UF-SELBSTPRAXIS-3012 · Dennis Christian Großer · ORCID 0009-0001-0727-9505
// KI-unterstützte synthetische Gegenprobe; kein Beweis allgemeiner Gültigkeit.
// Ausführung: node Universalformel-Praxisprobe.mjs
const ergebnisse = {};
const pruefe = (gruppe, bedingung) => {
  if (!bedingung) throw new Error("FAIL " + gruppe);
  ergebnisse[gruppe] = (ergebnisse[gruppe] || 0) + 1;
};
const mod = (x,m) => ((x % m) + m) % m;
const H = (a,b) => [a+b,a+2*b];
const J = (s,t) => [2*s-t,t-s];
const gleich = (a,b) => JSON.stringify(a) === JSON.stringify(b);
for(let a=-16;a<=16;a++) for(let b=-16;b<=16;b++) {
  pruefe("Umkehrung_HJ", gleich(J(...H(a,b)),[a,b]));
  pruefe("Umkehrung_JH", gleich(H(...J(a,b)),[a,b]));
}
function bahn(m) {
  let a=2%m,b=3%m; const seen=[];
  do {seen.push([a,b]); [a,b]=[b,mod(a+b,m)];} while(a!==2%m||b!==3%m);
  return seen;
}
const p9=bahn(9),p27=bahn(27);
pruefe("Perioden",p9.length===24&&p27.length===72);
const z=new Map();
for(let i=0;i<p27.length;i++){
  const schatten=p27[i].map(x=>mod(x,9));
  pruefe("Ring_Schatten",gleich(schatten,p9[i%24]));
  const k=JSON.stringify(schatten); z.set(k,(z.get(k)||0)+1);
  pruefe("Ring_Rueckweg",i%24+24*Math.floor(i/24)===i);
}
pruefe("Ring_Mehrdeutigkeit",z.size===24&&[...z.values()].every(n=>n===3));
// Kandidaten kodieren (zulässig, Kosten); unbekannt ist nicht zulässig.
function minimal(xs) {
  const ok=xs.filter(x=>x.zulaessig===true);
  if(!ok.length) return [];
  const c=Math.min(...ok.map(x=>x.kosten));
  return ok.filter(x=>x.kosten===c).map(x=>x.id);
}
function* listen(n, xs=[]){
  if(n===0){yield xs;return;}
  for(const zul of [true,false,null]) for(const kosten of [0,1,2])
    yield* listen(n-1,[...xs,{id:xs.length,zulaessig:zul,kosten}]);
}
for(let n=0;n<=4;n++) for(const xs of listen(n)) {
  const ref=xs.filter(x=>x.zulaessig===true&&xs.every(y=>y.zulaessig!==true||x.kosten<=y.kosten)).map(x=>x.id);
  pruefe("Endliche_Minimalitaet",gleich(minimal(xs),ref));
}
pruefe("Gleichstand",gleich(minimal([{id:0,zulaessig:true,kosten:1},{id:1,zulaessig:true,kosten:1}]),[0,1]));
pruefe("Unbekannt_sperrt",minimal([{id:0,zulaessig:null,kosten:0}]).length===0);
// Synthetisches Dreieck: vorhandene Beziehung ist getrennt von tatsächlicher Freigabe.
const kanten=[[0,1],[0,2],[1,0],[1,2],[2,0],[2,1]];
function kurz(aktiv,a,b) {
  const q=[[a]], gesehen=new Set([a]);
  while(q.length){const p=q.shift(),v=p.at(-1); if(v===b)return p;
    for(const [x,y] of aktiv) if(x===v&&!gesehen.has(y)){gesehen.add(y);q.push([...p,y]);}}
  return null;
}
for(let maske=0;maske<64;maske++){
  const aktiv=kanten.filter((_,i)=>maske&(1<<i));
  const hat=(x,y)=>aktiv.some(([u,v])=>u===x&&v===y);
  for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a!==b){
    const c=3-a-b;
    const erwartet=hat(a,b)?1:hat(a,c)&&hat(c,b)?2:null;
    const p=kurz(aktiv,a,b);
    pruefe("Dreieck_Weg",gleich(p?p.length-1:null,erwartet));
    pruefe("Dreieck_Rechte",!p||p.slice(1).every((v,i)=>hat(p[i],v)));
    // Hinweg ist kein Nachweis der Rückfreigabe.
    const rueck=kurz(aktiv,b,a);
    pruefe("Dreieck_Rueckweg",!rueck||rueck.slice(1).every((v,i)=>hat(rueck[i],v)));
  }
}
// Hausmeisterservice: Modell der vorhandenen öffentlichen Paket-Abhängigkeiten.
// Basis benötigt Zugang; Zusätze können eigene Voraussetzungen haben.
const paket={Basis:["Zugang"],Komfort:["Zugang","Aussen"],Komplett:["Zugang","Aussen","Foto"]};
for(let maske=0;maske<8;maske++){
  const verf=["Zugang","Aussen","Foto"].filter((_,i)=>maske&(1<<i));
  for(const [name,bedarf] of Object.entries(paket)){
    const fehlt=bedarf.filter(x=>!verf.includes(x));
    const erwartet=name==="Basis"?!!(maske&1):name==="Komfort"?(maske&3)===3:maske===7;
    pruefe("Hausservice_Abhaengigkeit",(fehlt.length===0)===erwartet);
  }
}
// Verlustbeispiel: Restklasse erhält die Ortsfrage, nicht die ursprüngliche Zahl.
pruefe("Gegenbeispiel_Informationsverlust",2!==26&&mod(2,24)===mod(26,24));
console.log(JSON.stringify({kennung:"GT-UF-SELBSTPRAXIS-3012",ergebnisse,gesamt:Object.values(ergebnisse).reduce((a,b)=>a+b,0)},null,2));
