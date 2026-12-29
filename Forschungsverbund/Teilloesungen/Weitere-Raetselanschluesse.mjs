function neueRae(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 // H described by adjacent sums. Bounds L,U are given, not assumed.
 function faser(s,L,U){
  let c=0,lo=L,hi=U,coef=1,co=[0];for(let x of s){c=x-c;coef=-coef;co.push(c);let a=coef===1?L-c:c-U,b=coef===1?U-c:c-L;lo=Math.max(lo,a);hi=Math.min(hi,b)}
  const n=Math.max(0,hi-lo+1);let reconstruct=a=>co.map((c,i)=>(i%2===0?a:-a)+c);
  let sample=[];for(let a=lo;a<=hi;a++){let xs=reconstruct(a);ok(xs.every(v=>v>=L&&v<=U)&&s.every((v,i)=>v===xs[i]+xs[i+1]),"bad");sample.push(xs)}
  return {s,L,U,lo,hi,n,bits:n===0?null:Math.ceil(Math.log2(n)),sample}
 }
 const f=[faser([6,6,3],1,9),faser([6,5,3],1,9),faser([6,6,3],2,9),faser([11,11,11,11],2,9),faser([11,11,11,11,11],2,9)];
 ok(f[0].n===2&&f[0].bits===1&&f[0].sample.map(x=>x.join("")).join()==="1512,2421","2421");ok(f[1].n===2&&f[1].bits===1&&f[2].n===0&&f[3].n===8&&f[4].n===8,"bounds");
 const m=(n,d)=>(n%d+d)%d;
 let crt=[];for(let r=0;r<26;r++)for(let s=0;s<9;s++){const q=m(r-s,9),x=r+26*q;ok(x%26===r&&x%9===s&&x<234,"CRT");crt.push(x)}
 ok(new Set(crt).size===234,"CRT bijective");
 // Fibonacci index necessity. Small indexed controls only; proof in note.
 const F=[0n,1n];for(let i=2;i<=40;i++)F.push(F[i-1]+F[i-2]);
 const prime=n=>{if(n<2n)return false;for(let d=2n;d*d<=n;d++)if(n%d===0n)return false;return true};
 let controls=[];for(let n=3;n<=30;n++){let divisor=null;for(let d=3;d<n;d++)if(n%d===0){divisor=d;break}if(divisor!==null)ok(F[n]%F[divisor]===0n&&F[divisor]>1n&&F[divisor]<F[n],"F divisibility");if(prime(F[n]))ok(prime(BigInt(n))||n===4,"index necessity");controls.push({n,chainIndex:n-3,value:String(F[n]),prime:prime(F[n]),divisorIndex:divisor,divisor:divisor?String(F[divisor]):null})}
 ok(F[19]===4181n&&F[19]===37n*113n,"prime index not sufficient");
 // Same minima under strictly increasing transformation, small explicit example.
 const costs=[1,1,2,3],mins=c=>c.map((v,i)=>[v,i]).filter(x=>x[0]===Math.min(...c)).map(x=>x[1]);
 ok(JSON.stringify(mins(costs))===JSON.stringify(mins(costs.map(x=>x*x)))&& (1+1)**2!==1**2+1**2,"min counterexample");
 return {adjacent:f,CRT:{states:crt.length,distinct:new Set(crt).size,example:{r:17,s:4,q:m(17-4,9),x:17+26*m(17-4,9)},fixedBitsForNine:Math.ceil(Math.log2(9))},fibonacci:{indexing:"a0=F3, a_n=F_(n+3)",controls,primeIndexNotSufficient:{index:19,value:String(F[19]),factors:[37,113]}},additivity:{costs,min:mins(costs),squared:costs.map(x=>x*x),minSquared:mins(costs.map(x=>x*x)),disjointUnitSets:{separate:1+1,combined:4}}};
}
console.log(JSON.stringify(neueRae(),null,2));
