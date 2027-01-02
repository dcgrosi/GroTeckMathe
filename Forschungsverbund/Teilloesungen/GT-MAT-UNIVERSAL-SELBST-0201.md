# GT-MAT-UNIVERSAL-SELBST-0201 – Universalformel im eigenen mathematischen Bestand

02.01.2027 | GroTeckMathe / KiBi Spezial | Forschungsimpuls und Auftrag: Dennis Christian Großer ([ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)); Auswertung, Herleitung, Gegenprobe und Dokumentation mit Navi (ChatGPT).

**Status:** öffentlich freigegebener interner Forschungs- und Rechenbericht. Vorhandene Lean-Sätze, mathematische Herleitung und neue endliche Rechenprüfungen sind getrennt. Klassische Restklassenrechnung, Ziffernsummen und kürzeste Wege werden nicht als eigene Erfindungen beansprucht. Keine externe Begutachtung, keine neue formale Lean-Abnahme, keine Lösung eines Millennium-Problems und keine neue DOI. Der dokumentierte Altbestand bleibt unverändert.

## 1. Ausgangspunkt

Die [Originalformel](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/Millennium/Universalformel.md) C = F(A,B) und die Auswahl der kostenminimalen zulässigen Wege nach Erhaltung, Vollständigkeit, Zulässigkeit, Eindeutigkeit der benötigten Antwort und Sinnhaftigkeit werden am vorhandenen [Forschungsverbund](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/Forschungsverbund/README.md) untersucht. Reihenfolge: Gesucht → gegeben → Formel. Die Kriterien und Kosten müssen für die konkrete Frage festgelegt sein.

Referenz: [Lean-Hauptlauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/53222315732) auf 8e321d54c4ac90d8466d546cf40248b454823fd1, 65 aktive Lean-Dateien. Die 774 aktiven plus 120 zusätzlichen öffentlichen Quell-Deklarationen ergeben 894 sichtbare Deklarationen einschließlich Korrekturfassungen, nicht unabhängige Entdeckungen. Die folgenden Rechenproben erhöhen diese Satzanzahl nicht.

## 2. Kleinste Zusatzinformation im Ringmodell

**Ausgangslage:** feste Ringbahn mit Länge L = 24·3^k, kanonischer nullbasierter Index i ∈ {0,...,L−1}. Bekannt ist r = i mod m für m = 24·3^j, 0 ≤ j ≤ k. Gesucht ist i mod d, d ≥ 1. Es wird ein frei wählbares endliches Zusatzalphabet gesucht, dessen Wert zusammen mit r die Zielantwort eindeutig festlegt, nicht notwendig den ganzen Index.

Schreibe i = r + m q mit 0 ≤ q < L/m = 3^(k−j). Für jede feste Faser r durchläuft i mod d die Reste in Schritten m. Zwei Quotienten q und q' liefern genau dann denselben Zielrest, wenn d | m(q−q'), äquivalent zu d/ggT(m,d) | (q−q'). Die minimale Periode ist daher p = d/ggT(m,d). Die ersten min(3^(k−j),p) Zielreste sind verschieden; es gibt insgesamt genau so viele verschiedene Reste in jeder Faser.

Nach dem bestehenden [GroAlphabetMinimum](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/GroZusatzalphabet.lean) (unter dessen expliziten Enumerations- und Abdeckungsvoraussetzungen) und dem [Antwortkriterium](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/GroModulkette.lean) folgt:

**M(k,j,d) = min(3^(k−j), d/ggT(24·3^j,d)).**

Ein konkreter Zusatzcode ist c = q mod M. Falls M kleiner als p ist, enthält er q vollständig; andernfalls enthält er genau dessen periodischen Zielrest. Der Decoder lautet (r + m c) mod d. Weniger als M Zusatzwerte sind unmöglich, weil eine Faser M unterschiedliche Zielantworten enthält. M=1 bedeutet keine variable Zusatzinformation. Das ist eine mathematische Herleitung im definierten endlichen Indexmodell, keine neue Behauptung über die Perioden beliebiger Fibonacci-Startbahnen oder die Rekonstruktion einer absoluten unendlichen Position. Wenn d die Ringlänge nicht teilt, ist der kanonische Index wesentlich.

Erste Probe j=0: 600 Kombinationen (k=0..5, d=1..100), 873.600 Index-Ziel-Auswertungen samt Decoder-Eindeutigkeit, keine Abweichung. Anschlussprobe alle j=0..k: 2.100 Kombinationen, 4.812.000 Auswertungen, keine Abweichung. Die zweite Probe enthält die erste; die Zahlen werden nicht als unabhängige Prüfmenge addiert. Schriftliche elementare Herleitung, keine neue Lean-Formalisierung der obigen zusammengesetzten Folgerung.

Beispiel L=648: für bekannte Phase modulo 72 und Ziel modulo 216 reichen genau drei Zusatzwerte; für Ziel modulo 648 genau neun, für Parität einer. Die Aufgabe entscheidet über die notwendige Information.

## 3. Bestehende 72er-Anzeige und R-05

[GroInformationserhaltung72](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/GroInformationserhaltung72.lean): Alle 16 Merkmals-Teilmengen von P, Q, Schatten und Bit208 nachgerechnet. P/Q/Schatten 63/72 unterschiedliche Anzeigen, P/Schatten/Bit208 66/72, Q/Schatten/Bit208 72/72. P/Schatten und Q/Schatten je 51/72; maximale Fasergröße zwei (ebenfalls im Skript nachgerechnet). Innerhalb dieser Merkmalsfamilie keine Zweierkombination mit vollständiger Phase. Ein frei wählbares Zusatzbit genügt für beide Ziffernpaare, aber bei der eingeschränkten Form »Bit als Funktion des nächsten Schattenwerts« liefern 512 Masken je P/Q beim P keine und beim Q 16 gültige Regeln. Das sind Wiederbestätigungen vorhandener konkreter Resultate, kein allgemeines Optimum über andere Kodierungen.

[GroSudokuTransfer](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/GroSudokuTransfer.lean): 12 erreichbare Permutationen im festen Acht-Punkte-Modell, Dijkstra mit positiven ganzzahligen Kosten t,s=1..20. 400/400 tatsächliche kürzeste Kosten gleich min(5t,t+2s): 300 Prüfpaare STS günstiger, 90 T^5 günstiger, 10 Gleichstände. Die frühere formale Aussage und ihre Voraussetzungen bleiben maßgeblich; kein allgemeiner Satz über beliebige Generatoren.

## 4. Gegenbeispiel und bereits vorhandener Ersatzweg

In [GroUniversalformel.lean](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/GroUniversalformel.lean) ist qZ(n)=qsF 40 (qsF 40 (qsF 40 n)). Der dortige Satz GroZerlegung verlangt positive Summanden und a+b<10^11. 40.000 Paare a,b=1..200 bestätigen die Zerlegung. Außerhalb dieser Beweisschranke gilt jedoch qZ(10^40)=0 statt 1; mit a=1 und b=10^40−1 ergibt die linke Seite 0, die rechte 1. Dies zeigt eine Begrenzung der Implementierung, keinen Gegenbeweis gegen den bedingten Lean-Satz.

Der im vorhandenen Zettelkasten rückgefundene Baustein steht seit der Notiz vom 11.12.2026 in [GroRingentfaltung.lean](https://github.com/dcgrosi/GroTeckMathe/blob/8e321d54c4ac90d8466d546cf40248b454823fd1/GroRingentfaltung.lean):

- D(x) = (x+8) mod 9 + 1 (Nat, Ausgabe 1..9).
- GroDVertraeglich: D(x+y)=D(D(x)+D(y)), für alle Nat, ohne Ziffernschranke.
- GroDNullZuNeun: D(0)=9; GroDHoechstens und GroDMixed.

Die Ziffernsumme erhält den Rest modulo 9, weil 10 ≡ 1 mod 9. Bei positiven Zahlen bleibt sie positiv und sinkt für n≥10. Daher ist D für positive natürliche Zahlen genau die wiederholte Quersumme. Bei gewöhnlicher Null ist R(0)=0, R(n)=D(n) für n>0. Diese beiden Konventionen dürfen in angeschlossenen Modulen nicht unbesehen ausgetauscht werden. Das Ergebnis D(10^40)=D(10^1000)=1 ist unabhängig von der Anzahl der Ziffern.

Gegenprobe mit vollständiger dezimaler Ziffernsummeniteration: 100.001 natürliche Zahlen 0..100.000, 51 Rand-/Großzahlfälle (Listenwerte einschließlich möglicher Wiederholungen, bis 10^1000), 2.601 Paarfälle für die Zerlegungsidentität in beiden Konventionen: keine Abweichung. Die alte qZ-Definition und alle Originalbeweise bleiben erhalten. Technische Übernahme in Schnittstellen nur nach Prüfung des Nullfalls.

## 5. Reproduktion

Der folgende JavaScript-Block wurde unverändert in einer V8-Laufzeit ausgeführt. Er benötigt keine externen Bibliotheken oder Netzverbindung. Als Text im Bericht ist er ein isolierter Rechennachweis, kein neues aktives Modul. Bei einer Abweichung wird eine Exception ausgelöst.

```javascript
// Knappe Reproduktion; Node.js oder JavaScript-Laufzeit, ohne Bibliotheken.
const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
const mod=(a,m)=>((a%m)+m)%m;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const counts={};
// Ring-Faser und konstruktiver Decoder.
function ringProbe(allBases){
  let combinations=0,evaluations=0;
  for(let k=0;k<=5;k++){
    const L=24*3**k;
    for(let j=0;j<=(allBases?k:0);j++){
      const m=24*3**j,t=L/m;
      for(let d=1;d<=100;d++){
        const M=Math.min(t,d/gcd(m,d));
        const values=Array.from({length:m},()=>new Set());
        const decoder=new Map();
        for(let i=0;i<L;i++){
          const r=i%m,q=Math.floor(i/m),z=i%d,key=r+','+q%M;
          values[r].add(z);
          assert(!decoder.has(key)||decoder.get(key)===z,'Decoder');
          decoder.set(key,z); evaluations++;
        }
        assert(Math.max(...values.map(s=>s.size))===M,'Fasergroesse');
        combinations++;
      }
    }
  }
  return {combinations,evaluations};
}
counts.ring24=ringProbe(false);
counts.allBaseScales=ringProbe(true);
// 72er-Schatten: Definitionen aus GroInformationserhaltung72.
const f=[0,1];for(let i=2;i<=76;i++)f.push((f[i-1]+f[i-2])%9);
const D9=x=>mod(x-1,9)+1;
const S=n=>D9(f[n+2]-1),P=n=>D9(Math.floor((n+1)/2)+(n%2?1:2)),Q=n=>D9((n%2?1:2)-Math.floor((n+1)/2));
const bit=(m,n)=>(m>>(S(n+1)-1))&1;
const rows=Array.from({length:72},(_,i)=>[P(i+1),Q(i+1),S(i+1),bit(208,i+1)]);
const sizes=Array.from({length:16},(_,m)=>new Set(rows.map(a=>a.filter((_,i)=>m>>i&1).join(','))).size);
const maxFiber=mask=>{
  const groups=new Map();
  for(const a of rows){const key=a.filter((_,i)=>mask>>i&1).join(','); groups.set(key,(groups.get(key)||0)+1);}
  return Math.max(...groups.values());
};
assert(maxFiber(5)===2&&maxFiber(6)===2&&maxFiber(7)===2,'Fasergroesse 72');
const rules=[[],[]];for(let mask=0;mask<512;mask++)for(let v=0;v<2;v++){
  if(new Set(rows.map((a,i)=>[a[v],a[2],bit(mask,i+1)].join(','))).size===72)rules[v].push(mask);
}
assert(sizes[7]===63&&sizes[13]===66&&sizes[14]===72&&sizes[5]===51&&sizes[6]===51,'72er');
assert(rules[0].length===0&&rules[1].join(',')==='113,117,121,125,208,212,216,220,291,295,299,303,386,390,394,398','Masken');
assert(sizes.every((x,i)=>i===14||i===15?x===72:x<72),'Minimale Auswahl');
counts.shadow={sizes,rules,maxFiberPS:maxFiber(5),maxFiberQS:maxFiber(6),maxFiberPQS:maxFiber(7)};
// R-05: alle erreichbaren Permutationen, Dijkstra mit positiven Kosten.
const T=[6,7,5,0,1,2,3,4],R=[7,6,5,4,3,2,1,0],Ti=[3,4,5,6,7,2,0,1],id=[0,1,2,3,4,5,6,7];
const key=a=>a.join(''),step=(a,b)=>a.map(x=>b[x]),nodes=new Map([[key(id),id]]);
for(const a of nodes.values())for(const b of [T,R]){const c=step(a,b);nodes.set(key(c),c);}
assert(nodes.size===12,'Permutationen');
let cases=0,sts=0,t5=0,ties=0;
for(let t=1;t<=20;t++)for(let s=1;s<=20;s++){
  const dist=new Map([...nodes.keys()].map(k=>[k,Infinity])),open=new Set(nodes.keys());
  dist.set(key(id),0);
  while(open.size){
    const cur=[...open].reduce((a,b)=>dist.get(a)<=dist.get(b)?a:b);open.delete(cur);
    for(const [op,cost] of [[T,t],[R,s]]){
      const to=key(step(nodes.get(cur),op)),dd=dist.get(cur)+cost;
      if(dd<dist.get(to))dist.set(to,dd);
    }
  }
  assert(dist.get(key(Ti))===Math.min(5*t,t+2*s),'R05');
  cases++;if(5*t<t+2*s)t5++;else if(5*t>t+2*s)sts++;else ties++;
}
counts.R05={cases,sts,t5,ties};
// Alter qsF/qZ-Weg, vorhandener D-Weg, unabhaengige Ziffernsumme.
const qs=(k,n)=>{let r=0n;for(let i=0;i<k&&n>0n;i++){r+=n%10n;n/=10n;}return r;};
const qz=n=>qs(40,qs(40,qs(40,n)));
const D=n=>(n+8n)%9n+1n, ordinary=n=>n===0n?0n:D(n);
function direct(n){while(n>=10n)n=[...String(n)].reduce((a,b)=>a+BigInt(b),0n);return n;}
let old=0;for(let a=1n;a<=200n;a++)for(let b=1n;b<=200n;b++){assert(qz(a+b)===qz(qz(a)+qz(b)),'alt');old++;}
const big=10n**40n;
assert(qz(big)===0n&&D(big)===1n&&qz(qz(1n)+qz(big-1n))===1n,'Negativkontrolle');
let small=0;for(let n=0n;n<=100000n;n++){assert(ordinary(n)===direct(n),'klein');small++;}
const values=[0n,1n,8n,9n,10n,17n,26n];
for(const j of [1,2,11,39,40,41,72,100,216,648,1000])for(const a of [-1n,0n,1n,8n])values.push(10n**BigInt(j)+a);
for(const n of values)assert(ordinary(n)===direct(n)&&(n===0n||D(n)===direct(n)),'gross');
let pairs=0;for(const a of values)for(const b of values){
  assert(D(a+b)===D(D(a)+D(b))&&ordinary(a+b)===ordinary(ordinary(a)+ordinary(b)),'Zerlegung');pairs++;
}
counts.decimal={old,small,big:values.length,pairs,D0:String(D(0n)),ordinary0:String(ordinary(0n)),D10pow40:String(D(big)),D10pow1000:String(D(10n**1000n))};
console.log(JSON.stringify(counts,null,2));
```

Beobachtete Ausgabe:

```json
{
  "ring24": {
    "combinations": 600,
    "evaluations": 873600
  },
  "allBaseScales": {
    "combinations": 2100,
    "evaluations": 4812000
  },
  "shadow": {
    "sizes": [
      1,
      9,
      9,
      18,
      9,
      51,
      51,
      63,
      2,
      18,
      18,
      33,
      14,
      66,
      72,
      72
    ],
    "rules": [
      [],
      [
        113,
        117,
        121,
        125,
        208,
        212,
        216,
        220,
        291,
        295,
        299,
        303,
        386,
        390,
        394,
        398
      ]
    ],
    "maxFiberPS": 2,
    "maxFiberQS": 2,
    "maxFiberPQS": 2
  },
  "R05": {
    "cases": 400,
    "sts": 300,
    "t5": 90,
    "ties": 10
  },
  "decimal": {
    "old": 40000,
    "small": 100001,
    "big": 51,
    "pairs": 2601,
    "D0": "9",
    "ordinary0": "0",
    "D10pow40": "1",
    "D10pow1000": "1"
  }
}
```

## 6. Rückweg und Grenzen

- [Forschungsregister](../../Forschungsregister.md), [Forschungsverbund](../README.md), [27 Mathekarten](Gesamtregister.md).
- Bestehende Quellen und klassische mathematische Methoden sind ausdrücklich unterschieden vom eigenen GroTeck-Forschungsrahmen, seinen konkreten Modellentscheidungen und den KI-gestützten Gegenprüfungen.
- Kein neuer Lean-Lauf in diesem Bericht; die historischen formalen Nachweise bleiben am fixierten Quellstand.
- Nächste fachliche Aufgabe: Schnittstellen von qZ und D auf tatsächliche Nutzungen und Nullkonvention prüfen, bevor Code geändert wird. Unabhängige fachliche Prüfung der Ring-Faser-Folgerung bleibt offen.
- Dokumentation: CC BY 4.0 nach GroTeck-Forschungskonvention; Codeblock unter dem bestehenden [MIT-Lizenztext](../../LICENSE). Keine Änderung der Repository-Lizenz.

## 7. Anschlussprüfung: erster Fehler der historischen qZ-Implementierung

Nicht nur die 40-Ziffern-Grenze ist relevant. Die drei fest ausgeführten Ziffernsummen können bereits vorher zu wenig sein. Der **kleinste positive Fehlerfall** ist N = 2·10^22−1 = 19999999999999999999999 (eine 1 gefolgt von 22 Neunen). Für N liefert der alte Weg 199 → 19 → 10, während die reduzierte Quersumme 1 beträgt. Die vorhandene D-Funktion liefert 1.

Begründung der Minimalität: Jede positive natürliche Zahl kleiner als N besitzt höchstens 22 Dezimalziffern (Ziffernsumme höchstens 198), oder 23 Dezimalziffern mit führender 1 und mindestens einer der 22 nachfolgenden Ziffern kleiner als 9 (ebenfalls höchstens 198). Die erste qsF-40-Stufe ist in diesem Bereich die vollständige Ziffernsumme, positiv und höchstens 198. Jede positive Zahl bis 198 hat Ziffernsumme höchstens 18; eine positive Zahl bis 18 hat Ziffernsumme höchstens 9. Also endet qZ für alle 0<n<N nach drei Stufen auf der eindeutigen positiven modulo-9-Reduktion. Bei N ist die konkrete Folge 199 → 19 → 10 erstmals außerhalb 1..9. Dies ist ein elementarer schriftlicher Nachweis der minimalen Fehlerstelle, noch kein formaler Lean-Satz. Der bisher bewiesene Bereich n<10^11 bleibt gültig.

Zusätzlicher Rechencheck (Node/V8; der Code enthält beide historischen und vorhandenen Wege):

```javascript
const qs=(k,n)=>{let r=0n;for(let i=0;i<k&&n>0n;i++){r+=n%10n;n/=10n;}return r;};
const qz=n=>qs(40,qs(40,qs(40,n)));
const D=n=>(n+8n)%9n+1n;
const N=2n*10n**22n-1n;
for(let v=1n;v<199n;v++)if(qs(40,qs(40,v))>9n)throw Error('Schranke');
if(qz(N-1n)!==D(N-1n)||qz(N)!==10n||D(N)!==1n||qz(N+1n)!==D(N+1n))throw Error('Randprobe');
console.log([N-1n,N,N+1n].map(n=>[n,qz(n),D(n)].map(String)));
```

Schnittstellen-Sichtung des unveränderten aktiven Lean-Bestands (65 Dateien, Textsuche nach qZ/qsF und qualifizierten Satzreferenzen): GroUniversalformel.lean und GroAllesPro.lean enthalten beide die begrenzte Definition; GroRaetselVerbund.lean verwendet den alten qZ-Weg in den beiden Verlust-/Hinreichendheitsbeweisen; GroAxiomenKontrolle.lean verweist auf die betroffenen Sätze für Axiomabfragen. Ein reiner Namensscan beweist keine vollständige Abhängigkeitsanalyse. Der Verlust bleibt auch beim neuen Weg bestehen (z. B. D(8)=D(17)=8). Deshalb bleibt der Rückweg-Prüfauftrag erhalten; keine unbedachte Änderung bestehender Beweise oder Nullkonvention. Kein neuer Lean-Lauf, keine Änderung der aktiven Dateien.
