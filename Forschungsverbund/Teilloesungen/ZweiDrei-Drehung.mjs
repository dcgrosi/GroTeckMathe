function weiter23(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 // Exact integer pairs (u,v) represent u+v*phi, with phi²=phi+1.
 const zero=[0,0],one=[1,0],phi=[0,1],negOne=[-1,0];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
 const neg=a=>[-a[0],-a[1]];
 const mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]];
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const I=[[one,zero],[zero,one]], M=[[zero,one],[negOne,phi]];
 const mat=(a,b)=>Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j]))));
 const matneg=a=>a.map(r=>r.map(neg));
 const matadd=(a,b)=>a.map((r,i)=>r.map((v,j)=>add(v,b[i][j])));
 const scale=(m,s)=>m.map(r=>r.map(x=>mul(s,x)));
 let powers=[I];for(let n=1;n<=10;n++)powers.push(mat(powers[n-1],M));
 assert(eq(matadd(matadd(powers[2],matneg(scale(M,phi))),I),[[zero,zero],[zero,zero]]),"quadratic");
 assert(eq(powers[5],matneg(I))&&eq(powers[10],I),"order");
 assert(powers.slice(1,10).every(p=>!eq(p,I)),"minimal order");
 const Q=[[ [2,0],neg(phi)],[neg(phi),[2,0]]]; // twice the quadratic form x²−phi xy+y²
 const transpose=m=>m[0].map((_,i)=>m.map(r=>r[i]));
 assert(eq(mat(mat(transpose(M),Q),M),Q),"quadratic invariant");
 const orbit=[0,2,4,6,8].map(n=>powers[n].map(row=>row[0]));
 assert(new Set(orbit.map(JSON.stringify)).size===5,"orbit");
 const f=(a,b)=>[b,a+b], rev=(a,b)=>[b-a,a], inv=(a,b)=>b*b-a*b-a*a;
 let p=[2n,3n],r=[];for(let i=0;i<13;i++){let [a,b]=p;r.push({n:i+1,pair:p.map(String),invariant:String(inv(a,b)),ratio:Number(b)/Number(a)});const q=f(a,b);assert(eq(rev(...q).map(String),p.map(String))&&inv(...q)===-inv(a,b),"invariance");p=q}
 // Pure field algebra -> five roots, exact check. z=(phi/2)+i*sqrt(1-phi²/4), choose clockwise/anticlockwise.
 // M eigenvalues solve z²−phi z+1=0. z order 10; z² order 5.
 const det=add(mul(M[0][0],M[1][1]),neg(mul(M[0][1],M[1][0])));
 assert(eq(det,one),"det");
 return {basis:"a+b*phi; phi^2=phi+1; the matrix construction M is an additional explicit choice, not implied geometry",chain:r,matrix:M,powers,order:10,squaredOrder:5,invariantFormTwice:Q,orbitFrom10:orbit,checks:{characteristicEquation:true,halfTurn:true,return:true,uniqueOrder:true,invariantForm:true,fiveDistinctVertices:true,determinant:true,pairInverseAndCassini:true}};
}
console.log(JSON.stringify(weiter23(),null,2));
