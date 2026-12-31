31.12.2026	GroNullpunkt – Fünf als Ursprung	Dennis Christian Großer / Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-NULLPUNKT-3112

# GroNullpunkt – die Fünf als Nullpunkt

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“.

Dennis' Anstoß: „Wir nehmen die fünf und verschieben sie zu null, also machen wir aus der fünf die null. In meinem ganzen System.“ Darauf die Frage, was mit den Kugelbahnen beim Rollen passiert. Übersetzung in Fachsprache: **affine Koordinatenverschiebung / Konjugation einer Zustandstransformation**. Ein mathematischer Arbeitsbaustein mit algebraischer Herleitung und unabhängiger endlicher Gegenprobe. Keine allgemeine Lösung eines offenen Rätsels, keine neue Lean-Abnahme, keine physikalische Kugelmodellierung behauptet.

## 1. Gegeben – Gesucht – Formel

Originalkoordinate x; neue Koordinate u = T(x) = x − 5; Rückweg x = u + 5. Für 1…9 ergibt sich −4…+4. Die ursprüngliche Fünf entspricht der neuen Null; eine alte arithmetische Null entspricht −5. Die Zehn als nächster Beginn wird zur +5, wenn sie als ungekürzte Zahl betrachtet wird. Das ändert keine alte Aussage und entfernt die Zahl Null nicht aus der Standardmathematik.

| Original | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Neue Koordinate | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |

T ist bijektiv: T⁻¹(u)=u+5. Unterschied: T(a)−T(b)=a−b. Daher bleiben Abstände auf der Zahlengeraden erhalten. Summen und Produkte transformieren aber anders:

- T(a+b)=u+v+5;
- T(ab)=uv+5u+5v+20.

So bleibt Information erhalten, wenn auch die Operationen übertragen werden. Nur die Beschriftung zu ändern und mit den alten Rechenregeln weiterzurechnen wäre im Allgemeinen falsch (2+3=5 entspricht −3+(−2)+5=0, nicht −5).

## 2. Vorhandene Spiegelachsen

Aus S₅(x)=10−x folgt T(S₅(x))=5−x=−T(x). Die Spiegelung um 5 wird Spiegelung um 0; die beiden Halbspiegelungen um 4,5 und 5,5 werden zu −u−1 bzw. −u+1, in ihrem ursprünglichen zulässigen Bereich. Der Fixpunkt bleibt dieselbe mathematische Stelle, bezeichnet durch 0 statt 5. Das alte gegenüberliegende Paar 5/4 wird 0/−1; es wird nicht plötzlich zu zwei identischen Nullen.

Im Restkreis Fin 9 ist alte Restklasse 0 (angezeigt als 9) die neue Koordinate +4. Die neue Mitte 0 entspricht ursprünglich Restklasse 5. Der zweite Spiegel R(x)=−x wird im verschobenen Restkreis R'(u)=−u−1 (mod 9); S'(u)=−u. S'∘R' bleibt Vorwärtsschritt +1 und R'∘S' Rückwärtsschritt −1. Nicht die Spiegelungen verwechseln.

## 3. Unendliche Zahlenkette und endlicher Ring getrennt

Original a₀=2, a₁=3, aₙ₊₂=aₙ+aₙ₊₁; bₙ=T(aₙ)=aₙ−5. Durch Einsetzen folgt für **alle** n: bₙ₊₂=bₙ+bₙ₊₁+5. Original 2,3,5,8,13,21,34,… wird −3,−2,0,3,8,16,29,… . Das bleibt eine unendliche Folge, nicht ein periodischer Ring.

Für reduzierte Digitalwurzeln D(x)=1+((x−1) mod 9) setze C₉(z)=((z+4) mod 9)−4. Dann T(D(z))=C₉(z−5). Im neuen Ring wird die rekursive Addition zum Paarschritt
G(u,v)=(v,C₉(u+v+5)).
Die Produktkette P=T(D(ab))=C₉(uv+5u+5v+20). Startpaar (2,3)→(−3,−2), erstes Folgepaar (3,5)→(−2,0), danach (5,8)→(0,3), (8,4)→(3,−1). Die 24er-Bahn hat weiterhin exakt 24 Schritte. Die Fünf kommt im Original an zwei Erstkoordinatenpositionen vor (2 und 16), dort steht nun Null. Die Schattenpaare (1,4)/(2,3) haben weiterhin dieselbe Summeninformation, jetzt −5 statt 5; (6,7)/(5,8) haben Summe 3 statt 13. Die Paaridentität bleibt verschieden: gleiche Summe ist keine eindeutige Rekonstruktion.

Für jedes ungerade m verwende Cₘ als zentrierten Restvertreter; Tₘ(x)=Cₘ(x−5). Bei m=27 bewahrt Gₘ(u,v)=(v,Cₘ(u+v+5)) die 72er-Bahn; deren Neuner-Schatten bleibt nach C₉-Projektion die 24er-Bahn. Beweis: Gₘ=Tₘ∘Fₘ∘Tₘ⁻¹ (T komponentenweise). Durch Induktion Gₘⁿ=Tₘ∘Fₘⁿ∘Tₘ⁻¹. Daher sind Rückkehr, Minimalperiode, Erreichbarkeit und Zahl der Zustände invariant. Die Anzahl sämtlicher Zustände ändert sich nicht; die Darstellung ändert sich.

## 4. Kugelbahnen und Betrachtungsrichtung

Eine bloße Koordinatenverschiebung ist keine physische Rollbewegung. Für ein starres Kugelmodell mit Positionen p,q und Bewegung p'=Rp+t (R orthogonal, det R = 1, t Translation) ist ||p'−q'||=||p−q||. Gemeinsame Rotation erhält Schnitt-/Nachbarschaftsbeziehungen und Abstände auf der Kugel; von einem äußeren Bezugssystem wandern Koordinaten und Berührungspunkt. Welche äußeren Raumkurven eine konkrete Kugelbahn beschreibt, hängt von Achse, Radius, Orientierung, Unterlage und Rollgesetz ab. Diese Geometrie muss gesondert gegeben werden. Kein Schluss von einem 24er oder 72er Restkreis auf eine bestimmte physische Kugelbahn.

## 5. Gegenprobe vom 31.12.2026

Unabhängige exakte JavaScript-Berechnungen: 9/9 Spiegelungen um 5; 8/8 um 4,5 (1…8); 9/9 um 5,5 (1…9); 81/81 jeweils Differenz, gewöhnliche Summe, gewöhnliches Produkt, Ringsumme, Ringprodukt, Paarschritt und Rückkehrlänge über alle 81 Paarzustände modulo 9. Die vorkommenden Perioden sind 1, 8, 24 in beiden Darstellungen. 198/198 ungekürzte Folgeübergänge mit BigInt; allgemeine Gültigkeit folgt oben algebraisch, nicht aus dieser Stichprobe. 729/729 Paarschritte modulo 27, 72/72 Schattenbeobachtungen modulo 9 und Rückkehr von (−3,−2) nach genau 72. Gesamterhalt der Trajektorien folgt aus Bijektivität und expliziter Konjugation; neue Lean-Formalisierung separat nachprüfen.

Kleine reproduzierbare Kernprobe:

```js
const mod=(a,m)=>((a%m)+m)%m;
const C=(z,m)=>mod(z+(m-1)/2,m)-(m-1)/2;
const T=(x,m)=>C(x-5,m);
const F=([a,b],m)=>[b,mod(a+b,m)];
const G=([u,v],m)=>[v,C(u+v+5,m)];
for (const m of [9,27]) {
  let n=0;
  for(let a=0;a<m;a++) for(let b=0;b<m;b++){
    const soll=F([a,b],m).map(x=>T(x,m));
    const ist=G([T(a,m),T(b,m)],m);
    if(soll.join()!==ist.join())throw Error("Konjugation");
    n++;
  }
  console.log(m,n);
}
```

## 6. Bedeutung für die Universalformel

Erhaltung: T⁻¹ ist der vollständige Rückweg. Vollständigkeit: keine alten Zustände ausgelassen. Zulässigkeit: Geltungsbereich der Originaloperation beibehalten, Operationen gemeinsam transformieren. Eindeutigkeit: jede ursprüngliche Koordinate hat genau eine neue Darstellung, aber unterschiedliche Knoten können dieselbe reduzierte Zahl besitzen. Sinnhaftigkeit: die Null zeigt die Spiegelmitte sichtbar, nicht die Herkunft oder Nichtexistenz einer Sache. Eine voll bewiesene Originalaussage darf bei nachgewiesener Bijektion in äquivalente Sprache übersetzt werden, nicht ohne Weiteres auf beliebige Strukturen verallgemeinert werden.

Originalanschlüsse: [GroSpiegelachsen](../../GroSpiegelachsen.lean), [GroDoppelspiegel](../../GroDoppelspiegel.lean), [GroZwischenketten](../../GroZwischenketten.lean), [GroRingentfaltung](../../GroRingentfaltung.lean), [GroUniversalRingverbund](../../GroUniversalRingverbund.lean), [GroUniversalSelbstpruefung](../../GroUniversalSelbstpruefung.lean). [Forschungsregister](../../Forschungsregister.md) · [Rätselecke](../../GroTeckRaetsel/Raetselregister.md) · [Mathematik-Einstieg](../../README.md). Originale bleiben unverändert; dies ist eine zusätzliche Betrachtungsebene. Die sieben Millennium-Probleme und übrigen offenen Teilfragen behalten ihre formalen Beweisgrenzen.

31.12.2026	Algebraisch hergeleitet; endliche Gegenprobe bestanden, Lean für neuen Baustein offen	Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-NULLPUNKT-3112

---

31.12.2026	Rollende Nullpunkt-Kugel – zwölf Rätselanschlüsse	Dennis Christian Großer / Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-RAETSEL-3112

## Nachtrag: rollende Nullpunkt-Kugel und die zwölf eigenen Rätsel

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“.

**Gesucht:** Wo erweitert eine wechselnde Betrachtungsachse die eigenen Rätselantworten? **Gegeben:** obiger affine Nullpunkt, Fibonacci-Paarschritt F(a,b)=(b,a+b) und zentrierte Darstellung Cₘ für ungerades m. Geprüft werden diskrete Koordinatenrahmen, keine physikalische Kugel auf einer Unterlage.

### Drei abgegrenzte Teilbausteine

**A. Rollender Rahmen – exakter Rückweg.** Sei Tₛ(a,b)=(Cₘ(a−s),Cₘ(b−s)); s ist die vorherige, t die nächste Betrachtungsachse. Der Schrittkern in wechselnden Rahmen ist

Hₛ,ₜ(u,v) = (Cₘ(v+s−t), Cₘ(u+v+2s−t)).

Der Rückweg für Ergebnis (w,z) lautet Iₛ,ₜ(w,z)=(Cₘ(z−w−s), Cₘ(w+t−s)). Einsetzen der beiden Gleichungen ergibt die Eingangskoordinaten modulo m zurück; umgekehrt ergibt Einsetzen des Rückwegs genau (w,z). Somit Hₛ,ₜ=Tₜ∘F∘Tₛ⁻¹ und Hₛ,ₜ⁻¹=Iₛ,ₜ. Für eine Folge von Rahmen gilt durch Kürzen der aufeinanderfolgenden T und T⁻¹ auch Hₛₙ₋₁,ₛₙ∘…∘Hₛ₀,ₛ₁=Tₛₙ∘Fⁿ∘Tₛ₀⁻¹. Bei s=t=5 erhält man den bisherigen Nullpunkt-Schritt. Auf ganzen Zahlen gelten dieselben Gleichungen ohne Cₘ, auf Restklassen mit Cₘ. Kein physikalisches Rollgesetz behauptet.

**B. Fehlende Rahmeninformation – exakte Mehrdeutigkeit.** Bei bekanntem Ergebnis (w,z), bekanntem t und unbekanntem s gibt es für die ursprünglichen *Eingangskoordinaten des jeweiligen Rahmens* genau m Kandidaten: Iₛ,ₜ unterscheidet sich bereits in der ersten Komponente −s. Sind s und t beide unbekannt, gibt es genau m² solche Koordinatenpaare, denn für ein vorgegebenes (u,v) erhält man eindeutig s=z−w−u und t=v−w+s (mod m). Das gilt ohne zusätzliche Einschränkung der möglichen Rahmen. Der alte unverschobene Zustand kann bei bekanntem t trotzdem bestimmt sein; diese Kandidatenzahl bezieht sich bewusst nicht auf ihn. Auf einer festgelegten 72er-Bahn hat der projizierte Neuner-Schatten genau drei Bahnphasen je Schattenpaar (72→24); ein zusätzlicher ternärer Index ist in diesem vorgeprüften Bahnmodell notwendig und hinreichend. Auf dem gesamten Restpaarraum mod 27 gibt es dagegen neun Hebungen pro Restpaar mod 9. Die schon dokumentierte Kindring-/Phasenunterscheidung wird dadurch nicht als neue unabhängige Entdeckung gezählt.

**C. Kleinster Rückweg auf einer feststehenden Bahn.** Für eine gerichtete Zyklusbahn der Länge L mit beiden erlaubten Schritten +1 und −1, Einheitskosten und bekannter Phase, sei k der Vorwärtsabstand modulo L. Dann ist d=min(k,L−k) die kürzeste Schrittzahl. Obergrenze durch die beiden direkten Wege; Untergrenze, weil ein beliebiger Weg aus ±1-Schritten einen ganzzahligen Nettoweg k+jL hat, dessen Betrag mindestens min(k,L−k) ist. Maximum ist ⌊L/2⌋. Das überträgt das Rückwegprinzip auf dieses konkrete Ringmodell, nicht auf beliebige gewichtete Netzwerke oder das ursprüngliche Achtmodell ohne Voraussetzungen.

### Gegenprüfung

Exakte JavaScript-Berechnungen ohne zusätzliche CI: feste Nullpunktverschiebung s=t=5 auf allen 81 + 729 + 6.561 = 7.371 Paarzuständen mod 9, 27, 81 (jeweils Hin-/Rückweg und Konjugation bestanden); die Bahn des Startpaars (2,3) hat L=24,72,216. Wechselnder Rahmen: alle Eingabepaare und alle s,t mod 9 (6.561/6.561) und mod 27 (531.441/531.441) mit Vorwärtsgleichung und beiden inversen Kompositionen, insgesamt 538.002/538.002 Fallgruppen. Mehrdeutigkeitsprobe: alle 810 möglichen Ausgabepaare der beiden Restpaarmodelle; bei bekanntem t jeweils m, bei beiden unbekannt jeweils m² Eingangskoordinatenpaare (810/810 in beiden Kategorien). Unabhängige Breitensuche über alle Start-/Zielphasen der drei Zyklen: 576/576, 5.184/5.184 und 46.656/46.656 Abstandsfälle (52.416/52.416); Maxima 12,36,108. Keine neue Lean-Ausführung. Die algebraischen Herleitungen gelten mit genannten Voraussetzungen, nicht erst aufgrund der endlichen Tests.

### Einzelnachprüfung der Rätselecke

| Originalfrage | Befund dieser Runde | Grenze |
|---|---|---|
| [R-01](../../GroTeckRaetsel/R-01/README.md) Addition aus U-B-U | Tₛ(a+b)=u+v+s; die Rechenregel muss mit dem Rahmen wandern. | Keine Herleitung der Addition allein aus U-B-U. |
| [R-02](../../GroTeckRaetsel/R-02/README.md) Fünfeck | Eine Nullpunktverschiebung erhält geometrische Beziehungen, erzeugt aber keine fünf Ecken. | Keine Ableitung der regelmäßigen Geometrie oder des Goldenen Schnitts. |
| [R-03](../../GroTeckRaetsel/R-03/README.md) Übersprungene Zahlen | Mittelpunkt (a+b)/2 wird zu (u+v)/2; gleiche Abstände und Zwischenzahlen bleiben erhalten. | Übertragung der bestehenden Mittenregel, keine allgemeine Lernregel. |
| [R-04](../../GroTeckRaetsel/R-04/README.md) Rückführbarkeit | A: explizite Inverse auch bei wechselnder Achse. | Rahmen und Modell müssen gegeben sein. |
| [R-05](../../GroTeckRaetsel/R-05/README.md) Kürzester Rückweg | C: exaktes Zyklusminimum für 24/72/216 und allgemein L unter den Bedingungen. | Kein allgemeiner gewichteter Rückweg. |
| [R-06](../../GroTeckRaetsel/R-06/README.md) Lernspiralen, Achten, Doppelhelix | A: diskrete Bahnen bleiben bei gemeinsam umgerechneten Rahmen erhalten. | Keine Aussage über räumliche Berührung, physische Rollen oder Lernwirkung. |
| [R-07](../../GroTeckRaetsel/R-07/README.md) Primzahlen und ABC | Verschiebung erhält Differenzen, nicht Primzahligkeit: 11 wird bei s=5 zu 6; Zahl muss zurückübersetzt werden. | Kein ABC-Beweis. |
| [R-08](../../GroTeckRaetsel/R-08/README.md) Positionen 2–5 | 5 wird als Koordinate 0 bezeichnet; die Bedeutung der ursprünglichen Position bleibt gesondert. | Keine neuen Bedeutungsdefinitionen. |
| [U01](../../GroTeckRaetsel/U01/README.md) Hinreichende Beziehung | A/B: bekannte Rahmen genügen; fehlende Rahmeninformation führt zu genau bestimmter Mehrdeutigkeit. | Nur angegebener Zustandsraum; keine automatische Modulauswahl. |
| [U02](../../GroTeckRaetsel/U02/README.md) Erhaltungsbedingungen | Addition in neuem Rahmen hat neutrale Koordinate −s, nicht automatisch 0; Erhaltung ist keine eindeutige Wahl einer Darstellung. | Keine allgemeine Ableitung aus Minimalität. |
| [U03](../../GroTeckRaetsel/U03/README.md) Eindeutige Rekonstruktion | B: Kandidatenzahl bei fehlenden Rahmenparametern exakt bestimmt. | Keine Aussage über absolute Position in unendlicher Originalkette. |
| [U04](../../GroTeckRaetsel/U04/README.md) Gleiche Strukturen | A: Konjugation belegt Isomorphie der Zustandsdarstellung bei mitgeführten Rahmen; Schattenprojektion nicht bijektiv. | Keine allgemeine fachübergreifende Gleichheit. |

**Ergebnis:** Drei explizite Bausteine im definierten Modell, direkte Teilanschlüsse R-04, R-05, U01, U03 sowie U04; alle zwölf Originalfragen gelesen, keine allgemeine Rätsellösung neu als abgeschlossen markiert. Bestehende Originale und Beweisstatus bleiben erhalten. Rückführbarkeit ist keine Vertraulichkeit; ein deterministischer, öffentlich bekannter Rahmenwechsel oder kleiner Ring allein ist keine sichere Verschlüsselung. Für vertrauliche Daten unabhängig geprüfte etablierte Kryptographie verwenden. Keine Produktivfreigabe.

[Rätselregister](../../GroTeckRaetsel/Raetselregister.md) · [Forschungsregister](../../Forschungsregister.md) · Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).

31.12.2026	Drei begrenzte Bausteine, schriftliche Herleitung und JavaScript-Gegenprobe; Lean offen	Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-RAETSEL-3112

---

31.12.2026	Universalformel – notwendige Rahmeninformation nach mehreren Schritten	Dennis Christian Großer / Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-MINIMUM-3112

## Nachtrag: Universalformel wählt den kleinsten ausreichenden Rückweg

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“.

Gesucht: Welche Rahmeninformationen braucht eine Folge von Übergängen tatsächlich? Gegeben: A/B/C des vorigen Nachtrags, die ungekürzte Fibonacci-Paarrekursion F(a,b)=(b,a+b), ihre Umkehr F⁻¹(a,b)=(b−a,a), Modulus m (ungerade) und n bekannte Schritte. Die Rahmen dürfen an jedem Schritt wechseln. Gezählt wird der endliche Restpaarraum, nicht die unendliche Originalzahlenkette.

### 1. Kein unnötiger Zwischenweg

Für jeden Rahmen Tₛ gilt der bereits hergeleitete Verbund Hₛ,ₜ=Tₜ∘F∘Tₛ⁻¹. Daher kürzen sich alle inneren Rahmenwechsel in einer Kette:

Hₛₙ₋₁,ₛₙ∘…∘Hₛ₀,ₛ₁ = Tₛₙ∘Fⁿ∘Tₛ₀⁻¹.

Wenn lediglich der mathematische Anfangszustand im ursprünglichen Achsenraum gesucht wird, genügen Ergebnis q im Endrahmen, Endachse t=sₙ, Modulus und Schrittzahl n: F⁻ⁿ(Tₜ⁻¹(q)). Die Zwischenrahmen helfen nicht bei genau dieser Frage. Für die damalige Darstellung im Anfangsrahmen ist zusätzlich s=s₀ erforderlich, sofern sie nicht bereits bekannt ist; für historische Nachvollziehbarkeit der Zwischenansichten können die Zwischenrahmen sehr wohl relevant bleiben. Erhaltung bezieht sich deshalb auf die ausdrücklich gesuchte Information, nicht auf das Löschen von Verlaufsbelegen.

### 2. Die kleinste sinnvolle Verbindung hängt von der Schrittzahl ab

Für unbekannte freie Anfangs- und Endachsen s,t mod m und gegebenes q lässt sich die Menge möglicher früherer Eingangskoordinaten exakt zählen. Sei f₀=0, f₁=1, fₙ₊₂=fₙ₊₁+fₙ die normale Fibonacci-Folge (als Hilfsfolge, nicht Ersetzung der Gro-Kette 2,3,…). Setze vₙ=F⁻ⁿ(1,1). Aus dem Rückschritt folgt vₙ,₁−vₙ,₂=(−1)ⁿ fₙ (Induktion: n=0 ergibt 0; für n≥1 erhält man abwechselnd die benachbarten Fibonacci-Werte mit entgegengesetztem Vorzeichen). Der unbekannte Teil der möglichen früheren Darstellung ist t·vₙ−s·(1,1) modulo m. Die Koordinatendifferenz nimmt genau m / gcd(m,fₙ) verschiedene Werte an: Multiplikation mit fₙ modulo m hat Kern der Größe gcd(m,fₙ), daher dieses Bild. Zu jeder solchen Differenz sind exakt m gleichzeitige Verschiebungen durch s möglich. Also exakt

N(m,n) = m² / gcd(m,fₙ).

Für den bekannten Endrahmen, aber unbekannten Anfangsrahmen bleiben dagegen immer m Darstellungen; für den unverschobenen Anfangszustand bei unbekanntem Endrahmen bleiben m Zustände, weil F⁻ⁿ bijektiv ist. Diese Unterscheidung ist wesentlich. Bei n=1 ist N=m², wie im früheren Baustein B. Bei n=0 ist N=m. Sobald fₙ mit m einen gemeinsamen Teiler hat, sind es weniger als m² Kandidaten; wenn fₙ≡0 mod m, sind es genau m. Das ist eine Zähl- und Informationsaussage über ein Modell, kein kryptographisches Verfahren oder Sicherheitsnachweis.

| m | n=1 | n=4 | n=12 | n=24 | n=72 | n=216 |
|---:|---:|---:|---:|---:|---:|---:|
| 9 | 81 | 27 | 9 | 9 | – | – |
| 27 | 729 | 243 | 81 | 81 | 27 | – |
| 81 | 6.561 | 2.187 | 729 | 729 | 243 | 81 |

### 3. Fünf Prüfkriterien und Auswahl

- Erhaltung: Zielinfo vorher festlegen. Mathematischen Anfangszustand durch den Endrahmen exakt rekonstruieren; für andere Ziele die benötigten Zusatzinformationen erhalten.
- Vollständigkeit: alle möglichen freien Rahmen s,t im definierten Modell berücksichtigt; unbekannte Schrittzahl oder Modulus bleiben eigene Lücken.
- Zulässigkeit: ausschließlich gegebene/erlaubte Informationen und Rechenregeln. Freigabe und sichere Übertragung sind separate praktische Bedingungen.
- Eindeutigkeit: unbekannte Rahmen führen zu N möglichen Darstellungen. Nur eine zulässige eindeutige Lösung vorlegen; Kandidaten nicht als Gewissheit darstellen. Historische Zwischenrahmen bei Bedarf gesondert erhalten.
- Sinnhaftigkeit: wenn der unverschobene Anfangszustand gesucht ist, reicht der Endrahmen; der längere Weg über alle Zwischenrahmen ist für dieses konkrete Ziel unnötig. Für eine andere gesuchte Information kann er erforderlich sein.

Die Kandidatenkosten hier sind ausdrücklich die Zahl der zu unterscheidenden Zustände, **nicht** Laufzeit oder kryptographische Schlüssellänge. Keine allgemeine globale Minimalitätsbehauptung. Bei mehreren gleichwertigen Möglichkeiten vorlegen, bei fehlenden Rahmenbedingungen LÜCKE statt Übernahme. Bezug auf die vorhandenen formalen Quellen [GroUniversalformel](../../GroUniversalformel.lean), [GroUniversalSelbstpruefung](../../GroUniversalSelbstpruefung.lean), [GroModulbauplan](../../GroModulbauplan.lean); keine neue Lean-Abnahme dieser Formel.

### 4. Gegenprobe und Rätsel-Rückweg

Unabhängige exakte JavaScript-Berechnung: 315/315 separate Faserzählungen über n=0…24,0…72,0…216 in den Moduli 9,27,81; pro n alle m² Rahmenkombinationen bei einem festen Ausgabepaar. Beliebige Ausgabepaare verschieben die Kandidatenmenge nur affin, die Zählung bleibt algebraisch gleich. Zusätzlich 22.113/22.113 vierstufige Rahmenfolgen (drei ausdrücklich gewählte Rahmenwechsel-Folgen, alle 81/729/6561 Originalpaare) stimmen an jedem Übergang mit dem Originalschritt überein. Das sind neue, getrennte Tests gegenüber GT-MAT-ROLL-RAETSEL-3112.

Neue direkte Teilanschlüsse: R-04 (Rückführbarkeit), U01 (genau benötigte Zusatzinformation), U03 (exakte Mehrdeutigkeit), U04 (strukturerhaltende Konjugation); R-05 (unnötige Umwege bei konkret festgelegtem Ziel). R-03 (Hilfsfolge/Abhängigkeit) als Bezugsanschluss. Keine allgemeine Lösung der offenen R-/U-Fragen oder Millenniumprobleme, keine Aussage zum Lernerfolg eines Sprachmodells. Reversible Darstellung ist kein Geheimschutz für reale Daten.

[Rätselregister](../../GroTeckRaetsel/Raetselregister.md) · [Forschungsregister](../../Forschungsregister.md) · Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).

31.12.2026	Algebraisch hergeleitet, 315/315 Faserzählungen und 22.113/22.113 Rahmenfolgen; Lean offen	Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-MINIMUM-3112


## GT-MAT-ROLL-LEAN-3112 – Formale GitLab-Gegenprüfung

31.12.2026	Rollender Rahmen, Universalformel – Lean	Dennis Christian Großer / Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-LEAN-3112

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial. Öffentlicher eigenständiger [Lean-Quelltext](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/6b57d6b109130362bf8261a6363ae3af3ef9e8f3/GroRollRahmen.lean), exakt zurückgelesen, Lean 4.37.1. [GitLab-Prüflauf](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3269237705) SUCCESS (48 s), Job [19446434971](https://gitlab.com/dcgrosi/groteck-pruefstand/-/jobs/19446434971), 15/15 Satz- und Axiomabfragen ohne sorryAx. Erster [Prüflauf](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3269232871) FAIL (61 s): Nat-zu-Int-Typinferenz in endlicher Beispielzählung, 14 andere Axiomabfragen ohne sorryAx; korrigiert durch ausdrücklich typisierten Nat-Parameter und Int.ofNat. Originalfehlversuch erhalten. Kein erneuter Gesamtlauf oder Zusatzkauf.

Formal bestätigt: beide Inversen für ganzzahligen Paarschritt und Rahmen, Roll-Konjugation und beide Roll-Inversen, Kürzen beliebig vieler Zwischenrahmen per Induktion, Rekonstruktion des Anfangszustands aus dem Endrahmen (GroEndrahmenGenuegt), eindeutige Rückgewinnung der beiden Rahmenparameter im ganzzahligen Ein-Schritt-Modell, Differenzrekursion der rückwärts entfalteten Hilfsfolge, sechs konkrete modulare Differenzbild-Zählungen. Allgemeine endliche Faserzahl m²/gcd(m,fₙ) ist weiterhin schriftlich hergeleitet und separat rechnerisch geprüft, **noch nicht allgemein in Lean formalisiert**. Kein allgemeiner Rätselabschluss, keine kryptographische oder physikalische Freigabe. Quelltext auf GitLab öffentlicher Prüfzweig, kein Merge auf GitLab main oder neuer GitHub-CI-Lauf.

31.12.2026	15/15 GitLab-Lean-Axiomabfragen ohne sorryAx; allgemeine Faserzahl formal offen	Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-LEAN-3112
