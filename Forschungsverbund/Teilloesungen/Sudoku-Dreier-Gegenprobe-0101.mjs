// GT-SUDOKU-DREIER-0101 · Dennis Christian Großer / Navi (KI-Unterstützung)
// Reproduktion: node Sudoku-Dreier-Gegenprobe-0101.mjs /pfad/zur/originalen/GroSudoku.js
// Original: dcgrosi/GroTeckMathe commit 35952427a7b86874864812785838e5349aa713a4, Millennium/GroSudoku.js
// Bestehende Originalfunktion unverändert als Testbasis. Neu: separater Generator, Exact-Cover-Gegenprobe, dokumentierter Hypothesenanschluss als Testfassung.
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
const originalBytes=readFileSync(process.argv[2]);
const blob=createHash("sha1").update("blob "+originalBytes.length+"\0").update(originalBytes).digest("hex");
if(blob!=="c8bf2f180cf2c7a51a7972ff0016d6207b9885dd")throw Error("Falscher Originalquellstand: "+blob);
const original=new Function("console",originalBytes.toString("utf8")+"\nreturn {pruefeSudoku,original,haupt};")({log:()=>{}});
function experiment(pruefeSudoku){
 let seed=202701012249>>>0; const seed0=seed;const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}; const shuffle=a=>{a=[...a];for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
 const digits=[1,2,3,4,5,6,7,8,9], cells=Array.from({length:81},(_,i)=>i), row=i=>i/9|0,col=i=>i%9,box=i=>3*(row(i)/3|0)+(col(i)/3|0);
 const groups=[];for(let i=0;i<9;i++){groups.push(cells.filter(j=>row(j)===i),cells.filter(j=>col(j)===i),cells.filter(j=>box(j)===i));}
 const peers=cells.map(i=>cells.filter(j=>i!==j&&(row(i)===row(j)||col(i)===col(j)||box(i)===box(j))));
 const lines=a=>Array.from({length:9},(_,i)=>a.slice(i*9,i*9+9).join(""));
 const status=a=>groups.every(g=>{const b=g.map(i=>a[i]).filter(Boolean);return b.length===new Set(b).size;});
 const valid=(a,p)=>a.every((v,i)=>digits.includes(v)&&(!p[i]||v===p[i]))&&status(a);
 function count(input,max=2,random=false){
  const a=[...input],rs=Array(9).fill(0),cs=Array(9).fill(0),bs=Array(9).fill(0);let n=0,first=null,nodes=0,limit=false;for(const i of cells){const v=a[i];if(!v)continue;const b=1<<(v-1),r=row(i),c=col(i),k=box(i);if((rs[r]|cs[c]|bs[k])&b)return {n:0,first:null,nodes};rs[r]|=b;cs[c]|=b;bs[k]|=b;}
  function dfs(){if(n>=max||limit)return;if(++nodes>1e6){limit=true;return;}let i=-1,mask=0,best=10;for(const j of cells)if(!a[j]){const m=511&~(rs[row(j)]|cs[col(j)]|bs[box(j)]);let t=m,k=0;while(t){t&=t-1;k++}if(!k)return;if(k<best){best=k;i=j;mask=m;if(k===1)break;}}if(i<0){n++;if(!first)first=[...a];return;}let vs=digits.filter(v=>mask&(1<<(v-1)));if(random)vs=shuffle(vs);for(const v of vs){const bit=1<<(v-1),r=row(i),c=col(i),k=box(i);a[i]=v;rs[r]|=bit;cs[c]|=bit;bs[k]|=bit;dfs();a[i]=0;rs[r]^=bit;cs[c]^=bit;bs[k]^=bit;if(n>=max||limit)return;}}
  dfs();return {n,first,nodes,limit};
 }
 // second, structurally different exact-cover checker: four constraints per candidate row.
 function exactCover(p,cap=2){const map=new Map(),rows=[];for(let i=0;i<324;i++)map.set(i,new Set());for(let i=0;i<81;i++)for(let v=1;v<=9;v++)if(p[i]===0||p[i]===v){let r=rows.length;const cs=[i,81+9*row(i)+v-1,162+9*col(i)+v-1,243+9*box(i)+v-1];rows.push({i,v,cs});for(const c of cs)map.get(c).add(r);}
 let n=0,first=null,nodes=0,limit=false;const chosen=[];function dfs(){if(n>=cap||limit)return;if(++nodes>2e6){limit=true;return;}if(!map.size){n++;if(!first){first=Array(81).fill(0);for(const r of chosen){first[rows[r].i]=rows[r].v;}}return;}let best=null;for(const [c,s] of map)if(best===null||s.size<map.get(best).size){best=c;if(!s.size)return;}const choices=[...map.get(best)];for(const rid of choices){const removed=[];chosen.push(rid);for(const c of rows[rid].cs){const set=map.get(c);if(!set)throw Error("cover missing");for(const rr of set)for(const d of rows[rr].cs)if(d!==c&&map.has(d)&&map.get(d).has(rr)){map.get(d).delete(rr);removed.push([d,rr]);}map.delete(c);removed.push([c,set]);}dfs();for(let j=removed.length-1;j>=0;j--){const [c,v]=removed[j];if(v instanceof Set)map.set(c,v);else map.get(c).add(v);}chosen.pop();if(n>=cap||limit)return;}}
 dfs();return {n,first,nodes,limit};}
 const puzzles=[];const seen=new Set(),sols=new Set();let tries=0,clueDist={};for(const goal of [24,28,32]){let got=0;while(got<20){if(++tries>300)throw Error("generator exhaustion");let f=count(Array(81).fill(0),1,true).first;if(!f)continue;let p=[...f];let cnt=81;for(const i of shuffle(cells)){let v=p[i];p[i]=0;const r=count(p);if(r.limit||r.n!==1)p[i]=v;else cnt--;if(cnt===goal)break;}if(cnt!==goal||seen.has(p.join(""))||sols.has(f.join("")))continue;seen.add(p.join(""));sols.add(f.join(""));puzzles.push({kind:"unique",clues:cnt,p,f});clueDist[cnt]=(clueDist[cnt]||0)+1;got++;}}
 for(let k=0;k<20;k++){let base=puzzles[k].p.slice(),p=[...base];for(const i of shuffle(cells.filter(i=>p[i]))){p[i]=0;let r=count(p);if(r.n===2&&!r.limit){if(seen.has(p.join("")))throw Error("duplicate");seen.add(p.join(""));puzzles.push({kind:"multi",p});break;}}}
 for(let k=0;k<10;k++){const p=[...puzzles[k].p],i=cells.find(i=>p[i]);const j=peers[i].find(j=>!p[j]);p[j]=p[i];puzzles.push({kind:"conflict",p});}
 for(let k=10;k<20;k++){const {p:base,f}=puzzles[k];let found=false;for(const i of shuffle(cells.filter(i=>!base[i]))){for(const v of digits){if(v===f[i]||peers[i].some(j=>base[j]===v))continue;const p=[...base];p[i]=v;if(status(p)&&count(p).n===0){puzzles.push({kind:"unsat",p});found=true;break;}}if(found)break;}if(!found)throw Error("no latent contradiction");}
 const results=[];for(const {kind,p,f,clues} of puzzles){let ref=exactCover(p),g=pruefeSudoku(lines(p));let expectation=kind==="unique"?1:kind==="multi"?2:0;if(ref.n!==expectation||ref.limit)throw Error("independent classification mismatch");if(f&&ref.first.join("")!==f.join(""))throw Error("unique source mismatch");if(g.referenz.anzahlBisZwei!==expectation||g.referenz.grenze)throw Error("old independent mismatch");let complete=g.phase3.gueltig&&g.identisch&&ref.n===1;let wronglyComplete=g.phase3.gueltig&&ref.n!==1; if(wronglyComplete)throw Error("invalid unique output");results.push({kind,p:lines(p),clues:p.filter(Boolean).length,reference:ref.n,solution:ref.first?lines(ref.first):null,oldComplete:complete,oldOpen:g.phase3.offen,oldConflict:g.phase3.widerspruch,oldPartial:g.phase3.loesung,oldMatching:g.phase3.zuordnungen,exactNodes:ref.nodes});}
 return {seed:seed0,tries,clueDist,results};
}
function hypothesisSolver(zeilen,budget=24){
 const n=81, digits=[1,2,3,4,5,6,7,8,9], idx=[...Array(n).keys()], R=i=>i/9|0,C=i=>i%9,B=i=>3*(R(i)/3|0)+(C(i)/3|0);const gs=[];for(let i=0;i<9;i++)gs.push(idx.filter(j=>R(j)===i),idx.filter(j=>C(j)===i),idx.filter(j=>B(j)===i));
 const groupPairs=[];for(let a=0;a<27;a++)for(let b=0;b<27;b++)if(a!==b){const cross=gs[a].filter(i=>gs[b].includes(i));if(cross.length>1&&cross.length<9)groupPairs.push([a,b,new Set(cross)]);}
 const p=zeilen.join("").split("").map(Number), start=p.map(v=>new Set(v?[v]:digits));
 let tests=0,matching=0,removed=0,locked=0,contradictions=0,realRem=0;
 function prop(d,real){let change=true;while(change){change=false;if(d.some(s=>!s.size))return false;
 // Every candidate must be part of a full distinct assignment in each of its groups.
 function supports(g,i,v){let m=new Map([[v,i]]);function extend(j,seen){for(const x of d[j]){if(x===v||seen.has(x))continue;seen.add(x);if(!m.has(x)||extend(m.get(x),seen)){m.set(x,j);return true;}}return false;}for(const j of g)if(j!==i&&!extend(j,new Set()))return false;return true;}
 for(const g of gs)for(const i of g)for(const v of [...d[i]]){matching++;if(!supports(g,i,v)){d[i].delete(v);removed++;if(real)realRem++;change=true;if(!d[i].size)return false;}}
 // Locked candidates: the only places for a digit in A are all in its intersection with B.
 for(const [a,b,cross] of groupPairs)for(const v of digits){const aPlaces=gs[a].filter(i=>d[i].has(v));if(!aPlaces.length)return false;if(aPlaces.every(i=>cross.has(i)))for(const i of gs[b])if(!cross.has(i)&&d[i].has(v)){d[i].delete(v);locked++;if(real)realRem++;change=true;if(!d[i].size)return false;}}
 }return true;}
 const cl=d=>d.map(s=>new Set(s)); const valid=()=>p.every((v,i)=>!v||start[i].has(v))&&gs.every(g=>new Set(g.map(i=>[...start[i]][0])).size===9);
 if(!prop(start,true))return {status:"conflict",tests,matching,removed,locked,contradictions,realRem,open:81-start.filter(s=>s.size===1).length};
 let tried=new Set();while(start.some(s=>s.size>1)&&tests<budget){const candidates=idx.filter(i=>start[i].size>1).sort((a,b)=>start[a].size-start[b].size||a-b);let pick=null;
  for(const i of candidates){for(const v of start[i])if(!tried.has(`${i}:${v}`)){pick=[i,v];break;}if(pick)break;}
  if(!pick)break;const [i,v]=pick;tried.add(`${i}:${v}`);tests++;const trial=cl(start);trial[i]=new Set([v]);if(!prop(trial,false)){contradictions++;start[i].delete(v);realRem++;tried=new Set();if(!prop(start,true))return {status:"conflict",tests,matching,removed,locked,contradictions,realRem,open:81-start.filter(s=>s.size===1).length};}}
 const open=81-start.filter(s=>s.size===1).length;const solution=Array.from({length:9},(_,r)=>r*9).map(i=>start.slice(i,i+9).map(x=>x.size===1?[...x][0]:0).join(""));
 return {status:open?"open":valid()?"solved":"invalid",tests,matching,removed,locked,contradictions,realRem,open,solution};
}
const baseline=experiment(original.pruefeSudoku);
const extended=baseline.results.map(x=>{const h=hypothesisSolver(x.p,24);if(h.status==="solved"&&(x.reference!==1||h.solution.join("")!==x.solution.join("")))throw Error("wrong solution");if(h.status==="conflict"&&x.reference>0)throw Error("false contradiction");return {kind:x.kind,clues:x.clues,oldComplete:x.oldComplete,p:x.p,ref:x.reference,expected:x.solution,h};});
console.log(JSON.stringify({baseline,extended},null,2));
