30.12.2026	GT-RAETSEL-PR85-TEILANTWORTEN-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentlich freigegebene mathematische Teilantworten
# Zwei neue Teilantworten: minimale Additionsregeln und Kindringindex

**Dennis Christian Großer**
[ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis: Zwei-Drei-Regel, kleinste sinnvolle Verbindung, unendliche Kette und Modulprinzip. Mathematische Ableitungen und Gegenproben Navi; Anknüpfung an Sunnys R-01-Gegenmodell. Öffentliche Freigabe am 30.12.2026, 01:53 MEZ.
[PR #85 mit geprüften Lean-Originalen](https://github.com/dcgrosi/GroTeckMathe/pull/85) · [Vier Lean-Module](Sunny-Vier-Lean-Module.md) · [Universalformel](README.md) · [Teillösungsregister](Teilloesungen/README.md).

## 1. R-01/U02 · Vom größeren Regelbündel zur kleinsten ausreichenden Verbindung
Sei F: Nat × Nat → Nat. Sunnys formal geprüfter Satz verlangt rechte Neutralität F(a,0)=a, Assoziativität und Einerschritt-Kopplung F(a,1)=a+1. Wir können die erste Voraussetzung streichen und sogar Assoziativität durch die lokale Gruppierung mit letztem Argument 1 ersetzen:
(A) F(a,1)=a+1.
(B) F(a,F(b,1))=F(F(a,b),1) für alle a,b.
Aus (A) folgt F(0,1)=1. (B) mit b=0 ergibt F(a,1)=F(a,0)+1. Also a+1=F(a,0)+1 und damit F(a,0)=a. Für jedes b ergibt (A)/(B) F(a,b+1)=F(F(a,b),1)=F(a,b)+1. Induktion über b liefert F(a,b)=a+b. Umgekehrt erfüllt Addition (A) und (B). Damit ist das Zweiregelbündel exakt äquivalent zur Addition auf Nat, nicht nur hinreichend. Es ist eine reduzierte Charakterisierung bekannter Mathematik, keine Ableitung der beiden Voraussetzungen allein aus U-B-U.
Beide Regeln sind in diesem Bündel unentbehrlich: F=a+b+ab erfüllt (B), verletzt (A) bei a=b=1 (3 statt 2). F=a+b+max(a−1,0)·max(b−1,0) erfüllt (A), verletzt (B) bei a=b=2, letzter Argument 1: F(2,F(2,1))=F(2,3)=7, F(F(2,2),1)=F(5,1)=6. Diese Regel ist außerdem neutral bei 0, symmetrisch, monoton und streng monoton. Damit genügen diese übrigen Eigenschaften plus Einerschritt ohne lokale Gruppierung nicht. R-01 und U02 teilen denselben Fortschritt; nicht doppelt zählen. Zusätzliche Fachprüfung und Lean-Abnahme offen.

## 2. R-06/U01/U03/R-04 · Die drei Kindringe unterscheiden
[Allgemeiner Umlaufbeweis](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Sunny-Allgemeine-Ringverteilung.md) liefert genau drei Kindbahnen je Nichtnull-Elternbahn beim Übergang von m=3^k zu 3m. Gesucht diesmal: Welche der drei ist gemeint, ohne alle neun Hebungen zu berechnen?
Wähle einen festen Elternzustand x=(a,b) mod m in kanonischen Resten. Schreibe x=3^j y mit y=(y1,y2) primitiv, j<k, s=k−j, L=8·3^(s−1). Die neun Hebungen sind x+m u, u∈F3². Nach L Schritten wird u genau um Δ=B y mod3 verschoben, B=[[4,7],[7,11]] aus M^8=I+3B, M=[[0,1],[1,1]] zur Paarabbildung T(a,b)=(b,a+b). Begründung: M^L−I=3^s B_(s−1) mit B_(s−1)≡B mod3; auf x=3^j y ergibt sich m B_(s−1)y. Der Zusatz m u verschiebt sich modulo 3m nicht weiter, weil M^L≡I mod3. Δ ist nicht Null, da B modulo3 invertierbar und y primitiv.
Der Kindringindex c=det(Δ,u)=Δ1·u2−Δ2·u1 mod3 bleibt nach L Schritten unverändert. Er nimmt genau drei Werte an; jede Faser hat drei Elemente und ist eine Bahn der Translation u→u+Δ. Folglich identifiziert **eine einzige ternäre Ziffer** (0/1/2 als technische Restwerte, nicht als neue Grundsprachendefinition) den Kindring bei festem Elternzustand. Zwei Werte reichen nicht, drei sind minimal. Ein weiterer ternärer Wert unterscheidet die drei Phasen innerhalb dieses Kindrings bei gleicher Elternphase. Die Nullbahn bleibt der besondere Startfall (Fixpunkt/Achter); für beliebige Elternphasen muss man erst den definierten Elternzustand über T oder dessen Inverse erreichen. Dies betrifft Restkreis-Schatten, nicht die unendliche Originalfolge oder eine räumliche Doppelhelix.
Gegenprobe über k=1..5, alle 179 Nichtnull-Elternbahnen, je neun Hebungen: 1.611/1.611; 537 Kindklassen, 597.816 einzelne Kettenschritte in der Prüfung. Alle Klassen je drei Hebungen, alle Shifts korrekt. Beweis geschrieben, noch nicht in Lean formalisiert.
 
## Reproduzierbare Gegenprobe (JavaScript)

```js
function mod(x,m){return ((x%m)+m)%m}
function ix(a,b,m){return a*m+b}
function step(v,m){let a=Math.floor(v/m),b=v%m;return b*m+(a+b)%m}
let stats=[];
for(let k=1;k<=5;k++){
  let m=3**k,m2=3*m,seen=new Uint8Array(m*m),parent=0,liftsChecked=0,stepsChecked=0,classes=0;
  for(let v=1;v<m*m;v++){
    if(seen[v])continue;
    let w=v,L=0;do{seen[w]=1;L++;w=step(w,m)}while(w!==v);
    parent++;
    let a=Math.floor(v/m),b=v%m,h=1;
    while(a%(3*h)===0&&b%(3*h)===0)h*=3;
    let y1=a/h,y2=b/h;
    let d1=mod(y1+y2,3),d2=mod(y1+2*y2,3);
    if(!(d1||d2))throw Error("zero delta");
    let labels=[0,0,0];
    for(let u=0;u<3;u++)for(let z=0;z<3;z++){
      let start=ix(a+m*u,b+m*z,m2),q=start;
      let label=mod(d1*z-d2*u,3);labels[label]++;
      for(let n=0;n<L;n++){q=step(q,m2);stepsChecked++}
      let expected=ix(a+m*mod(u+d1,3),b+m*mod(z+d2,3),m2);
      if(q!==expected||q===start)throw Error("shift mismatch");
      let u1=(Math.floor(q/m2)-a)/m,z1=((q%m2)-b)/m;
      if(mod(d1*z1-d2*u1,3)!==label)throw Error("class");
      liftsChecked++;
    }
    if(labels.some(n=>n!==3))throw Error("labels");
    classes+=3;
  }
  stats.push({k,m,parent,liftsChecked,classes,stepsChecked});
}
console.log(stats);
const F=(a,b)=>a+b+Math.max(a-1,0)*Math.max(b-1,0);
console.log(F(2,F(2,1)),F(F(2,2),1)); // 7,6
```

Die schriftlichen Beweise gelten für ihre jeweiligen genau definierten Modelle. Der endliche Prüflauf ist eine Gegenprobe, nicht der Beweis der allgemeinen Behauptung. Diese beiden neuen Herleitungen sind noch nicht in Lean formalisiert. Keine externe Begutachtung, Neuheitsfeststellung, Lösung eines allgemeinen Millennium-Problems oder physikalische Übertragung behauptet.

30.12.2026	GT-RAETSEL-PR85-TEILANTWORTEN-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Zwei schriftliche Teilbeweise öffentlich; neue Lean-Abnahme offen

## Lean-Nachtrag 30.12.2026 · PR #86
[GroAdditionsMinimum.lean](../GroAdditionsMinimum.lean): sieben Sätze, vollständige Äquivalenz der beiden Regeln zur Addition auf Nat, abgeleitete Neutralität und je ein Gegenmodell bei Weglassen einer Regel. [GroKindringIndex.lean](../GroKindringIndex.lean): sieben Sätze, Matrixrest nicht null, Indexerhaltung, gleiche Indizes genau dieselbe Fin3-Verschiebungsklasse, alle drei Labels vorhanden, drei Phasen, Rückweg mit zwei Ziffern und kein binärer Code für drei Labels. **Die allgemeine arithmetische Hebung M^L−I=3^s B_s wurde in diesem Modul nicht formalisiert.** Sie bleibt Teil des schriftlichen Beweises, aus dessen Verschiebungsannahme die formal geprüften Quotientenaussagen folgen. [PR #86](https://github.com/dcgrosi/GroTeckMathe/pull/86), [CI 52650518726](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52650518726), 43/43 Lean-Dateien erfolgreich, 14 Axiomabfragen, kein sorryAx; Indexerhaltung axiomfrei; übrige Sätze nur Teilmengen der üblichen Lean-Grundaxiome. Merge 4e7a4d98d9a8f14accd0dd45040982a59a0e14b3, beide Dateien exakt zurückgelesen. Hauptzweig-Prüfung [52650691211](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52650691211) ebenfalls erfolgreich. Dennis Christian Großer · ORCID 0009-0001-0727-9505.
