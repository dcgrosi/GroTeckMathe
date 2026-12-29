30.12.2026	GT-MILL-PRUEFRUNDE-02-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentlicher Forschungsanschluss
# Zweite Runde: sieben Millennium-Arbeitsmodule nach dem Prüfsatzverbund

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis; mathematische Ausarbeitung und Gegenprobe Navi. Originalformel C=F(A,B), Auswahl C* über Z(A,B) und K, unverändert. [Prüfsatzverbund](Millennium-Pruefsatzverbund.md), [öffentliche fünf Bedingungen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/README.md). Gesucht, gegeben, Formel. Bekannte Mathematik als Anschluss; keine Neuheits- oder allgemeine Millennium-Lösungsbehauptung.

## M01 · Finden und Überprüfen: exakte Zahl fehlender unabhängiger Angaben
Gegeben ein einfacher endlicher ungerichteter Graph und H(x)=(x_u+x_v) über einem Körper k. Gesucht: Wie viele unabhängige Zusatzwerte fehlen, um jeden Ursprung zurückzuerhalten? Die vorherige Nachbarsummen-Rekonstruktion und der Rückwegsatz verbinden sich.
Satz: Ist char(k)≠2, dann dim ker H = b, die Anzahl bipartiter Zusammenhangskomponenten (isolierte Knoten mitzählen); ist char(k)=2, dann dim ker H = c, die Zahl aller Zusammenhangskomponenten.
Beweis: Entlang jeder Kante gilt im Kern x_v=−x_u. In einer zusammenhängenden bipartiten Komponente bestimmt ein frei wählbarer Wert alle übrigen durch alternierende Vorzeichen. Ein ungerader Zyklus erzwingt dagegen x=−x, also 2x=0; bei char≠2 bleibt nur 0. Bei char=2 ist −x=x und jeder Komponentenwert frei. Verschiedene Komponenten sind unabhängig. Rang-Nullität ergibt rank H=n−b beziehungsweise n−c. Jede Auswahl eines Startwertes pro freier Komponente genügt. Über F_p sind bei konsistenten Daten p^b bzw. p^c Urbilder vorhanden; weniger als b bzw. c zusätzliche Körperwerte können diese nicht unterscheiden. Die Zahl der zusätzlichen unabhängigen Werte ist also exakt, nicht nur eine Schranke.
Gegenprobe: alle 1.099 einfachen beschrifteten Graphen mit 1–5 Knoten, je F2, F3, F5, per unabhängiger Gauß-Elimination: 3.297/3.297. Wichtig: Zweiercharakteristik ist ein echter Unterschied, nicht mit den reellen/rationalen Fällen vermischen. Keine Aussage über beliebige NP-Aufgaben.

## M02 · Zusammenhang: Spiegelpaar und Fixpunkt trennen
Die beiden Spiegelungen s↦1−s und s↦conj(s) kommutieren und erzeugen vier mögliche Bilder. Für s=σ+it mit t≠0 und σ≠1/2 sind alle vier verschieden. Für σ=1/2 und t≠0 bleiben genau zwei. Die erlaubte Spiegelstruktur allein schließt die Viererbahn nicht aus. Das ist eine allgemeine elementare Aussage über diese Symmetrien; der bereits exakt geprüfte Polynomgegenfall bleibt gültig. Zielfrage "liegt jede Nullstelle auf der Linie?" kann nicht aus der bloßen Symmetrieinformation beantwortet werden. Spezifische Zeta-Eigenschaften fehlen.

## M03 · Veränderung: ganze Klasse statt Einzelwelle
Gegeben periodische 3D Navier–Stokes ohne äußere Kraft auf dem Torus, u₀=(f(y,z),0,0), f ein beliebiges endliches reelles trigonometrisches Polynom. Setze u=(Σ_k a_k exp(−ν|k|²t)e^{i(k_y y+k_z z)},0,0), mit konjugiert-symmetrischen Koeffizienten; Druck konstant. Divergenz und Advektion verschwinden identisch, ∂ₜu=νΔu gliedert sich in unabhängige Fourier-Module. Endliche Summe bleibt global glatt; beliebige Anzahl und Kombination der transversalen Moden erlaubt. Das ist ein rigoroser Anschluss des Modulprinzips an diese bekannte entkoppelte Teilklasse. Keine Kontrolle der nichtlinearen Wechselwirkung für allgemeine 3D-Daten.

## M04 · Erkennen und Darstellen: zusammengesetzte Spezialklasse
Gegeben X=CP^m×CP^n. Nach dem bekannten Kohomologiering und der Künneth-Formel gilt H*(X,Q)=Q[h₁,h₂]/(h₁^{m+1},h₂^{n+1}). Im Grad 2k bilden die Monome h₁^i h₂^{k−i}, 0≤i≤m, 0≤k−i≤n eine Basis. Jedes wird durch ein Produkt linearer Unterräume der entsprechenden Kodimension dargestellt; alle sind algebraisch. Somit sind die rationalen Hodge-Klassen dieser Produktklasse vollständig darstellbar. Anzahl der unabhängigen Klassen im Grad 2k = max(0,min(m,k)−max(0,k−n)+1). Die vorherige CP^n-Teilklasse wird modular zusammengesetzt. Das ist Standardeinsatz bekannter Sätze; kein Nachweis für allgemeine Varietäten.

## M05 · Zwei Betrachtungsrichtungen: exakte vollständige Drehphasen-Klassifikation
Gegeben normierte Rekursionsmatrix R_t:(x,y)↦(y,ty−x), t=a/√q, q positive Primzahlpotenz, ganzzahliges a mit |a|≤2√q. Gesucht endliche Matrixordnung. Ist R_t von endlicher Ordnung, dann sind die Eigenwerte Einheitswurzeln, t²=a²/q ist rational und algebraisch ganz, also ganzzahlig. Aus t²≤4 folgt t²∈{0,1,2,3,4}. Bei 0,1,2,3 sind die Eigenwerte verschieden und z=e^{±iθ}, 2cos θ=t. Die Winkel liefern exakt:
- t=0: Ordnung 4.
- t=+1: Ordnung 6; t=−1: Ordnung 3.
- t=±√2: Ordnung 8.
- t=±√3: Ordnung 12.
- t=±2: doppelte Eigenwerte ±1, aber die konkrete Begleitmatrix ist nicht ±I. Sie hat einen nichtverschwindenden nilpotenten Jordananteil, daher unendliche Matrixordnung in Charakteristik null. Die Frobenius-Eigenphase allein darf damit nicht gleichgesetzt werden; dort kann der tatsächliche Operator skalar sein.
Damit ist die endliche Matrixordnung genau über a²/q=0,1,2,3 klassifiziert. Für Primzahlen p≥5 bleibt nur a=0 wie vorher. Über Primzahlpotenzen entstehen zusätzliche mögliche Drehordnungen. Nicht jede rechnerisch zulässige Spur wird als tatsächliche elliptische Kurve behauptet. 213 zulässige numerische Spur-Kandidaten für 13 kleine Primzahlpotenzen gegen Matrixpotenzen bis 12 geprüft; 213/213 gleiche Klassifikation, 35 endliche Kandidaten. Der allgemeine Beweis ist algebraisch, nicht der numerische Lauf. Kein Beweis der globalen BSD-Ranggleichheit.

## M06 · Zustandsunterschied: gleichmäßige Lücke braucht Skalierung
Im diskreten Kreis-Spezialmodell λ_N=4sin²(π/N), N≥3. Für 0≤x≤π/2 gilt 2x/π≤sin x≤x. Daher 16≤N²λ_N≤4π² und N²λ_N→4π². Hier existiert tatsächlich eine einheitliche positive Schranke für den skalierten Operator, im Gegensatz zum unskalierten. 998 Größen N=3…1000 numerisch gegen beide Schranken geprüft. Erhaltungs-/Minimalitätsprüfung verlangt den physikalisch und mathematisch richtigen Operator, nicht einen beliebig positiven Wert. Kein Yang–Mills-Massengap-Beweis.

## M-K01 · Eigenschaften/Gesamtstruktur: eine Kennzahl reicht nicht
S³ und S¹×S² sind beide geschlossene orientierte dreidimensionale Mannigfaltigkeiten mit Eulerzahl 0 (Produktformel bzw. bekannte Zellzerlegung), aber π₁(S³)=0 und π₁(S¹×S²)=Z. Die Fragestellung der einfachen Zusammenhangsstruktur ist also aus der Eulerzahl allein nicht bestimmbar. Die Gegenprobe ist gerade im richtigen dimensionsbezogenen Bereich angesiedelt und zeigt, weshalb eine bloße Zahlenerhaltung nicht genügt. Perelmans Poincaré-Lösung bleibt der externe Kontrollfall.

## Prüfcode
Drei voneinander getrennte Prüfungen: Graphen exakt in endlichen Körpern; Matrixphasen numerisch (Beweis oben); skalierte Lücke numerisch (Beweis oben).
```json
{
  "graphRank": [
    {
      "p": 2,
      "total": 1099,
      "ok": 1099
    },
    {
      "p": 3,
      "total": 1099,
      "ok": 1099
    },
    {
      "p": 5,
      "total": 1099,
      "ok": 1099
    }
  ],
  "phase": {
    "total": 213,
    "pass": 213,
    "finite": 35,
    "examples": [
      {
        "q": 2,
        "a": -2,
        "expected": 8,
        "found": 8
      },
      {
        "q": 2,
        "a": 0,
        "expected": 4,
        "found": 4
      },
      {
        "q": 2,
        "a": 2,
        "expected": 8,
        "found": 8
      },
      {
        "q": 3,
        "a": -3,
        "expected": 12,
        "found": 12
      },
      {
        "q": 3,
        "a": 0,
        "expected": 4,
        "found": 4
      },
      {
        "q": 3,
        "a": 3,
        "expected": 12,
        "found": 12
      },
      {
        "q": 4,
        "a": -2,
        "expected": 3,
        "found": 3
      },
      {
        "q": 4,
        "a": 0,
        "expected": 4,
        "found": 4
      },
      {
        "q": 4,
        "a": 2,
        "expected": 6,
        "found": 6
      }
    ]
  },
  "scaledGap": {
    "total": 998,
    "pass": 998
  }
}
```
```js
function probe(){
const rank=(rows,n,p)=>{let a=rows.map(r=>r.map(x=>(x%p+p)%p)),r=0;for(let i=0;i<n;i++){let j=a.findIndex((v,k)=>k>=r&&v[i]);if(j<0)continue;[a[r],a[j]]=[a[j],a[r]];const inv=Array.from({length:p-1},(_,x)=>x+1).find(x=>x*a[r][i]%p===1);a[r]=a[r].map(x=>x*inv%p);for(let k=0;k<a.length;k++)if(k!==r){let f=a[k][i];a[k]=a[k].map((x,z)=>(x-f*a[r][z]+p*p)%p)}r++;}return r}
let counts=[2,3,5].map(p=>{let total=0,ok=0;for(let n=1;n<=5;n++){let edges=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)edges.push([i,j]);for(let m=0;m<2**edges.length;m++){let es=edges.filter((_,k)=>m>>k&1);let adj=Array.from({length:n},()=>[]);for(let [i,j] of es){adj[i].push(j);adj[j].push(i)}let mark=Array(n).fill(0),bip=0,comps=0;for(let start=0;start<n;start++)if(!mark[start]){comps++;mark[start]=1;let q=[start],good=true;for(let i of q)for(let j of adj[i]){if(!mark[j]){mark[j]=-mark[i];q.push(j)}else if(mark[j]===mark[i])good=false;}if(good)bip++}let expected=n-(p===2?comps:bip);let H=es.map(([i,j])=>Array.from({length:n},(_,k)=>k===i||k===j?1:0));total++;if(rank(H,n,p)===expected)ok++}}return{p,total,ok}});
let phases=[];for(let q of [2,3,4,5,7,8,9,16,25,27,32,49,81])for(let a=-Math.floor(2*Math.sqrt(q));a<=Math.floor(2*Math.sqrt(q));a++){let t=a/Math.sqrt(q),s=a*a;let predicted=s===0?4:s===q?(a>0?6:3):s===2*q?8:s===3*q?12:null;let x=1,y=0,z=0,w=1,found=null;for(let k=1;k<=12;k++){[x,y,z,w]=[z,w,-x+t*z,-y+t*w];if(Math.max(Math.abs(x-1),Math.abs(y),Math.abs(z),Math.abs(w-1))<1e-8){found=k;break}}phases.push({q,a,expected:predicted,found});}
let gap=[];for(let n=3;n<=1000;n++){let g=4*n*n*Math.sin(Math.PI/n)**2;gap.push(g>=16&&g<=4*Math.PI*Math.PI)}
return{graphRank:counts,phase:{total:phases.length,pass:phases.filter(x=>x.expected===x.found).length,finite:phases.filter(x=>x.found!==null).length,examples:phases.filter(x=>[2,3,4].includes(x.q)&&x.found!==null)},scaledGap:{total:gap.length,pass:gap.filter(Boolean).length}}
}
console.log(JSON.stringify(probe(),null,2))

```
Keine neue Lean-Kompilierung. Öffentliche Fassung am 30.12.2026 durch Dennis Christian Großer freigegeben. Rückweg: [voriger Prüfsatzverbund](Millennium-Pruefsatzverbund.md) · [Forschungsübersicht](README.md) · [Zenodo-Basisbericht](https://doi.org/10.5281/zenodo.25754389) (frühere Fassung).
30.12.2026	GT-MILL-PRUEFRUNDE-02-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Sieben Fachanschlüsse; drei Prüfprogramme erfolgreich, Modellbeweise begrenzt; öffentlich


## Dauerhafte Archivierung · 30.12.2026
Die zwei öffentlichen Millennium-Prüfrunden mit Beweisen und Gegenproben sowie Prüfsummen sind auf Zenodo archiviert: [DOI 10.5281/zenodo.25772695](https://doi.org/10.5281/zenodo.25772695), Forschungsbericht (CC BY 4.0), Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Der Datensatz ist als Ergänzung zum [Basisbericht](https://doi.org/10.5281/zenodo.25754389) verknüpft. Keine eigene allgemeine Millennium-Lösung oder externe Begutachtung.
