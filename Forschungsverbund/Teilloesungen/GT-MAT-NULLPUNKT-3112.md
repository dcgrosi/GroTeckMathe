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
