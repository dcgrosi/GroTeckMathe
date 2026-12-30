// GT-MAT-SECHS-MODULPRUEFUNG-3012; Node.js or plain ECMAScript
// Dennis Christian Großer, ORCID 0009-0001-0727-9505; KI-Ausarbeitung Navi.
// Only the stated recurrence, finite residue orbits and finite ABC examples are tested.
const assert=(p,s)=>{if(!p)throw new Error(s)};
const mod=(a,m)=>((a%m)+m)%m;
let a=2n,b=3n;
function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
function factor(n){const factors=[];let z=n;for(let p=2n;p*p<=z;p+=(p===2n?1n:2n)){let e=0;while(z%p===0n){z/=p;e++}if(e)factors.push([p,e])}if(z>1n)factors.push([z,1]);assert(factors.reduce((s,[p,e])=>s*p**BigInt(e),1n)===n,"factorization");return factors}
const abc=[];
for(let n=0;n<1000;n++){
 const c=a+b,e=b*b-a*b-a*a,ep=c*c-b*c-b*b;
 assert(e===(n%2?-1n*-1n:-1n)&&ep===-e,"Cassini sign");
 assert(a*c-b*b===-e&&b*c>a*b,"exact golden ratio bracket");
 if(n<40){
  assert(gcd(a,b)===1n&&gcd(a,c)===1n&&gcd(b,c)===1n,"coprime ABC triple");
  const factors=[...new Set([a,b,c].flatMap(x=>factor(x).map(([p])=>String(p))))].map(BigInt);
  const rad=factors.reduce((s,p)=>s*p,1n);
  abc.push({n,a:String(a),b:String(b),c:String(c),rad:String(rad),quality:Math.log(Number(c))/Math.log(Number(rad)),hit:c>rad});
 }
 [a,b]=[b,c];
}
const counts=[];
for(let k=1;k<=8;k++){
 const m=3**k;let a=2%m,b=3%m,n=0;const groups=new Map(),rows=[];
 do{
  const e=n%2?1:-1,key=[a,e,b%3].join(","),nonsingular=(2*b-a)%3!==0;
  assert(mod(b*b-a*b-a*a-e,m)===0,"ring invariant");
  groups.set(key,(groups.get(key)||0)+1);rows.push({key,nonsingular});
  [a,b]=[b,(a+b)%m];n++;
  assert(n<=8*3**(k-1),"period limit");
 }while(a!==2%m||b!==3%m);
 assert(n===8*3**(k-1),"period");
 const nons=rows.filter(x=>x.nonsingular).length;
 assert(nons===3*n/4,"nonsingular fraction");
 assert(rows.every(x=>!x.nonsingular||groups.get(x.key)===1),"nonsingular unique");
 const amb=rows.filter(x=>!x.nonsingular&&groups.get(x.key)>1).length;
 if(k>=2)assert(amb===n/4,"singular collision");
 counts.push({k,m,steps:n,nonsingular:nons,singular:n-nons,singularAmbiguous:amb});
}
const out={ratioSteps:1000,abcTests:abc.length,abcHits:abc.filter(x=>x.hit).length,bestABC:[...abc].sort((a,b)=>b.quality-a.quality)[0],ringStates:counts.reduce((s,x)=>s+x.steps,0),counts};
console.log(JSON.stringify(out,null,2));
