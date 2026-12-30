30.12.2026 | GT-MAT-MITTEN-BRUECKE-3012 | Dennis Christian Großer · ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial | Öffentliche Teilantwort

# Mitten-Brücke – wie eine Mitte ihren bisherigen Aufbau bewahrt

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial. Forschungsimpuls Dennis: Die Beobachtung wurde aus früheren Überlegungen erneut hervorgeholt; ein exakter Erstbeleg von 4+6+7=17 ist nicht abschließend bestätigt. Herleitung und erster Prüfcode: ChatGPT. Unabhängige Rechenprobe und Aufbereitung: Navi. Öffentliche Freigabe durch Dennis am 30.12.2026, 12:30 MEZ. Bekannte Fibonacci- und Zeckendorf-Werkzeuge werden auf das eigene Rätselmodell angewandt; keine Prioritätsbehauptung.

[GroUniversalformel](../../Millennium/Universalformel.md) · [Zwischenpaare](../../Millennium/GroZwischenpaare-Millennium.md) · [Spiegelungs-Teilbeweise](Spiegelungs-Teilbeweise.md) · [Lean-Abnahme der Mittenrekursion](../../GroSpiegelungsTeilbeweise.lean). Gesucht → gegeben → zulässige Regeln → kleinster ausreichender Weg → Gegenprobe.

## Z28 – Die Mitte als erhaltener Aufbau

Setze g₀=1, g₁=2, gᵢ₊₂=gᵢ₊₁+gᵢ. Der ungekürzte Zahlenraum bleibt erhalten. Für j≥0 und i=4+3j ist die Mitte Mⱼ=gᵢ/2. Aus gᵢ₊₃=gᵢ+2gᵢ₊₁ folgt **Mⱼ₊₁=Mⱼ+gᵢ₊₁**. M₀=4=g₀+g₂. Die Indizes der Summanden sind 0,2,5,8,…,i−2; im nächsten Schritt kommt genau der Index i+1 hinzu. Die alten Summanden werden nicht verändert. Die ausgewählten Fibonacci-Zahlen sind verschieden und nicht benachbart, also die zulässige Zeckendorf-Darstellung (Eindeutigkeit gemäß bekanntem Zeckendorf-Satz; hier nicht neu bewiesen).

| Mitte | Aufbau | nächster zusätzlicher Baustein |
|---:|---|---:|
| 4 | 1+3 | 13 |
| 17 | 1+3+13 | 55 |
| 72 | 1+3+13+55 | 233 |
| 305 | 1+3+13+55+233 | 987 |

Dennis' Ausgangsbeobachtung: 4+6+7=17. Das Spiegelpaar 6,7 liefert den zusätzlichen Baustein 13. Im nächsten Abschnitt ergibt beispielsweise 17+22+33=17+27+28=72 denselben zusätzlichen Baustein 55. Die Paarwahl wird durch die Summe allein nicht eindeutig.

## Z29 – Der direkte Weg zur Position

Für genau dieses Muster hat Mⱼ die Anzahl k=j+2 an Summanden. Daraus folgt **i=3k−2** für die Position des verdoppelten Wertes 2M, wenn 2 auf Platz 1 steht. Beispiel M=72=1+3+13+55: k=4, i=10, g₁₀=144. Ein Gegenfall ist 6=1+5: zwei Summanden, aber nicht das zugelassene Mittenmuster; 12 ist kein Glied dieser Kette. Die Anzahl allein genügt nicht ohne die Vorprüfung des Musters.

Für den linken Schatten gᵢ−1 entsteht unabhängig über gᵢ−1=gᵢ₋₁+(gᵢ₋₂−1) eine nichtbenachbarte Zerlegung. Je nachdem, ob sie beim Summanden 1 (Index 0) oder 2 (Index 1) endet, gilt i=2kₛ−1 bzw. i=2kₛ. Beispiel 143=89+34+13+5+2: kₛ=5, i=10. Kettenindex, Mitte, Schatten und Umlaufnummer sind getrennte Größen.

## Z30 – Kleiner GroCode-Baustein

Die folgende freigegebene mathematische Funktion setzt die Vorprüfung von k voraus. Sie ist keine allgemeine Mittenprüfung.

```gro
# k = Anzahl der Bausteine einer bereits geprueften Mitte ab 4
FUNKTION position(k):(
 WENN k<2:GIB NICHTS.
 GIB 3*k-2.
).
FUNKTION ergaenzen(m,x,y):GIB m+x+y.
```

[GroCode-Grundlage](../../GroCode/). Der ursprüngliche Prüfbericht dokumentiert einen GroCode-Interpreter-Test; Navi führte zusätzlich den nachstehenden unabhängigen JavaScript-Test für die Mathematik aus (kein erneuter Interpreterlauf).

```javascript
function check(){
const g=[1n,2n];while(g.length<=3005)g.push(g.at(-1)+g.at(-2));
function decompose(z,i){let ids=[];for(let k=i;k>=0;k--)if(g[k]<=z){z-=g[k];ids.push(k)}if(z!==0n)throw Error("remainder");return ids.reverse()}
const assert=b=>{if(!b)throw Error("counterexample")};let M=4n,prior=[0],count=0;
for(let j=0;j<1000;j++){const i=4+3*j,k=j+2;const ids=decompose(M,i);assert(ids.join(",")===[...prior,i-2].join(","));assert(ids.length===k&&3*k-2===i&&2n*M===g[i]);const shadow=decompose(2n*M-1n,i);assert(i===2*shadow.length-(shadow[0]===0?1:0));prior=ids;M+=g[i+1];count++}
assert(decompose(6n,5).length===2&&!g.includes(12n));return count;
}
console.log(check());
```

Ergebnis: 1.000 Mitten, Zeckendorf-Zerlegungen, Schatten und Positionsberechnungen sowie Gegenfall 6 geprüft, ohne Abweichung. Keine neue Lean-Abnahme dieses Brückenmoduls; die allgemeine Mittenrekursion ist separat in PR #89 formalisiert.

**Rückwege:** [R-03](../../GroTeckRaetsel/R-03/README.md) · [R-04](../../GroTeckRaetsel/R-04/README.md) · [U01](../../GroTeckRaetsel/U01/README.md) · [U03](../../GroTeckRaetsel/U03/README.md) · [Schattenketten-Positionsformel](../../Millennium/Schattenketten-Positionsformel.md) · [Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md). Kein Nachweis einer allgemeinen Rätsellösung, keine neue Aussage zur Mandelbrotmenge; private Herkunfts- und Firmenunterlagen sind nicht Teil dieser Veröffentlichung.

30.12.2026 | GT-MAT-MITTEN-BRUECKE-3012 | Dennis Christian Großer · ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial | Öffentlich freigegeben, Gegenprobe bestanden, Lean-Brückenabnahme offen
