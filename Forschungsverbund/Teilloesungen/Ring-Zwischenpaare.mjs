function ringSummen(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const mod=(a,m)=>(a%m+m)%m;
 function solve(s,{m=null,L=null,U=null}={}){
  let c=0,basis=[0];for(let x of s){c=x-c;basis.push(c)}
  const n=s.length,coef=n%2?2:0;
  let candidates=[];
  if(m!==null){
   // solve only closure for x1; no enumerate tuples
   if(coef===0){if(mod(c,m)===0)candidates=Array.from({length:m},(_,i)=>i)}
   else {let g=m%2===0?2:1;if(mod(c,g)===0){let a=g===1?mod(c*((m+1)/2),m):mod(c/2,m/2);candidates=Array.from({length:g},(_,i)=>a+i*(m/g))}}
  }else if(coef===2){if(c%2===0)candidates=[c/2]}
  else if(c===0&&L!==null&&U!==null){let lo=L,hi=U;for(let i=0;i<n;i++){let b=basis[i];lo=Math.max(lo,i%2===0?L-b:b-U);hi=Math.min(hi,i%2===0?U-b:b-L)}for(let a=lo;a<=hi;a++)candidates.push(a)}
  let solutions=candidates.map(a=>basis.slice(0,n).map((b,i)=>m===null?b+(i%2?-a:a):mod(b+(i%2?-a:a),m))).filter(x=>L===null||x.every(v=>v>=L&&v<=U));
  ok(solutions.every(x=>x.every((v,i)=>m===null?v+x[(i+1)%n]===s[i]:mod(v+x[(i+1)%n],m)===mod(s[i],m))),"closure");
  return {s,m,n,c,coef,solutions,count:solutions.length};
 }
 const cases=[
  {label:"5-cycle integer",s:[5,8,13,21,15],opt:{L:1,U:20},expect:1}, // values 2,3,5,8,13
  {label:"4-cycle integer consistent",s:[6,6,6,6],opt:{L:1,U:9},expect:5},
  {label:"4-cycle integer inconsistent",s:[6,6,6,7],opt:{L:1,U:9},expect:0},
  {label:"5-cycle mod9",s:[5,8,13,21,15],opt:{m:9},expect:1},
  {label:"5-cycle mod26",s:[5,8,13,21,15],opt:{m:26},expect:2},
  {label:"5-cycle mod26 impossible",s:[5,8,13,21,16],opt:{m:26},expect:0},
  {label:"24-cycle mod9 consistent",s:Array(24).fill(5),opt:{m:9},expect:9},
  {label:"24-cycle mod26 consistent",s:Array(24).fill(5),opt:{m:26},expect:26},
  {label:"24-cycle mod9 inconsistent",s:Array(23).fill(5).concat(6),opt:{m:9},expect:0}
 ];
 let results=cases.map(c=>{let r=solve(c.s,c.opt);ok(r.count===c.expect,c.label);return {label:c.label,...r}});
 // Independent small reference: for m in {2,3,4,9,26}, short cycles, compare each closure result with direct x1 scan.
 let comparisons=0;for(let m of [2,3,4,9,26])for(let n of [3,4,5])for(let last=0;last<m;last++){
  let s=Array.from({length:n},(_,i)=>i===n-1?last:mod(i+2,m));let got=solve(s,{m}).count,ref=0;for(let a=0;a<m;a++){let x=a;for(let si of s)x=mod(si-x,m);if(x===a)ref++}ok(got===ref,"reference");comparisons++;
 }
 return {results,comparisons,proof:"closure (1−(−1)^n)x1=c_{n+1}; odd n gives 2x1=c, even n gives 0=c"};
}
console.log(JSON.stringify(ringSummen(),null,2));
