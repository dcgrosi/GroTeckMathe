// GT-R02-PHASENBRUECKE-0101 | Dennis Christian Großer / Ausarbeitung mit Navi
// Prüfungsergänzung, kein neues Modul. Öffentliche Grundlage: GroFuenfeckWachstum.lean (isometry, half, closure).
// Ausführung: node ZweiDrei-Drehung-Gegenprobe.mjs
// Exakte Ganzzahlpaare u+v*phi, phi²=phi+1; kein Rundungsvergleich.
const N=(a,b=0n)=>[BigInt(a),BigInt(b)];
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]], neg=x=>[-x[0],-x[1]], sub=(x,y)=>add(x,neg(y));
const mul=(x,y)=>[x[0]*y[0]+x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1]];
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1], p=N(0,1), p2=mul(p,p);
const veq=(x,y)=>x.every((a,i)=>eq(a,y[i])), diff=(x,y)=>x.map((a,i)=>sub(a,y[i]));
const R=([x,y])=>[y,sub(mul(p,y),x)];
const Q=([x,y])=>sub(add(mul(x,x),mul(y,y)),mul(p,mul(x,y)));
const pow=(v,k)=>{for(let i=0;i<k;i++)v=R(v);return v;};
const gcd=(a,b)=>b?gcd(b,a%b):a;
const counts={closure:0,noEarlyReturn:0,radius:0,inverse:0,chainSign:0,phase:0,ratio:0,traceIdentity:0,decision:0,negativeControl:0};
function check(group,ok,detail=''){counts[group]++;if(!ok)throw new Error(group+': '+detail);}
function period(v,k){for(let j=1;j<=10;j++)if(veq(pow(v,k*j),v))return j;throw Error('kein Abschluss');}
const table=[];
for(let k=1;k<=10;k++){
 const order=10/gcd(10,k),a=pow([N(1),N(0)],k),b=pow([N(0),N(1)],k);
 const factor=add(N(2),add(a[0],b[1]));
 table.push({k,order,samePhase:k%2===0,goldenRatio:k!==10&&eq(factor,p2),ratioSquared:k===10?null:factor.map(String)});
 for(let x=-12;x<=12;x++)for(let y=-12;y<=12;y++){
  if(!x&&!y)continue;
  const v=[N(x),N(y)];
  check('closure',veq(pow(v,k*order),v),'k='+k);
  for(let j=1;j<order;j++)check('noEarlyReturn',!veq(pow(v,k*j),v),'k='+k);
  let u=v;
  for(let j=0;j<order;j++){
   check('radius',eq(Q(u),Q(v)),'k='+k);
   check('inverse',veq(pow(pow(u,k),10-k),u),'k='+k);
   u=pow(u,k);
  }
  if(k===10)continue;
  for(const s of [-1,1])check('phase',((s*(-1)**k)===s)===(k%2===0),'k='+k);
  const e=Q(diff(pow(v,k),v)),d=Q(diff(pow(v,2*k),v));
  check('ratio',eq(d,mul(p2,e))===(k===2||k===8),'k='+k);
  check('traceIdentity',eq(d,mul(factor,e)),'k='+k);
 }
}
for(let a=1;a<=20;a++)for(let b=1;b<=20;b++){
 let x=BigInt(a),y=BigInt(b);
 for(let i=0;i<40;i++){const delta=y*y-x*y-x*x,u=y,v=x+y,d2=v*v-u*v-u*u;check('chainSign',delta!==0n&&d2===-delta);x=u;y=v;}
}
// Minimalität erst nach Zulässigkeit. k=10 ist trivial und absichtlich nicht zulässig.
// "samePhase" ist ausdrücklich zugeschaltete synchrone Phasenanforderung, nicht universelles Axiom.
// "goldenRatio" ist ausdrücklich gewählte geometrische Sehnenbedingung.
// Bei Gleichstand keine erfundene Eindeutigkeit. Keine Eingabe für die Zahl fünf.
function choose({phase,gold,weights,candidates}){
 if(typeof phase!=='boolean'||typeof gold!=='boolean'||!Array.isArray(candidates)||typeof weights!=='function')return {status:'LUECKE',choices:[]};
 const possible=table.filter(t=>t.k!==10&&candidates.includes(t.k)&&(!phase||t.samePhase)&&(!gold||t.goldenRatio));
 if(!possible.length)return {status:'LUECKE',choices:[]};
 const scored=possible.map(t=>({...t,cost:weights(t.k)}));
 if(scored.some(t=>!Number.isSafeInteger(t.cost)||t.cost<0))return {status:'LUECKE',choices:[]};
 const best=Math.min(...scored.map(t=>t.cost)),choices=scored.filter(t=>t.cost===best);
 return {status:choices.length===1?'EINDEUTIG':'GLEICHSTAND',choices:choices.map(t=>({k:t.k,order:t.order,cost:t.cost}))};
}
const all=[1,2,3,4,5,6,7,8,9],base={phase:false,gold:false,weights:k=>k,candidates:all};
const decisions={
 unrestricted:choose(base),
 phase:choose({...base,phase:true}),
 gold:choose({...base,gold:true}),
 both:choose({...base,phase:true,gold:true}),
 symmetric:choose({...base,phase:true,gold:true,weights:k=>Math.min(k,10-k)}),
 noCandidate:choose({...base,phase:true,gold:true,candidates:[1,3,5]}),
 unknown:choose({...base,phase:undefined}),
 invalidCost:choose({...base,weights:()=>-1})
};
check('decision',decisions.unrestricted.status==='EINDEUTIG'&&decisions.unrestricted.choices[0].k===1&&decisions.unrestricted.choices[0].order===10);
for(const name of ['phase','gold','both'])check('decision',decisions[name].status==='EINDEUTIG'&&decisions[name].choices[0].k===2&&decisions[name].choices[0].order===5,name);
check('decision',decisions.symmetric.status==='GLEICHSTAND'&&decisions.symmetric.choices.map(t=>t.k).join(',')==='2,8');
for(const name of ['noCandidate','unknown','invalidCost'])check('decision',decisions[name].status==='LUECKE'&&decisions[name].choices.length===0,name);
// Gegenprüfung des Prüfers: dieselbe Assertion muss falsche Sollwerte tatsächlich ablehnen.
function expectReject(wrongClaim,label){
 let caught=false;
 try{check('negativeControl',wrongClaim,label);}
 catch(e){if(e.message==='negativeControl: '+label)caught=true;else throw e;}
 if(!caught)throw Error('Pruefer liess falschen Sollwert durch: '+label);
}
const v=[N(1),N(0)];
expectReject(period(v,1)===5,'falsche Fuenf-Notwendigkeit');
expectReject(period(v,2)===10,'falsche Zweierschritt-Periode');
expectReject(table[0].samePhase,'Einerschritt darf nicht als phasentreu gelten');
expectReject(table[3].goldenRatio,'Sternfolge darf Goldverhaeltnis nicht bestehen');
expectReject(eq(Q([N(2),N(0)]),Q(v)),'Radiusverfaelschung muss erkannt werden');
expectReject(veq(pow(pow(v,2),7),v),'falscher inverser Schritt');
expectReject(veq(pow(v,5),v),'Halb-Umlauf ist nicht Voll-Umlauf');
console.log(JSON.stringify({id:'GT-R02-PHASENBRUECKE-0101',model:'R und Q wie im Original; Zusatzbedingungen getrennt zuschaltbar',counts,total:Object.values(counts).reduce((a,b)=>a+b,0),failed:0,table,decisions,scope:'Gittergegenprobe plus algebraische Herleitung; kein neuer Lean-Lauf, kein modellfreier Beweis'},null,2));
