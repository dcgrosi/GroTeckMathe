30.12.2026 | GT-MAT-SPIEGEL-3012 | Dennis Christian Großer | GroTeck Hausmeisterservice / KiBi Spezial | Öffentliche Teilbeweise

# Spiegelung als Modul der GroUniversalformel

**Dennis Christian Großer** · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial.
Forschungsimpuls: Dennis. Herleitungen und erste Rechenprobe: ChatGPT. Unabhängige Gegenrechnung und redaktionelle Veröffentlichung: Navi, KI-unterstützt. Freigabe Dennis am 30.12.2026, 12:14 MEZ. Bekannte mathematische Werkzeuge (Spiegelungen, Permutationen, lineare Rekursion und Injektivität) werden auf die eigenen Rätselmodelle angewandt; keine Prioritätsbehauptung.

[Universalformel](../../Millennium/Universalformel.md) · [Originaler formaler Rätselansatz](../../GroRaetselAbnahme.lean) · [Eigene Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md). Gesucht → gegeben → zulässige Regeln → kleinster ausreichender Weg → Gegenprobe.

## Z14 · R-03: Wann kommt wieder eine einzelne ganzzahlige Mitte?

[Originalfrage R-03](../../GroTeckRaetsel/R-03/README.md). Sei a₀=2, a₁=3, aₙ₊₂=aₙ₊₁+aₙ. Für zwei benachbarte Glieder a,b werden die inneren ganzen Zahlen durch x↦a+b−x gespiegelt. Ein Fixpunkt existiert genau dann, wenn a+b gerade ist und a<b; dann ist es (a+b)/2. Die Paritäten der Folge sind periodisch (gerade, ungerade, ungerade). Daher ist genau jedes dritte Nachbarpaar, beginnend mit (3,5), mit einer solchen Mitte versehen.

| Nachbarpaar | Mitte |
|---|---:|
| 3, 5 | 4 |
| 13, 21 | 17 |
| 55, 89 | 72 |
| 233, 377 | 305 |

Setze mⱼ=a₃ⱼ₊₃/2 für j≥0. Die Rekursion impliziert aₙ₊₃= aₙ+2aₙ₊₁ und aₙ₊₆=5aₙ+8aₙ₊₁=4aₙ₊₃+aₙ. Somit **mⱼ₊₂=4mⱼ₊₁+mⱼ**, beginnend mit 4,17. Die Aussage gilt für die ungekürzte Kette, vor einer Neunerreduktion. Keine allgemeine Lernregel oder neue unabhängige Entdeckung beansprucht.

## Z15 · R-05: Wie viele Spiegel eignen sich als Rückweg?

[Originalfrage R-05](../../GroTeckRaetsel/R-05/README.md). Im festen Acht-Positionen-Modell D={2,…,9} gilt T=(2 8 5)(3 9 6)(4 7). Gesucht sind alle S:D→D mit S²=Identität und STS=T⁻¹. Es gibt genau **24** solcher Involutionen, davon drei ohne Fixpunkt.

Beweis: ST=T⁻¹S verlangt, dass S gleich lange T-Zyklen in umgekehrter Laufrichtung aufeinander abbildet. Für den Zweierzyklus gibt es zwei Möglichkeiten. Bleiben die beiden Dreierzyklen jeweils erhalten, gibt es je drei Bilder des Startpunktes, also 3·3 Möglichkeiten. Werden sie vertauscht, bestehen drei Möglichkeiten für das Bild von 2; S²=Id legt den anderen Zyklus fest. Insgesamt 2(9+3)=24. Nur beim Austausch beider Dreierzyklen und beim Tausch der beiden Punkte des Zweierzyklus ist S fixpunktfrei: drei Fälle. Die streng fallende Bijektion S(x)=11−x gehört dazu.

Bei Einheitskosten und fest gewähltem S ist STS für alle 24 die einzige gemeinsame Umkehr bis Länge drei. Die zuvor formal geprüfte Umkehr für S(x)=11−x bleibt der Originalfall. Allgemeiner gibt es zu jeder Permutation einer endlichen Menge wenigstens einen solchen Spiegel: jeden Zyklus ab Index 0 nummerieren und i↦−i modulo Zykluslänge. Hat T Ordnung >4, ist STS unter den beiden Generatoren das einzige kürzeste Wort für T⁻¹: Ein Wort bis Länge drei mit ungerade vielen S würde bei Gleichheit mit T⁻¹ S als T-Potenz erzwingen (dann T²=Id); ohne S würde T eine Ordnung ≤4 haben; mit zwei S verbleiben nach Kürzung T oder STS. Bei Ordnung 4 funktioniert zusätzlich TTT. Keine entsprechende eindeutige Umkehr nichtinjektiver Abbildungen.

## Z16 · R-04/U01/U03: Wann genügen zwei Beobachtungen?

[Originale R-04](../../GroTeckRaetsel/R-04/README.md), [U01](../../GroTeckRaetsel/U01/README.md), [U03](../../GroTeckRaetsel/U03/README.md).
Auf dem Neunerring ist nur der Abstand zur 5 sichtbar: Abstand 2 lässt 3 oder 7 zu. Nach einem bekannten Vorwärtsschritt liefern sie 1 bzw. 3. Zwei Beobachtungen reichen.

Allgemein sei n≥3 und x∈ℤ/nℤ; O(x)={x,−x}, also ein ungeordnetes Spiegelpaar. Für einen bekannten Schritt h ist x↦(O(x),O(x+h)) **genau dann injektiv, wenn n nicht 2h teilt**. Beweis: Zwei verschiedene Kandidaten mit gleichem O müssen x und −x sein. Nach derselben Verschiebung bleiben sie verschieden. Gleiche zweite Beobachtung verlangt daher −x+h=−(x+h) modulo n, also 2h=0. Umgekehrt sind bei dieser Bedingung 1 und −1 verschieden (n≥3) und bleiben in beiden Beobachtungen ununterscheidbar. Auf acht Positionen versagt h=4; auf neun genügen h=1,…,8. Eine unabhängige Bezugsseite oder die Umlaufnummer wird nicht rekonstruiert.

## Reproduzierbare Gegenprobe

Navi führte den folgenden JavaScript-Code unabhängig aus: 300 Nachbarpaare, 100 Mitten, 98 Rekursionsschritte; sämtliche 40.320 Bijektionen des Achtmodells, 24 gültige Spiegel (3 fixpunktfrei), alle 360 zugehörigen Wörter bis Länge 3; 1.272 Ring-Schritt-Kombinationen für n=3,…,50, davon 1.200 injektiv. Alle Assertions bestanden. Die allgemeinen Aussagen oben beruhen auf den schriftlichen Herleitungen; diese endliche Gegenprobe ist keine neue Lean-Abnahme.

```javascript
function check() {
 const assert=(ok)=>{if(!ok)throw Error("Gegenprobe fehlgeschlagen")};
 const mids=[];let a=2n,b=3n;
 for(let i=0;i<300;i++){if((a+b)%2n===0n){assert(i%3===1);mids.push((a+b)/2n)}else assert(i%3!==1);[a,b]=[b,a+b]}
 for(let i=2;i<mids.length;i++)assert(mids[i]===4n*mids[i-1]+mids[i-2]);
 const T=[6,7,5,0,1,2,3,4],D=[0,1,2,3,4,5,6,7],inv=D.map(x=>T.indexOf(x));
 let count=0,spiegel=0,fixfrei=0,worte=0;
 const words=["","S","T","SS","ST","TS","TT","SSS","SST","STS","STT","TSS","TST","TTS","TTT"];
 function perm(pre,rest){if(rest.length){for(const x of rest)perm([...pre,x],rest.filter(y=>y!==x));return}
 count++;const S=pre;if(!D.every(x=>S[S[x]]===x&&S[T[S[x]]]===inv[x]))return;
 spiegel++;if(D.every(x=>S[x]!==x))fixfrei++;
 const ok=[];for(const w of words){worte++;if(D.every(x=>{let y=x;for(const c of w)y=(c==="S"?S:T)[y];return y===inv[x]}))ok.push(w)}
 assert(ok.length===1&&ok[0]==="STS")
 }
 perm([],D);assert(count===40320&&spiegel===24&&fixfrei===3);
 let ringfaelle=0,injektiv=0;for(let n=3;n<=50;n++){const O=x=>{x=((x%n)+n)%n;return Math.min(x,(n-x)%n)};for(let h=0;h<n;h++){ringfaelle++;const pairs=new Set(Array.from({length:n},(_,x)=>O(x)+":"+O(x+h)));const ok=pairs.size===n;assert(ok===(2*h%n!==0));if(ok)injektiv++}}
 return {paare:300,mitten:mids.length,folgeschritte:mids.length-2,erste:mids.slice(0,4).map(String),permutationen:count,spiegel,fixfrei,worte,ringfaelle,injektiv}
}
console.log(check());
```

**Prüfstatus:** Schriftliche Herleitung und unabhängige Rechenprobe bestätigt. Neue Lean-Formalisierung offen. Drei Teilbeweise, keine drei vollständig gelösten allgemeinen Rätsel und keine Millennium-Lösung.
**Rückwege:** [Teillösungen](README.md) · [Rätselregister](../../GroTeckRaetsel/Raetselregister.md) · [Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md) · [GroTeck Hausmeisterservice](https://groteck.de/) · [ORCID](https://orcid.org/0009-0001-0727-9505).

30.12.2026 | GT-MAT-SPIEGEL-3012 | Dennis Christian Großer · ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial | Öffentlich freigegeben, Gegenprobe bestanden


## Lean-Abnahme GT-MAT-SPIEGEL-3012 · 30.12.2026
Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial. [PR #89](https://github.com/dcgrosi/GroTeckMathe/pull/89) nach ausdrücklicher Freigabe um 12:26 MEZ in main übernommen (53c89b5335f298ff5385b3cceb69bd2f326aa738). [GroSpiegelungsTeilbeweise.lean](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroSpiegelungsTeilbeweise.lean): 24 formal geprüfte Aussagen, 24 Axiomabfragen ohne sorryAx; vollständige Klassifikation mit Korrektheit, Vollständigkeit und ohne Doppelzählung der 24 Spiegel des festen Achtmodells, allgemeine Mittenrekursion und allgemeines Zwei-Beobachtungs-Kriterium auf Restklassen n≥3. [Hauptzweig-CI](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52740309159): 46/46 Lean-Dateien erfolgreich. Die Aussage für beliebige endliche Permutationen aus dem schriftlichen Bericht ist nicht Teil dieser formalen Abnahme. Keine allgemeine Millennium-Lösung, keine neue private Quelle öffentlich. [Schriftliche Teilbeweise](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md).


## GT-3112 – fachlich benannte Teilresultate, 31.12.2026
Acht interne formal geprüfte Aussagen zu Positivität, zentrierter Rekursion, affiner Umkehrung, Spiegelpaarsumme/-differenz/-produkt, Proportionalität, Cassini-artiger Identität, Fixpunkt und Erhaltung des Abstandsquadrates. Die Originalbeweise oben bleiben unverändert. Kein allgemeiner geometrischer oder Goldener-Schnitt-Grenzwertnachweis. [Fachnamen und Aufgabenbezug](Zahlentheorie-Spiegelmitten-Fachnamen-3112.md).
