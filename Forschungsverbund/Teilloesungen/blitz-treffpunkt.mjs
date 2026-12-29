function blitzTreffpunkt(){
 const fail=(ok,m)=>{if(!ok)throw new Error(m)};
 const D=x=>Number(((BigInt(x)-1n)%9n+9n)%9n+1n);
 function analyse(rows,H,Q,features){
   const key=x=>JSON.stringify(x), groups=new Map();
   for(const row of rows){let k=key(H(row)),q=key(Q(row));if(!groups.has(k))groups.set(k,new Map());let v=groups.get(k);if(!v.has(q))v.set(q,[]);v.get(q).push(row)}
   const required=[...groups.values()].flatMap(g=>{const a=[...g.values()];let p=[];for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)for(const x of a[i])for(const y of a[j])p.push([x,y]);return p});
   const maxTargets=Math.max(...[...groups.values()].map(g=>g.size));
   const candidates=features.map(({name,f,cost})=>{let separates=required.reduce((n,[x,y])=>n+(key(f(x))!==key(f(y))?1:0),0);return {name,alphabet:new Set(rows.map(r=>key(f(r)))).size,cost,separates,meets:separates===required.length}});
   // Enumerate all permitted feature subsets; compare only sufficient subsets; retain ties.
   let best=Infinity,mins=[],checked=0;for(let mask=0;mask<2**features.length;mask++){let chosen=features.filter((_,i)=>Math.floor(mask/2**i)%2),cost=chosen.reduce((n,f)=>n+f.cost,0);checked++;if(required.every(([a,b])=>chosen.some(f=>key(f.f(a))!==key(f.f(b))))){if(cost<best){best=cost;mins=[]}if(cost===best)mins.push(chosen.map(f=>f.name))}}
   const result={domain:rows.length,groups:groups.size,requiredPairs:required.length,maxTargets,lowerBits:Math.ceil(Math.log2(maxTargets)),candidates,checked,minCost:best===Infinity?null:best,minFeatures:mins};
   return {result,required,groups};
 }
 let a=2n,b=3n,v=[];for(let n=1;n<=73;n++){v[n]={n,left:D(a-1n),main:D(a),right:D(a+1n)};[a,b]=[b,a+b]}
 let rr=[];for(let n=1;n<=72;n++){let k=Math.ceil(n/2),p=n%2?1:2;rr.push({n,H:[D(k+p),D(p-k),v[n].left],prev:v[n===1?72:n-1].left,next:v[n+1].left,right:v[n].right})}
 const ff=(name,f,cost)=>({name,f,cost});
 const initial=analyse(rr,r=>r.H,r=>r.n,[ff("positions parity",r=>r.n%2,1),ff("previous shadow parity",r=>r.prev%2,1),ff("next shadow parity",r=>r.next%2,1),ff("previous shadow mod 3",r=>r.prev%3,2),ff("next shadow mod 3",r=>r.next%3,2),ff("previous shadow",r=>r.prev,4),ff("next shadow",r=>r.next,4),ff("right shadow",r=>r.right,4)]);
 // Backward: distinguish collisions. Forward: every possible binary map of observed shadow digits.
 let masks={};for(const side of ["prev","next"]){let valid=[];for(let m=0;m<512;m++)if(initial.required.every(([x,y])=>((m>>(x[side]-1))&1)!==((m>>(y[side]-1))&1)))valid.push(m);let sets=valid.map(m=>Array.from({length:9},(_,i)=>i+1).filter(d=>(m>>(d-1))&1));let min=Math.min(...sets.map(s=>s.length));masks[side]={tested:512,valid:valid.length,minSupport:min,smallest:sets.filter(s=>s.length===min)}}
 const shadowBit=x=>[5,7].includes(x)?1:0;
 const hh=analyse(rr,r=>r.H,r=>r.n,[ff("previous shadow∈{5,7}",r=>shadowBit(r.prev),1),ff("next shadow∈{5,7}",r=>shadowBit(r.next),1),ff("next shadow",r=>r.next,4)]);
 fail(hh.result.groups===63&&hh.result.requiredPairs===9&&hh.result.lowerBits===1&&hh.result.minCost===1,"HH mismatch");
 for(let side of ["prev","next"])fail(new Set(rr.map(r=>JSON.stringify([r.H,shadowBit(r[side])]))).size===72,"HH not unique");
 const pairs=initial.required.map(([x,y])=>({positions:[x.n,y.n],anzeige:x.H,prev:[x.prev,y.prev],next:[x.next,y.next],bits:[shadowBit(x.next),shadowBit(y.next)]}));
 let lift=[];for(let N of [72,216,648]){let rows=Array.from({length:N},(_,i)=>({ ...rr[i%72],absolute:i+1,layer:Math.floor(i/72)}));let g=new Map();for(let x of rows){let k=JSON.stringify(x.H);g.set(k,(g.get(k)||0)+1)}let max=Math.max(...g.values()),features=new Set(rows.map(r=>JSON.stringify([r.H,shadowBit(r.next),r.layer])));fail(features.size===N,"lift");lift.push({N,maxFiber:max,minBits:Math.ceil(Math.log2(max)),candidateAlphabet:2*(N/72),recovered:features.size,interpretation:"periodic repetition of fixed 72-display; layer supplied separately"})}
 let digits=[];for(const lo of [2,1]){let rows=[];for(let a=lo;a<=9;a++)for(let b=lo;b<=9;b++)for(let c=lo;c<=9;c++)for(let d=lo;d<=9;d++)rows.push({x:[a,b,c,d],H:[a+b,b+c,c+d],sum:a+b+c+d,outer:a+d,first:a,last:d,parity:a%2});
 const info=analyse(rows,r=>r.H,r=>r.x,[ff("first digit",r=>r.first,Math.ceil(Math.log2(10-lo))),ff("last digit",r=>r.last,Math.ceil(Math.log2(10-lo))),ff("parity first",r=>r.parity,1)]);
 const sum=analyse(rows,r=>r.H,r=>r.sum,[]),outer=analyse(rows,r=>r.H,r=>r.outer,[]);
 fail(sum.result.minCost===0&&outer.result.minCost===0&&rows.every(r=>r.sum===r.H[0]+r.H[2]&&r.outer===r.H[0]+r.H[2]-r.H[1]),"sums");
 digits.push({lo,exact:info.result,sum:sum.result,outer:outer.result})}
 let pairrows=[];for(let a=0;a<=20;a++)for(let b=0;b<=20;b++)pairrows.push({a,b,s:a+b,d:a-b,p:a*b,sign:a>=b?1:0});
 let sumprod=analyse(pairrows,r=>[r.s,r.p],r=>[r.a,r.b],[ff("orientation a≥b",r=>r.sign,1),ff("parity sum",r=>r.s%2,1),ff("difference",r=>r.d,6)]);
 fail(sumprod.result.lowerBits===1&&sumprod.result.minCost===1,"pair");
 let square=[];for(let x=-100;x<=100;x++)square.push({x,y:x*x+1,bit:x>=0?1:0});
 const m=analyse(square,r=>r.y,r=>r.x,[ff("sign",r=>r.bit,1),ff("parity",r=>Math.abs(r.x)%2,1)]);
 fail(m.result.lowerBits===1&&m.result.minCost===1,"square");
 return {method:"forward candidate functions / backward collisions for target Q; match iff H+F separates every required pair; minimize defined fixed bit cost; all ties preserved",HH:{baseline:initial.result,digitMasks:masks,oneBit:hh.result,pairs,lift},adjacentSums:digits,sumProduct:sumprod.result,mandelbrotOneStep:m.result};
}
console.log(JSON.stringify(blitzTreffpunkt(),null,2));
