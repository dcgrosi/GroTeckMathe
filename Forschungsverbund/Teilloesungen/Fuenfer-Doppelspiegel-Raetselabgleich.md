30.12.2026	GT-FUENF-DOPPELSPIEGEL-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Fünfer-Bezug, Doppelspiegel und die Rätsel

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis; mathematische Ausarbeitung und Gegenprobe Navi. Originalformel C=F(A,B), Auswahlformel C*=argmin K(C|A,B), unverändert. Quelle: [neuer Doppelspiegel-Quelltext](https://github.com/dcgrosi/GroTeckMathe/blob/e028912cceb4bdeb6c3b2ab190ca80ec7cd6f699/GroDoppelspiegel.lean), [Kugelverbund](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroKugelVerbund.lean), [Neunerachse](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroNeunerachse.md), [27 Rätselkarten](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Aufgaben.csv), [zweite Prüfsatzrunde](../Millennium-Zweite-Pruefsatzrunde.md).

## 1. Was tatsächlich neu auf GitHub liegt
Die 7 Sätze in GroDoppelspiegel.lean verwenden S(x)=1−x und R(x)=−x auf ZMod 9. S fixes 5, R fixes 0 (dargestellt als 9). Zweifache Spiegelung liefert +1 bzw. −1. Der aktuelle CI-Lauf [52638739707](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52638739707) ist rot: Log "unknown module prefix 'Mathlib'". Der Hauptworkflow lädt nur Lean-Kern. Dies ist ein Import-/Umgebungsfehler, kein festgestelltes mathematisches Gegenbeispiel. Die sieben Aussagen sind noch nicht als Lean-kompiliert zu buchen; keine Änderung an main vorgenommen.

## 2. Kleinste mathematische Verbindung: zwei Spiegel ergeben eine Drehung
Für m≥2 und die Restklassen Z/mZ definiere S_a(x)=a−x. Dann S_a(S_a(x))=x. Für beliebige a,b:
S_a(S_b(x))=a−(b−x)=x+(a−b).
Rückweg ist S_b∘S_a. Nach n Schritten steht x+n(a−b). Die kleinste positive Rückkehrzeit ist L=m/gcd(m,a−b): Denn n(a−b)≡0 mod m genau dann, wenn m/gcd(m,a−b) die Zahl n teilt. Sie ist vom Start unabhängig. Zahl der verschiedenen Umläufe = gcd(m,a−b).
Fixpunktbedingung S_a(x)=x ⇔ 2x≡a mod m. Bei ungeradem m hat 2 ein Inverses, also genau einen Fixpunkt; bei geradem m gibt es keinen wenn a ungerade, zwei wenn a gerade ist. Allgemein Anzahl gcd(2,m), sofern dieser Teiler auch a teilt, sonst null.
Original m=9,a=1,b=0: S_1 fixes 5; S_0 fixes 0 bzw. Anzeige 9; Drehung +1, Periode 9, ein Umlauf. Anschluss zur 26: m=26,a=1,b=0, S_1 kein Fixpunkt, S_0 zwei Fixpunkte 0 und 13, trotzdem Drehung +1 mit Periode 26. 9 und 26 haben unterschiedliche Spiegel-Fixpunkte trotz derselben Formel.

## 3. Fünf statt absolute Null
Beschreibe dieselben neun Restzustände durch y=x−5 mod9. Dann wird die Fünf zum neutralen Koordinatenursprung (y=0), ohne dass im sichtbaren System die Ziffer 0 verwendet werden muss. S_1 wird in dieser Koordinate zur Spiegelung y↦−y. S_0 wird y↦−y−1, die Zusammensetzung bleibt y↦y+1. Das ist eine umkehrbare Umbenennung; sie erhält Struktur, Perioden und Fixpunkte, nicht automatisch jede gewöhnliche Operation in unveränderter Schreibweise. Beispiel Summe: bei Koordinaten y=x−c, z=w−c gilt die Koordinate des ursprünglichen x+w = y+z+c. Die Fibonacci-Kette nach Verschiebung aller sichtbaren Werte um h erfüllt b_(n+2)=b_(n+1)+b_n−h, nicht gewöhnliche Rekursion ohne Korrektur. Mit h=1 bricht die unkorrigierte Regel modulo 9 immer um 1, während die korrigierte identisch ist. Deshalb darf eine Doppelspiegeldrehung nicht unbesehen als Drehung derselben Fibonacci-Bahn betrachtet werden.

## 4. Rätselabgleich (alle 27 Karten im öffentlichen Aufgabenregister gelesen; die Fachbeweise nicht neu vollständig ausgeführt)
- R-03, R-04, R-05, U03: allgemeiner Rückweg/kleinste Periodenlänge exakt. R-04/U01: Fünfer-Umbenennung ist bijektiv, also kein Informationsverlust; bloße Quersumme ganzer Zahlen bleibt nicht injektiv.
- GroNeunRaetsel: mod9- und mod26-Fixpunktbedingungen getrennt, kein kryptographischer Nachweis. GroNeunerachse / Schattenketten-Positionsformel: neun Schritte betreffen abstrakten Restkreis; die ursprüngliche 24er-Fibonacci-Bahn ist ein anderes Objekt. R-06/U04: geometrische Schließung und Struktur erhalten nur mit vollständiger Übergangsregel; die affine Korrektur ist konkret notwendig. R-02: die Fünf als Fixpunkt ist keine Herleitung eines regelmäßigen Fünfecks.
- R-01/U02: Erhaltung der Zustandsanzahl bei Relabeling, keine Herleitung der Addition aus Erhaltung allein. R-07 und ABC, Collatz, Goldbach, Primzahlzwillinge: Rest-/Spiegelbeziehungen können Kandidaten filtern, keine dieser allgemeinen Fragen daraus bewiesen. R-08: keine neuen Bedeutungszuordnungen erfunden. Sudoku/M01: nur bijektive Umbenennung des Alphabets, Nebenbedingungen müssen mittransportiert werden; keine Aussage über willkürliche NP-Probleme.
- M02: eine eindeutige Fixstelle einer Spiegelung ist keine Aussage, dass jede Nullstelle auf ihr liegt. M03: Koordinatenwechsel ist keine Regularitätsabschätzung. M04: Relabeling erhält eine vorhandene Darstellung, garantiert nicht deren Existenz. M05: Restkreisrotation von Frobenius-Begleitmatrix getrennt. M06: positive endliche Schrittweite garantiert keine uniforme spektrale Lücke. M-K01: Erhaltung eines diskreten Kreises kein Beweis über geschlossene 3-Mannigfaltigkeiten; externer Kontrollfall.

## 5. Endliche Gegenprobe
Für alle Restgrößen 2 bis 40: Doppelkomposition, Fixpunktanzahl, simulierte kleinste Drehperiode und affine Summen-Rückübersetzung jeweils separat geprüft. 0 Abweichungen. Die allgemeinen Aussagen oben folgen algebraisch; keine neue Lean-Kompilierung. Zahlen sind Prüfoperationen, nicht gelöste Rätsel.

```json
{
  "total": 672399,
  "fixes": 819,
  "periods": 22139,
  "affine": 672399,
  "bad": 0,
  "examples": [
    {
      "m": 9,
      "S1": 5,
      "S0": 9,
      "period": 9
    },
    {
      "m": 26,
      "S1": [],
      "S0": [
        0,
        13
      ],
      "period": 26
    }
  ]
}
```
```js
function pruefeSpiegel(){const mod=(x,m)=>((x%m)+m)%m;const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);let total=0,bad=0,fixes=0,periods=0,affine=0;for(let m=2;m<=40;m++){for(let a=0;a<m;a++){let n=0;for(let x=0;x<m;x++)if(mod(a-x,m)===x)n++;fixes++;if(n!==(a%gcd(2,m)===0?gcd(2,m):0))bad++;for(let b=0;b<m;b++){let d=mod(a-b,m),expected=m/gcd(m,d);for(let x=0;x<m;x++){total++;if(mod(a-mod(b-x,m),m)!==mod(x+d,m))bad++;}let x=0,p=0;do{x=mod(x+d,m);p++}while(x!==0&&p<=m);periods++;if(p!==expected)bad++;}}for(let c=0;c<m;c++)for(let a=0;a<m;a++)for(let b=0;b<m;b++){affine++;let y1=mod(a+c,m),y2=mod(b+c,m);if(mod(a+b+c,m)!==mod(y1+y2-c,m))bad++;}}return{total,fixes,periods,affine,bad,examples:[{m:9,S1:5,S0:9,period:9},{m:26,S1:[],S0:[0,13],period:26}]}}
console.log(JSON.stringify(pruefeSpiegel(),null,2))

```
30.12.2026	GT-FUENF-DOPPELSPIEGEL-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche Modellbeweise und Gegenprobe; Lean-Importfehler offen

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.

**Aktualisierung 30.12.2026:** [PR #82](https://github.com/dcgrosi/GroTeckMathe/pull/82) hat Mathlib durch Fin 9 aus dem Lean-Kern ersetzt. Der [Hauptzweig-Prüflauf 52641119381](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52641119381) auf Commit 43a66bbcbccb28a61a4e805c29fde544c473ba20 ist erfolgreich; alle sieben Doppelspiegel-Axiomenabfragen weisen nur propext aus. Die allgemeine m-Verallgemeinerung oben bleibt schriftlicher Beweis, nicht Lean-kodifiziert.
