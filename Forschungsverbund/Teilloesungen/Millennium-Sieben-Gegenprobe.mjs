function pruefMill(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 // Edge sums, connected components, free integer root parameter per component.
 function solveGraph(n,E,L,U){
  const adj=Array.from({length:n},()=>[]);for(let [u,v,s] of E){adj[u].push([v,s]);adj[v].push([u,s])}
  let sign=Array(n).fill(0),c=Array(n).fill(0),comp=Array(n).fill(-1),parts=[],rootConstraints=[],checks=0;
  for(let root=0;root<n;root++){if(sign[root])continue;let list=[root],p=parts.length;sign[root]=1;comp[root]=p;for(let i=0;i<list.length;i++){let u=list[i];for(let [v,s] of adj[u]){checks++;if(!sign[v]){sign[v]=-sign[u];c[v]=s-c[u];comp[v]=p;list.push(v)}}}parts.push(list);rootConstraints.push({valid:true,forced:null})}
  for(let [u,v,s] of E){let a=sign[u]+sign[v],b=s-c[u]-c[v],p=rootConstraints[comp[u]];checks++;if(a===0){if(b!==0)p.valid=false}else{let x=b/a;if(!Number.isInteger(x)||(p.forced!==null&&p.forced!==x))p.valid=false;else p.forced=x}}
  let ranges=[],count=1;for(let i=0;i<parts.length;i++){let {valid,forced}=rootConstraints[i];let lo=L,hi=U;for(let v of parts[i]){lo=Math.max(lo,sign[v]===1?L-c[v]:c[v]-U);hi=Math.min(hi,sign[v]===1?U-c[v]:c[v]-L)}if(forced!==null){lo=Math.max(lo,forced);hi=Math.min(hi,forced)}let N=valid?Math.max(0,hi-lo+1):0;count*=N;ranges.push({lo,hi,N})}
  let solution=count?sign.map((s,i)=>s*ranges[comp[i]].lo+c[i]):null;
  if(solution)ok(E.every(([u,v,s])=>solution[u]+solution[v]===s)&&solution.every(x=>x>=L&&x<=U),"graph invalid");
  return {count,solution,ranges,checks}
 }
 const gs=[
 {name:"Dreieck",n:3,E:[[0,1,5],[1,2,8],[2,0,7]]},
 {name:"Fünfeck",n:5,E:[[0,1,5],[1,2,8],[2,3,13],[3,4,21],[4,0,15]]},
 {name:"Viererring",n:4,E:[[0,1,6],[1,2,6],[2,3,6],[3,0,6]]},
 {name:"Viererring Widerspruch",n:4,E:[[0,1,6],[1,2,6],[2,3,6],[3,0,7]]},
 {name:"zwei getrennte Kanten",n:4,E:[[0,1,5],[2,3,5]]},
 {name:"K4",n:4,E:[[0,1,5],[1,2,8],[2,3,13],[3,0,10],[0,2,7],[1,3,11]]},
 {name:"Dreieck Halbzahl",n:3,E:[[0,1,5],[1,2,5],[2,0,5]]}
 ];
 const gresults=gs.map(g=>{const r=solveGraph(g.n,g.E,0,13);let brute=0,a=Array(g.n).fill(0);function rec(i){if(i===g.n){if(g.E.every(([u,v,s])=>a[u]+a[v]===s))brute++;return}for(let j=0;j<=13;j++){a[i]=j;rec(i+1)}}rec(0);ok(brute===r.count,"graph brute "+g.name);return {name:g.name,...r,brute}});
 // Riemann: exact arithmetic w represented as numerator with denominator 4, roots w = ±1/4 ± i.
 // P(w)=(16w²+15)^2+64; w=(a+bi)/4.
 const riemann=[];for(let a of [-1,1])for(let b of [-4,4]){let z=[a*a-b*b+15,2*a*b],P=[z[0]*z[0]-z[1]*z[1]+64,2*z[0]*z[1]];ok(P[0]===0&&P[1]===0,"quartet");riemann.push({s:[(a+2)/4,b/4],value:P})}
 // explicit elliptic curves, p≥5 nonzero discriminant assumed checked.
 const mod=(a,p)=>(a%p+p)%p;
 const primes=[5,7,11,13,17,19,23,29,31],curves=[{A:-1,B:0},{A:0,B:1}];
 let traces=[];for(let p of primes)for(let {A,B} of curves){ok(mod(4*A**3+27*B**2,p)!==0,"bad reduction");let N=1;let sq=Array(p).fill(0);for(let y=0;y<p;y++)sq[y*y%p]++;for(let x=0;x<p;x++)N+=sq[mod(x*x*x+A*x+B,p)];let a=p+1-N;ok(a*a<=4*p,"Hasse");ok((a*a%p===0)===(a===0),"trace");traces.push({p,A,B,N,a,normalizedTraceSquared:a*a+"/"+p,finitePhase:a===0,period:a===0?4:null})}
 // Yang–Mills analogue: finite cycle discrete Laplacian, not gauge theory.
 const gaps=[5,10,24,48,72,144].map(N=>{let gap=4*Math.sin(Math.PI/N)**2;return {N,gap,scaled:N*N*gap}});
 ok(gaps.every((x,i)=>i===0||x.gap<gaps[i-1].gap),"gaps");
 // Navier–Stokes shear family, energy density normalized by torus volume.
 const shear=[1,2,5,10].map(k=>({k,initialMeanSquare:0.5,initialMeanGradientSquare:k*k/2,meanSquareAtT1:Math.exp(-2*k*k)/2}));
 // Poincare control: same 1-skeleton cycle, add 2-cell with boundary generator; elementary cellular chain complex.
 const topological=[{space:"cycle C5",V:5,E:5,F:0,H1Rank:1,euler:0},{space:"filled disk with C5 boundary",V:5,E:5,F:1,H1Rank:0,euler:1}];
 return {graph:gresults,riemann,bsd:{traces,phaseZeroCount:traces.filter(x=>x.a===0).length},navier:shear,yang:gaps,poincare:topological,hodge:{projectiveSpace:"H*(CP^n,Q)=Q[h]/(h^{n+1}); powers h^k are represented by intersections of k hyperplanes",method:"known cohomology theorem, no numerical test claimed"}};
}
console.log(JSON.stringify(pruefMill(),null,2));
