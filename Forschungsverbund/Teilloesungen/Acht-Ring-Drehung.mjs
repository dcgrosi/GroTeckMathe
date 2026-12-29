function ringAcht(){
 const ok=(v,m)=>{if(!v)throw Error(m)};
 // Exact Z[φ], φ²=φ+1.
 const z=[0,0],one=[1,0],p=[0,1];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]+a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1]];
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),key=JSON.stringify;
 const R=([x,y])=>[y,add(mul(p,y),neg(x))];
 const F=([x,y])=>[y,mul(y,add(add(x,x),neg(mul(p,y))))];
 let v=[one,z],states=[],vis=[],groups=new Map();
 for(let k=0;k<10;k++){const a=F(v);states.push(v);vis.push({k,pair:v,picture:a});const K=key(a);if(!groups.has(K))groups.set(K,[]);groups.get(K).push(k);v=R(v)}
 ok(eq(v,states[0]),"orbit");const crossings=[...groups.entries()].filter(x=>x[1].length>1).map(([p,k])=>({picture:JSON.parse(p),visits:k}));
 ok(crossings.length===1&&eq(crossings[0].visits,[0,5])&&eq(crossings[0].picture,[z,z]),"eight");
 const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
 const D=x=>Number((x-1n)%9n+1n);
 const rings=[0n,1n,2n,3n,4n].map(j=>{const L=24n*3n**j,C=L*10n/gcd(L,10n);ok(C===5n*L,"period");return {j:Number(j),L:String(L),gcd:String(gcd(L,10n)),joint:String(C),digit:D(C),bothHalfTurnPossible:(L/2n)%2n===1n}});
 ok(rings.every(r=>!r.bothHalfTurnPossible),"half-turn parity");
 const normal=48n*10n/gcd(48n,10n);
 ok(normal===240n,"48 joint period");
 // Helix condition: sample integer radius 68, difference at equal level 2r; analytic proof in report.
 return {eight:{points:vis,distinctStates:new Set(states.map(key)).size,distinctProjected:groups.size,crossings},phase:{rings,original48AndNew10:String(normal),proof:"gcd(24*3^j,10)=2; simultaneous half-turn impossible by parity"},helix:{givenRadius:68,sameStepDistance:136,sameStepMeet:false,nonzeroAxialPitchDisjoint:true,zeroPitchCoincidesAsCircle:true,scope:"straight-axis constructed geometry only"}};
}
console.log(JSON.stringify(ringAcht(),null,2));
