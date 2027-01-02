// GT-BLITZ-ABSCHLUSS-0201-1307. Exact finite enumeration, no external dependencies.
const L=14,N=2*L,ALL=(1<<N)-1,base=new Int8Array(N),P=new Int8Array(N),hist=new Map(),best={order:0};
const gcd=(a,b)=>{while(b){let t=a%b;a=b;b=t}return a},lcm=(a,b)=>a/gcd(a,b)*b;
for(let i=0;i<L;i++){base[i]=(i+1)%L;base[L+i]=L+(i+L-1)%L}P.set(base);let total=0;
function evaluate(){let todo=ALL,order=1;while(todo){let start=31-Math.clz32(todo&-todo),j=start,len=0;do{todo&=~(1<<j);j=P[j];len++;}while(j!==start);order=lcm(order,len);}total++;hist.set(order,(hist.get(order)||0)+1);if(order>best.order){let todo2=ALL,ls=[];while(todo2){let z=31-Math.clz32(todo2&-todo2),j=z,len=0;do{todo2&=~(1<<j);j=P[j];len++}while(j!==z);ls.push(len)}best.order=order;best.lengths=ls.sort((a,b)=>a-b);best.P=Array.from(P)}}
function match(mask){if(!mask){evaluate();return;}let i=31-Math.clz32(mask&-mask),rest=mask&~(1<<i);
match(rest);
P[i]=base[L+i];P[L+i]=base[i];match(rest);P[i]=base[i];P[L+i]=base[L+i];
for(let rr=rest;rr;rr&=rr-1){let j=31-Math.clz32(rr&-rr);
P[i]=base[L+j];P[L+j]=base[i];P[j]=base[L+i];P[L+i]=base[j];match(rest&~(1<<j));P[i]=base[i];P[L+j]=base[L+j];P[j]=base[j];P[L+i]=base[L+i];}}
match((1<<L)-1);
const c=[1,2];for(let n=2;n<=L;n++)c.push(2*c[n-1]+(n-1)*c[n-2]);
if(total!==c[L]||best.order!==168||hist.get(168)!==1131088||hist.size!==35)throw Error('count or max');
// Independent maximum over integer partitions with the odd-length pairing condition.
let maximum=0,allPartitions=0,admissiblePartitions=0,parts=[];
function partition(rem,min,arr){if(!rem){allPartitions++;let c=new Map();for(let x of arr)if(x%2)c.set(x,(c.get(x)||0)+1);if([...c.values()].some(x=>x%2))return;admissiblePartitions++;let v=arr.reduce(lcm,1);if(v>maximum){maximum=v;parts=[arr.slice()]}else if(v===maximum)parts.push(arr.slice());return}for(let a=min;a<=rem;a++)partition(rem-a,a,[...arr,a]);}
partition(28,1,[]);if(maximum!==168||allPartitions!==3718||admissiblePartitions!==1040)throw Error('partition bound');
console.log(JSON.stringify({total,expected:c[L],orderCount:hist.size,best,hist:[...hist].sort((a,b)=>a[0]-b[0]),bound:{maximum,allPartitions,admissiblePartitions,parts}},null,2));
