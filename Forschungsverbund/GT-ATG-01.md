# GT-ATG-01 · Was lässt sich aus einem Halbumfang zurückgewinnen?

31.12.2026 · Dennis Christian Großer · GroTeck KiBi Spezial · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)  
Forschungsimpuls Dennis, Vergleich, Lean-Code und Kontrollrechnung mit ChatGPT. Unabhängige Prüfung, keine Neuheitsbehauptung.

## Ergebnis für das Seitenmodell

Drei markierte Punkte, nur die drei Seiten erlaubt, keine Hilfspunkte. Gesucht ist ein billigster zusammenhängender Baum. Für sortierte Längen a ≤ b ≤ c ≤ a+b sind die Kosten der drei Möglichkeiten a+b, a+c, b+c. Das Minimum L ist a+b. Für ein gemeinsames Bit ist das geometrische Vergleichsmaß H der halbe Umfang, bei kollinearen Punkten die Länge der Strecke.

**L − H = (a+b−c)/2.** Also H ≤ L ≤ 4H/3. Links herrscht Gleichheit bei c=a+b, rechts beim gleichseitigen Dreieck, denn 2c=a+b erzwingt a=b=c. Die Rechnung gilt auch für reelle Seitenlängen. Lean behandelt natürliche Zahlen mit verdoppelten Kosten und beweist die obere Schranke, ohne deren Gleichheitscharakterisierung zu formalisieren.

| Seiten | H | L | L−H |
|---|---:|---:|---:|
| 2,3,5 | 5 | 5 | 0 |
| 3,4,5 | 6 | 7 | 1 |
| 4,4,4 | 6 | 8 | 2 |

Der Rückweg von H zu L ist mehrdeutig. Als Zusatzangabe reicht die längste Seite c, denn L=2H−c. Für die Wahl konkreter Kanten braucht man noch deren Zuordnung. Gleich teure Bäume können verschieden sein.

## Gegenüberstellung

- Die Novemberfassung von Band 2 dokumentiert die Wahl aus zulässigen Verbindungen nach Kosten. [GroKleinsterExistiert](../GroUniversalformel.lean) sichert bei nichtleerer endlicher Liste und vorgegebenen natürlichen Kosten ein Minimum. Hier sind Kandidaten und Kosten explizit. Der neue Beweis berechnet den Wert direkt.
- GroZerlegung betrifft positive Summanden mit Summe unter 10¹¹. GroVerlustbehaftet zeigt einen mehrdeutigen Rückweg bei Quersummen. Das Dreieck liefert ein eigenes Beispiel für Informationsverlust, unabhängig von Modulo 9.
- [GroMengenerhaltung](../GroMengenerhaltung.lean) erhält Länge und Duplikatfreiheit bei disjunkten, jeweils duplikatfreien Listen. Ein geteilter Tensorindex ist kein solcher Listenverbund.
- [ATG, 11.12.](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) gibt im Korollar „Lower bound per copy“ unter Fehlerbedingungen eine asymptotische Untergrenze. Unser Seitenbaum ist eine zusätzliche Modellwahl. Ein positiver Abstand widerlegt die Schranke nicht und sagt nichts über die optimale Tensorrealisierung.
- [Lean-Umfang 382](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/382.md) nennt unter anderem Schanuel. Die Comparator-Aussagen decken die allgemeinen Tensorschranken nicht ab. [Umfang 385](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/385.md) dokumentiert einen abweichenden Beal-Beweis. Die Hauptresultate der drei Begleitarbeiten einschließlich des simultanen adelischen Vergleichs sind dort ausgenommen. Keine Aussage über das Fehlen einzelner Hilfssätze. OpenAI-Lean wurde hier nicht neu gebaut.

## Prüfweg

[GroATG01.lean](../GroATG01.lean) · [Lauf 157](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52959975283) · Commit 0be9ad95866cf711a841578d3ad729530314c43c

GitHub Actions #157 erfolgreich. Im Job 163970172658 wurden die fünf neuen und vier referenzierten Sätze per #print axioms geprüft. Kein sorryAx. Die beiden allgemeinen neuen Sätze verwenden propext, Classical.choice und Quot.sound, die drei Beispiele keine Axiome.

Unabhängige Python-Kontrolle aller 89 625 sortierten Tripel mit Seiten 1 bis 100 und Dreiecksungleichung, darunter 2 500 gestreckte und 100 gleichseitige. Keine Abweichung.

```python
from itertools import combinations_with_replacement
total = flat = equal = 0
for a,b,c in combinations_with_replacement(range(1,101),3):
    if c > a+b: continue
    L = min(a+b,a+c,b+c)
    P = a+b+c
    assert 2*L-P == a+b-c
    assert (2*L == P) == (a+b == c)
    assert 3*L <= 2*P
    assert (3*L == 2*P) == (a == c)
    total += 1
    flat += (c == a+b)
    equal += (a == c)
print(total, flat, equal)
```

## Anschluss an den exakten Tensorfall (Herleitung auf Papier)

Jeder der drei Bäume liefert für ein Bit eine exakte Konstruktion. Am mittleren Knoten B der Kette A–B–C treffen zwei unabhängige Indizes i,j aus {0,1} zusammen. Auf den Basisvektoren definiere die lineare Abbildung eᵢ ⊗ eⱼ ↦ δᵢⱼ eᵢ. An den Enden bleibt die Identität. Aus der Summe über i,j bleiben genau die Terme 000 und 111 mit Koeffizient eins. Die Abbildung hat ganzzahlige Einträge, beide Fehler sind null. Durch Umbenennung gilt das für jede Wahl des mittleren Knotens.

Damit ist L ein erreichbarer Aufwand für diese Konstruktion. Die ATG-Untergrenze H und diese obere Schranke fallen im gestreckten Fall zusammen. Offen bleibt hier, ob allgemeinere Netzwerke oder gemeinsame Verarbeitung vieler Kopien den Abstand beim echten Dreieck verringern. Die Tensorabbildung ist kein Bestandteil des Lean-Laufs.
