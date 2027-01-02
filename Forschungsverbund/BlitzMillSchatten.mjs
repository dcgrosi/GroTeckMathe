// GT-MILO-MILL-SCHATTEN-09: begrenzte Modellgegenprobe
const pruefe=(h)=>{if(!h)throw Error("Abweichung")};
let m01=0,m02=0,m05=0;
for(let j=0;j<5;j++){
 const m=9*3**j,L=24*3**j;
 let a=2,b=3;
 for(let k=1;k<=L/2;k++){
  pruefe((a===b)===(k%(6*3**j)===0));
  for(let w of [a,b]){
   const kandidaten=[a,b].map((x,i)=>({x,i})).filter(x=>x.x===w);
   pruefe(kandidaten.length===(a===b?2:1));m01++;
  }
  [a,b]=[(a+b)%m,(a+2*b)%m];
 }
 pruefe(a===2&&b===3);
}
for(let n=1;n<=9;n++)for(let q=1;q<=9;q++){
 const K=x=>(2*x-10)**2;
 pruefe((K(n)===K(q))===(n===q||n+q===10));m02++;
}
for(let N=0;N<=100;N++)for(let p=0;p<2;p++){
 const r=Array.from({length:N+1},(_,i)=>i).filter(i=>i%2===p);
 pruefe(r.length===Math.max(0,Math.floor((N-p)/2)+1));
 for(let i=0;i<r.length;i++){pruefe(r[i]===2*i+p);m05++;}
}
console.log({m01,m02,m05});

let m03=0,m04=0,m06=0;
for(let u=-10;u<=10;u++)for(let d=-10;d<=10;d++){
 pruefe(u*0+0*d===0);m03++;
}
for(let m=0;m<=12;m++)for(let n=0;n<=12;n++)for(let k=0;k<=m+n;k++){
 const a=[];for(let i=0;i<=m;i++)if(k-i>=0&&k-i<=n)a.push(i);
 pruefe(a.length===Math.min(m,k)-Math.max(0,k-n)+1);
 m04++;
}
for(let b=1;b<=10000;b++){
 const n=BigInt(b+3);
 pruefe(n*n>BigInt(b));m06++;
}
console.log({m03,m04,m06});
