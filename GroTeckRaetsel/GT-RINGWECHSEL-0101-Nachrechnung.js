/*
GT-RINGWECHSEL-0101 / GT-RINGWECHSEL-RUECKWEG-0101 – eigenständige endliche Nachrechnung
Dennis Christian Großer (ORCID 0009-0001-0727-9505), GroTeck Hausmeisterservice / KiBi Spezial.
KI-gestützte Implementierung und Gegenprüfung: Navi, 01.01.2027.
Feste Originalquellen: https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/2f343dd60cc21700f288c0619265f87772ebdc6b/GroAlleRinge.lean
https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/b6a7b44fb82fd28346e6da637b04d38cb605e59b/GroAlleRinge.lean
Ausführen: node GT-RINGWECHSEL-0101-Nachrechnung.js
Nur Node-Standardbibliothek, kein Netzwerk, kein Fremdcode, kein Lean-Lauf.
Die Tests bestätigen endliche Beispiele, nicht die unbeschränkte Aussage.
*/
'use strict';
const assert = require('node:assert/strict');
const mod = (x,m) => ((x%m)+m)%m;
const T = ([a,b]) => [b,a+b];
const G = ([a,b],m) => mod(a,3)===2 && mod(2*b-3*a,m)===0;
const F = (p,m,s=4) => {
  const q=T(p);
  return q.map(x=>mod(G(q,m)?s*x:x,m));
};
function orbit(m,s=4) {
  const start=[2%m,3%m], seen=new Map();
  let p=start, primitive=true;
  while (!seen.has(p.join(','))) {
    seen.set(p.join(','),seen.size);
    primitive &&= p[0]%3!==0 || p[1]%3!==0;
    p=F(p,m,s);
  }
  const firstSeen=seen.get(p.join(','));
  return {m,s,firstRepeat:seen.size,firstSeen,cycle:seen.size-firstSeen,
    repeat:p,returnStart:firstSeen===0,primitive};
}
const rings=[3,9,27,81,243,729].map(m=>orbit(m));
for (const [k,r] of rings.entries()) {
  assert.equal(r.firstRepeat,8*9**k);
  assert.equal(r.firstRepeat,r.m*r.m-(r.m/3)**2);
  assert.equal(r.returnStart,true);
  assert.equal(r.primitive,true);
}
assert.equal(rings.reduce((n,r)=>n+r.firstRepeat,0),531440);
const negative=[1,2,4,5].map(s=>orbit(27,s));
assert.deepEqual(negative.map(r=>[r.s,r.firstRepeat,r.firstSeen,r.cycle,r.repeat,r.returnStart]),[
  [1,72,0,72,[2,3],true],[2,360,36,324,[25,24],false],
  [4,648,0,648,[2,3],true],[5,360,36,324,[25,24],false]]);
let inverseChecks=0;
for (const {m} of rings) {
  const c=(1+m*(m%4===1?3:1))/4;
  assert.equal(mod(4*c,m),1);
  const back=p=>{
    const [a,b]=G(p,m)?p.map(x=>c*x):p;
    return [mod(b-a,m),mod(a,m)];
  };
  for (let a=0;a<m;a++) for (let b=0;b<m;b++) {
    const p=[a,b];
    assert.deepEqual(back(F(p,m)),p);
    assert.deepEqual(F(back(p),m),p);
    inverseChecks+=2;
  }
}
assert.equal(inverseChecks,1195740);
// Restore: exakte ganze Zahlen, KEINE modulare Kürzung der iterierten Zustände.
const bm=(x,m)=>((x%m)+m)%m;
const bT=([a,b])=>[b,a+b];
const bG=([a,b],m)=>bm(a,3n)===2n && bm(2n*b-3n*a,m)===0n;
const bF=(p,m)=>{const q=bT(p);return bG(q,m)?q.map(x=>4n*x):q;};
let mismatchChecks=0,restoreChecks=0;
for(let h=0;h<=3;h++){
  const mh=3**(h+1),H=BigInt(mh);
  for(let k=0;k<=h;k++){
    const mk=3**(k+1),K=BigInt(mk);
    for(let a=0;a<mh;a++) for(let b=0;b<mh;b++){
      const p=[a,b],q=T(p),lo=F(p,mk),hi=F(p,mh).map(x=>mod(x,mk));
      const miss=G(q,mk)&&!G(q,mh), unequal=lo[0]!==hi[0]||lo[1]!==hi[1];
      assert.equal(unequal,k!==0&&miss);mismatchChecks++;
      let low=[BigInt(a),BigInt(b)],high=[...low],scale=1n;
      for(let n=1;n<=32;n++){
        const next=bT(high); // Miss zählt entlang der h-Bahn.
        if(bG(next,K)&&!bG(next,H))scale*=4n;
        low=bF(low,K);high=bF(high,H);
        assert.equal(low[0],scale*high[0]);
        assert.equal(low[1],scale*high[1]);restoreChecks++;
      }
    }
  }
}
assert.equal(mismatchChecks,28602);
assert.equal(restoreChecks,915264);
assert.deepEqual(F([1,11],9),[8,3]);
assert.deepEqual(F([1,11],27).map(x=>mod(x,9)),[2,3]);
assert.deepEqual(F([1,5],3),[2,0]);
assert.deepEqual(F([1,5],9).map(x=>mod(x,3)),[2,0]);
console.log('Ringe: '+rings.map(r=>r.firstRepeat).join(', ')+'; 531440 Zustände');
console.log('Skalen mod27: '+negative.map(r=>`${r.s}: erster Repeat ${r.firstRepeat}, erstmals ${r.firstSeen}, Zyklus ${r.cycle}, Zustand (${r.repeat})`).join('; '));
console.log('Mismatch: '+mismatchChecks+'; Restore: '+restoreChecks+'; Inversen: '+inverseChecks+'; alle bestanden');
console.log('Projektionsgegenbeleg M9/M27: (1,11) -> (8,3) vs. (2,3); M3/M9: beide (2,0)');
console.log('PASS (endliche Gegenprobe, keine neue formale Abnahme)');
