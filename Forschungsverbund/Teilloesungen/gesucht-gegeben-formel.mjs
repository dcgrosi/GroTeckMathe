function grundprobe(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(x,m)=>(x%m+m)%m;
 const D=x=>Number(((BigInt(x)-1n)%9n+9n)%9n+1n);
 // Gesucht nur Endquersumme, nicht Ringposition. Gegeben L_j=24*3^j.
 const ringFormula=j=>j===0?6:9;
 const ring=[0,1,2,3].map(j=>({j,antwort:ringFormula(j),kleinerGegenfall:D(24n*3n**BigInt(j))}));
 ok(ring.every(x=>x.antwort===x.kleinerGegenfall),"ring");
 // Gesucht Zentrum/Unterschied; keine vollständige Liste nötig.
 function paar(S,D,domain){
  let a=(S+D)/2,b=(S-D)/2;
  if(domain==="Z"&&(!Number.isInteger(a)||!Number.isInteger(b)))return null;
  if(domain==="N0"&&(!Number.isInteger(a)||!Number.isInteger(b)||a<0||b<0))return null;
  return [a,b];
 }
 const pair=[["Z",10,3],["Q",10,3],["N0",10,4],["N0",3,5],["Z",3,5]].map(([domain,S,D])=>({domain,S,D,antwort:paar(S,D,domain)}));
 ok(pair[0].antwort===null&&pair[1].antwort.join()==="6.5,3.5"&&pair[2].antwort.join()==="7,3"&&pair[3].antwort===null&&pair[4].antwort.join()==="4,-1","pair");
 function prime(n){if(n<2||!Number.isSafeInteger(n))return false;for(let p=2;p*p<=n;p++)if(n%p===0)return false;return true;}
 // Ziel: ein zulässiges Paar mit kleinstem |p−q|, nicht Existenz für alle N.
 function goldbach(N){
  const m=N/2;let d0=[];
  for(let d=0;d<6;d++)if(mod(d-m,2)===1&&(m%3===0?d%3!==0:d%3===0))d0.push(d);
  const candidates=[],answers=[];
  // Sonderfall 2 oder 3 separat; keine verbotene Verwerfung dieser Primzahlen.
  for(let p of [2,3])if(p<=m&&prime(N-p))answers.push([p,N-p]);
  such: for(let base=0;base<=m-5;base+=6){for(const r of d0){const d=base+r;if(d>m-5)break;const a=m-d,b=m+d;candidates.push([a,b]);if(prime(a)&&prime(b)){answers.push([a,b]);break such;}}}
  answers.sort((a,b)=>(a[1]-a[0])-(b[1]-b[0]));
  return {N,m,allowed_d_mod6:d0,checked:candidates,answer:answers[0]??null};
 }
 const gb=[4,6,8,18,34,44,100].map(N=>{let r=goldbach(N);let reference=null;for(let p=N/2;p>=2;p--)if(prime(p)&&prime(N-p)){reference=[p,N-p];break;}ok(JSON.stringify(r.answer)===JSON.stringify(reference),"goldbach");return r;});
 // Gesucht unmittelbare Urbilder, nicht allgemeine Collatz-Konvergenz.
 const pred=n=>[2*n,...(n%6===4?[(n-1)/3]:[])];
 const collatz=[1,4,10,16,20].map(n=>({n,antwort:pred(n)}));
 ok(collatz.every(x=>x.antwort.every(t=>(t%2===0?t/2:3*t+1)===x.n)),"collatz");
 // Absichtlich keine trigonometrische Zahlensuche: algebraischer Faktorbeweis
 // x=2cos(pi/5), cos(3theta)=-cos(2theta) -> (x+2)(x²-x-1)=0.
 // Punktprobe als Kontrolle, nicht Beweis.
 const phi=(1+Math.sqrt(5))/2;
 const pentagon={given:"n integer ≥3, 2cos(pi/n)=phi",answer:5,control:Math.abs(2*Math.cos(Math.PI/5)-phi)<1e-14,scope:"conditional angle equation, not derivation of geometry from recurrence"};
 ok(pentagon.control,"pentagon");
 return {ring,pair,goldbach:gb,collatz,pentagon};
}
console.log(JSON.stringify(grundprobe(),null,2));
