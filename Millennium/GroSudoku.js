// 27.12.2026	GroSudoku Prüflauf	Navi (ChatGPT)	GroTeckMathe	GroSudoku
// Testanwendung der GroFormel; bekannte Schnittmengen- und AllDifferent-Verfahren.
// Beispielquelle: Moon/Gunther (2006), https://www.di.ens.fr/~fbach/courses/fall2011/sudoku.pdf, PDF-Seite 2.
// Keine Lean-Beweise oder allgemeine Laufzeitaussage.
"use strict";
function pruefeSudoku(zeilen) {
  const z = zeilen.map(s => [...s].map(Number));
  const zahlen = [1,2,3,4,5,6,7,8,9];
  const kopie = b => b.map(r => r.slice());
  const ausgabe = b => b.map(r => r.join(""));
  const feld = (r,c) => 9*r+c;
  const block = (r,c) => 3*Math.floor(r/3)+Math.floor(c/3);
  const gruppen = [];
  for (let i=0;i<9;i++) {
    gruppen.push(Array.from({length:9},(_,j)=>feld(i,j)));
    gruppen.push(Array.from({length:9},(_,j)=>feld(j,i)));
    gruppen.push(Array.from({length:9},(_,j)=>feld(3*Math.floor(i/3)+Math.floor(j/3),3*(i%3)+j%3)));
  }
  const wert=(b,i)=>b[Math.floor(i/9)][i%9];
  const regel = b => gruppen.every(g=>{
    const a=g.map(i=>wert(b,i)).filter(Boolean);
    return new Set(a).size===a.length;
  });
  const voll = b => regel(b)&&b.every((r,i)=>r.every((v,j)=>v>0&&(!z[i][j]||z[i][j]===v)));
  const F=(a,b)=>a.filter(v=>b.includes(v));
  function kandidaten(b,r,c) {
    const A=zahlen.filter(x=>!b[r].includes(x));
    const B=zahlen.filter(x=>!b.some(row=>row[c]===x));
    const D=zahlen.filter(x=>!gruppen[3*block(r,c)+2].some(i=>wert(b,i)===x));
    return F(F(A,B),D);
  }
  const b=kopie(z), schritte=[];let pruefungen=0;
  function lauf(beide) {
    while(true) {
      if(!regel(b))return "Widerspruch";
      let l=[];
      for(let r=0;r<9;r++)for(let c=0;c<9;c++)if(!b[r][c]){
        l.push({r,c,k:kandidaten(b,r,c)});pruefungen++;
      }
      if(!l.length)return "gelöst";
      if(l.some(p=>!p.k.length))return "Widerspruch";
      let p=l.find(p=>p.k.length===1),art="Feld";
      if(!p&&beide){
        suche:for(const g of gruppen)for(const v of zahlen){
          if(g.some(i=>wert(b,i)===v))continue;
          const a=l.filter(p=>g.includes(feld(p.r,p.c))&&p.k.includes(v));
          if(!a.length)return "Widerspruch";
          if(a.length===1){p={...a[0],k:[v]};art="Gruppe";break suche;}
        }
      }
      if(!p)return "offen";
      b[p.r][p.c]=p.k[0];
      schritte.push({reihe:p.r+1,spalte:p.c+1,wert:p.k[0],art});
    }
  }
  const frei=z.flat().filter(x=>!x).length;
  const status1=lauf(false), s1=schritte.length,p1=pruefungen;
  const status2=status1==="offen"?lauf(true):status1,s2=schritte.length-s1,p2=pruefungen-p1;
  const zwischenstand=ausgabe(b);
  // Gruppenprüfung: eine Kandidatenkante ist nur zulässig, wenn eine vollständige
  // paarweise verschiedene Zuordnung innerhalb der betreffenden Gruppe existiert.
  const d=Array.from({length:81},(_,i)=>new Set(wert(b,i)?[wert(b,i)]:kandidaten(b,Math.floor(i/9),i%9)));
  function traegt(g,i,v){
    const m=new Map([[v,i]]);
    function erweitere(j,besucht){
      for(const q of d[j]){
        if(q===v||besucht.has(q))continue;
        besucht.add(q);
        if(!m.has(q)||erweitere(m.get(q),besucht)){m.set(q,j);return true;}
      }
      return false;
    }
    for(const j of g)if(j!==i&&!erweitere(j,new Set()))return false;
    return true;
  }
  let runden=0, zuordnungen=0, entfernt=0, geaendert=true, widerspruch=!regel(b)||d.some(s=>!s.size);
  const festVor=d.filter(s=>s.size===1).length;
  while(geaendert&&!widerspruch){
    runden++;geaendert=false;
    for(const g of gruppen){
      for(const i of g){
        for(const v of [...d[i]]){
          zuordnungen++;
          if(!traegt(g,i,v)){d[i].delete(v);entfernt++;geaendert=true;if(!d[i].size){widerspruch=true;break;}}
        }
        if(widerspruch)break;
      }
      if(widerspruch)break;
    }
  }
  const loesung=Array.from({length:9},(_,r)=>Array.from({length:9},(_,c)=>d[feld(r,c)].size===1?[...d[feld(r,c)]][0]:0));
  const festNach=d.filter(s=>s.size===1).length;
  // Getrennte vollständige Vergleichssuche mit Bitmasken, maximal zwei Lösungen.
  const a=kopie(z), rr=Array(9).fill(0),cc=Array(9).fill(0),bb=Array(9).fill(0);
  let anzahl=0,knoten=0,erste=null,grenze=false;
  for(let r=0;r<9;r++)for(let c=0;c<9;c++)if(a[r][c]){const k=1<<(a[r][c]-1);rr[r]|=k;cc[c]|=k;bb[block(r,c)]|=k;}
  function referenz(){
    if(anzahl>=2||grenze)return;
    if(++knoten>2000000){grenze=true;return;}
    let p=null;
    for(let r=0;r<9;r++)for(let c=0;c<9;c++)if(!a[r][c]){
      let m=511&~(rr[r]|cc[c]|bb[block(r,c)]);
      if(!m)return;
      const n=m.toString(2).replaceAll("0","").length;
      if(!p||n<p.n)p={r,c,m,n};
    }
    if(!p){anzahl++;if(!erste)erste=kopie(a);return;}
    let {r,c,m}=p;const idx=block(r,c);
    while(m){
      const k=m&-m;m^=k;a[r][c]=Math.log2(k)+1;rr[r]|=k;cc[c]|=k;bb[idx]|=k;
      referenz();rr[r]^=k;cc[c]^=k;bb[idx]^=k;a[r][c]=0;
      if(anzahl>=2||grenze)return;
    }
  }
  if(regel(z))referenz();
  return {vorgaben:81-frei,offen:frei,
    phase1:{status:status1,eintraege:s1,kandidatenpruefungen:p1},
    phase2:{status:status2,eintraege:s2,kandidatenpruefungen:p2,zwischenstand,schritte},
    phase3:{runden,zuordnungen,entfernt,eintraege:festNach-festVor,offen:81-festNach,widerspruch,loesung:ausgabe(loesung),gueltig:voll(loesung)},
    referenz:{anzahlBisZwei:anzahl,knoten,grenze,loesung:erste?ausgabe(erste):null,gueltig:erste?voll(erste):false},
    identisch:erste!==null&&ausgabe(loesung).join("")===ausgabe(erste).join("")};
}
const original = ["000409670","000076900","000000003","000001740","640000018","021600000","100000000","004320000","062904000"];
function haupt(){
 const e=pruefeSudoku(original);
 if(e.vorgaben!==26||e.phase1.eintraege!==0||e.phase2.eintraege!==10||e.phase3.eintraege!==45||e.phase3.offen!==0||!e.phase3.gueltig||e.referenz.anzahlBisZwei!==1||e.referenz.grenze||!e.referenz.gueltig||!e.identisch)throw new Error("Originalprobe weicht vom Soll ab.");
 return e;
}
console.log(JSON.stringify(haupt(), null, 2));
// 27.12.2026	Originalprobe 81/81 bestätigt; Allgemeingültigkeit offen	Navi (ChatGPT)	GroTeckMathe	GroSudoku
