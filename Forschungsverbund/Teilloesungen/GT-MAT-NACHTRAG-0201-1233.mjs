/* GT-MAT-NACHTRAG-0201-1233; reproduzierbare Rechengegenprobe; keine Lean-Ausführung. */
function pruefung(){
const a=(b,m)=>{if(!b)throw Error(m)},mod=(x,m)=>((x%m)+m)%m,out={};
// Mengen: alle 256×256 Bitmengen, unabhängige Schnitt-/Vereinigungszählung.
const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};let setCases=0;for(let x=0;x<256;x++)for(let y=0;y<256;y++){a(pop(x|y)===pop(x)+pop(y)-pop(x&y),"Menge");setCases++}
let sizeCases=0;for(let x=0;x<=8;x++)for(let y=0;y<=8;y++){const sizes=new Set();for(let i=0;i<=Math.min(x,y);i++){const A=new Set(Array.from({length:x},(_,j)=>j)),B=new Set([...Array.from({length:i},(_,j)=>j),...Array.from({length:y-i},(_,j)=>x+j)]);a(A.size===x&&B.size===y,"Größe");sizes.add(new Set([...A,...B]).size)}a(sizes.size===Math.min(x,y)+1,"Schnittfaser");sizeCases++}out.mengen={setCases,sizeCases};
// Z[φ] exact, φ²=φ+1.
const plus=([x,y],[z,w])=>[x+z,y+w],minus=([x,y])=>[-x,-y],times=([x,y],[z,w])=>[x*z+y*w,x*w+y*z+y*w],p=[0,1],neg=(x,y)=>plus(x,minus(y)),eq=(x,y)=>x[0]===y[0]&&x[1]===y[1],same=(x,y)=>eq(x[0],y[0])&&eq(x[1],y[1]);
const R=([x,y])=>[y,neg(times(p,y),x)],A=([x,y])=>[x,neg(times(p,x),y)],B=([x,y])=>[neg(times(p,y),x),y],Q=([x,y])=>plus(neg(times(x,x),times(p,times(x,y))),times(y,y));
let qc=0;for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++){let z=[[x,y],[u,v]];for(let f of[A,B]){a(eq(Q(z),Q(f(z)))&&same(f(f(z)),z),"Spiegel");qc++}a(same(A(B(z)),R(R(z)))&&same(B(A(A(B(z)))),z),"AB");let t=z;for(let i=0;i<5;i++)t=R(t);a(same(t,z.map(minus)),"R5");for(let i=0;i<5;i++)t=R(t);a(same(t,z),"R10")}out.spiegel={qc};
// W, 24er Schließung, Fenster.
let f=[2,3];for(let n=2;n<74;n++)f.push(mod(f[n-1]+f[n-2],9));let w=Array.from({length:36},(_,n)=>mod(f[2*n]+f[n]*f[n+1]-1,9)+1);a(f[24]===2&&f[25]===3,"24");a(w.every((x,i)=>x===w[i%12]),"W12");let counts=[];for(let l=1;l<=3;l++){let keys=new Map();for(let i=0;i<24;i++){let k=w.slice(i,i+l).join(",");keys.set(k,[...(keys.get(k)||[]),i])}counts.push(keys.size);if(l===3)a([...keys.values()].every(xs=>xs.length===2&&xs[1]-xs[0]===12),"Triple")}a(counts.join()==="4,11,12","Fenster");out.quer={counts,positions:24};
// Transfermodell, 0..13.
let states=0,steps=0;for(let n=0;n<=13;n++)for(let j=0;j<=n;j++){states++;let k=n-j;if(j){let c=j-1,d=k+1;a(c+d===n&&c+1===j&&d-1===k,"Transfer");steps++}}out.transfer={states,steps};
// F2: enumerate all vectors in span via XOR combinations, complement subset by brute force.
function span(v){const S=new Set([0]);for(const x of v){const T=[...S];for(const y of T)S.add(x^y)}return S}
let ranks=[0,0,0,0],subsets=0;for(let m=0;m<512;m++){let cols=[m&7,(m>>3)&7,(m>>6)&7],r=Math.log2(span(cols).size);ranks[r]++;let min=Infinity;for(let mask=0;mask<128;mask++){let e=[];for(let i=1;i<=7;i++)if(mask>>(i-1)&1)e.push(i);if(span([...cols,...e]).size===8)min=Math.min(min,e.length);subsets++}a(min===3-r,"Rang")}out.rang={matrices:512,ranks,subsets};
// Hodge products: compare polynomial coefficients with independent tuple enumeration and complement.
let vectors=0,tuples=0,checks=0,example;function run(ds){vectors++;let N=ds.reduce((a,b)=>a+b,0),d=[1];for(const m of ds){const n=Array(d.length+m).fill(0);for(let i=0;i<d.length;i++)for(let j=0;j<=m;j++)n[i+j]+=d[i];d=n}let direct=Array(N+1).fill(0);function visit(k,s){if(k===ds.length){direct[s]++;tuples++;return}for(let j=0;j<=ds[k];j++)visit(k+1,s+j)}visit(0,0);for(let k=0;k<=N;k++){checks++;a(d[k]===direct[k]&&d[k]===d[N-k],"Hodge")};if(ds.join(",")==="2,3,4")example=d}
function gen(ds,l){if(ds.length===l){run(ds);return}for(let m=0;m<=5;m++)gen([...ds,m],l)}for(let l=1;l<=4;l++)gen([],l);out.hodge={vectors,tuples,checks,example};
// A5: direct commutator set, parity.
function perms(xs){if(!xs.length)return [[]];return xs.flatMap((x,i)=>perms(xs.filter((_,j)=>i!==j)).map(p=>[x,...p]))}const I=[0,1,2,3,4],key=p=>p.join(""),mul=(a,b)=>b.map(x=>a[x]),inv=p=>I.map(i=>p.indexOf(i)),even=p=>p.reduce((s,x,i)=>s+p.slice(i+1).filter(y=>y<x).length,0)%2===0;let G=perms(I).filter(even);const comm=new Set();for(const x of G)for(const y of G)comm.add(key(mul(mul(mul(x,y),inv(x)),inv(y))));a(G.length===60&&comm.size===60&&G.every(x=>comm.has(key(x))),"A5");out.gruppe={group:G.length,pairs:G.length**2,distinct:comm.size};
// Gleichstand: vertauschen bei gleicher zulässiger Menge.
let sets=0,candidates=0,broken=0;for(let n=1;n<=8;n++)for(let mask=1;mask<(1<<n);mask++){let M=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);sets++;if(M.length===1)continue;for(let x of M){let y=M.find(v=>v!==x);let N=M.map(v=>v===x?y:v===y?x:v).sort((a,b)=>a-b);candidates++;if(N.join()==M.join()&&y!==x)broken++}}a(candidates===broken&&candidates===1757,"Gleichstand");out.gleichstand={sets,candidates,broken};
// Restfaser: direkte Paarzählung gegen unabhängig berechnete Wurzelhäufigkeiten.
let rows=[],total=0;for(let k=1;k<=6;k++){let m=3**k;let f=new Uint16Array(m*m),r=new Uint16Array(m),max=0,distinct=0;for(let x=0;x<m;x++)r[x*x%m]++;for(let x=0;x<m;x++)for(let y=0;y<m;y++){let i=((x+y)%m)*m+x*y%m;let v=++f[i];if(v===1)distinct++;if(v>max)max=v}let expected=k%2===0?3**(k/2):2*3**((k-1)/2);a(max===expected,"Maximum");for(let s=0;s<m;s++)for(let p=0;p<m;p++)a(f[s*m+p]===r[mod(s*s-4*p,m)],"Diskriminante");for(let x=0;x<m;x++)for(let y=0;y<m;y++){let s=mod(x+y,m),d=mod(x-y,m),inv2=(m+1)/2;a(mod((s+d)*inv2,m)===x&&mod((s-d)*inv2,m)===y,"Inverse")}rows.push({m,distinct,max,expected,cases:m*m});total+=m*m}out.rest={rows,total,discriminantChecks:total,differenceChecks:total};
return out
}
console.log(JSON.stringify(pruefung(), null, 2));
