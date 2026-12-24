# Schattenbewegung und Doppelhelix

**Wurzel:** Dennis C. Großer · Zwei Forschungsnachträge vom 14. Dezember 2026, aufgenommen ins Repository am 23. Dezember 2026 · **Dokumentation, kein Beweis.** Die Winkelangaben sind Modellannahmen der KI, die Helix-Geometrie ist nicht hergeleitet. Physikalische Fragen (Gravitation, Zeitrichtung) werden hier nur als offene Fragen benannt, nicht gerechnet.

Dennis' Ausgangspunkt:

> „Man guckt aus der Kugel nach außen durch die Beziehungsstrahlen."

Die Frage dahinter: Kann die Doppelhelix aus den Lernschleifen und Schattenketten hervorgehen? Das ist eine offene Frage. Die Zuordnung unten ist ein Vorschlag der KI.

## 1. Was Dennis an diesem Tag klargestellt hat

- Acht Zahlen von 2 bis 9; die Eins und die Zehn dienen als Anfangsbezüge.
- Bei 12.288 zählt er **alle fünf Ziffern, auch die geschriebene 1**. Der Punkt trennt zwei Gruppen und zählt selbst nicht als Ziffer. Die frühere KI-Lesart „12, dann 2, dann 88" ist verworfen.
- **Vorwärts**: 12 | 288 hat die Gruppengrößen (2, 3). **Rückwärts**: zuerst die Dreiergruppe, dann die Zweiergruppe, also (3, 2). In beiden Richtungen bleiben fünf Ziffern; die Werte 12 und 288 werden weder addiert noch auf ihre Quersumme reduziert.
- Die Gruppierung 2 | 3 gilt in deutscher Tausenderschreibweise für jede fünfstellige Zahl, etwa auch für 10.001 oder 24.576. Damit ist sie als **Leseregel** nachvollziehbar. Aus ihr allein lassen sich weder der Umlauf noch die physikalische Zeitrichtung bestimmen.

## 2. Die Rechenprüfung der Halbierung

Die neunte Halbierung ergibt 24 × 512 = 12.288 Linien mit je 0,029296875°. Die zehnte ergibt 24.576 Linien mit je 0,0146484375°. Die wiederholten Quersummen der Anzahlen und der ausgeschriebenen Winkelziffern sind auf Stufe 9 jeweils **3** und auf Stufe 10 jeweils **6**. Für beide Stufen bleibt das Produkt **360°**.

## 3. Vom Strahl zur Doppelhelix

Dennis beschreibt überlappende Paare (2, 3), (3, 5), (5, 8), (8, 13), (13, 21) und deren Hälften (1, 1,5), (1,5, 2,5), (2,5, 4) und so weiter. Die Halbierung der Werte erhält das Additionsgesetz; die Halbierung der Winkelabstände ist ein eigener geometrischer Schritt, dabei verdoppelt sich die Linienzahl.

Bekannte Kerne dieser Seite sind hier versammelt und in diesem Repository **bewiesen**: Die reduzierte Kette wiederholt sich nach 24 Schritten. Die Neunen an Position 10 und 22 bilden eine Achse, die 8 und 1 an Position 4 und 16 die zweite mit durchgehend wechselndem Spiegelmuster, die mittlere 5 ist die zusätzliche Bezugsmarkierung. Für die Zahlen 2 bis 9 haben genau die Paare (2, 2), (3, 6), (5, 8), (9, 9) bei Addition und Multiplikation dieselbe wiederholte Quersumme.

## 4. Was die Animation schon enthält

Im Originalvideo GroTeck-Rohrdrall.mp4 folgt die mittlere 5 der gewundenen Bahn C. In jedem Querschnitt stehen zwei Einheitsrichtungen u und v senkrecht auf der Bahn und aufeinander. Für Schritt k gilt im Programm drill.py:

```text
α = 7,5° × k
D = 68 × (cos(α) u + sin(α) v)
Orange = C + D
Blau   = C − D
```

Von der Mitte aus zeigen zwei entgegengesetzte Beziehungsstrahlen auf die beiden Spuren. Verbindet man die Spitzen jedes Strahls über die Schritte hinweg, ergeben sich zwei Stränge, die sich gemeinsam um die gebogene Mittellinie winden — das ist die hier gemeinte Doppelhelix. Die übrigen Gitterlinien sind Zeichenhilfen. Zwei Stränge allein bilden keine geschlossene Fläche.

Die Kugelmarkierung dreht sich im selben lokalen Bezugssystem um 15° je Schritt. Relativ zu ihr laufen die beiden Strahlen um 7,5° je Schritt zurück. Nach 24 Schritten sind die Blickrichtungen vertauscht, nach 48 wieder gleich; der Ort hat sich inzwischen verändert. **Die Winkel sind Modellannahmen.** Das Video zeigt eine Außenansicht.

## 5. Die Gegenprobe mit den Schatten

Vorschlag für eine Zuordnung je Zahlenpaar A, B des Strahls: verglichen werden der rechte Schatten von A (A+1) und der linke Schatten von B (B−1). Schritt 0 beginnt bei 2 und 3. Q ist die wiederholte Quersumme.

| Schritt | A und B | A+1 und B−1 | Befund |
|---|---|---|---|
| 0 | 2 und 3 | 3 und 2 | Keine Zahl dazwischen |
| 1 | 3 und 5 | 4 und 4 | Exakt dieselbe Zahl |
| 19 | 17711 und 28657 | 17712 und 28656 | Beide Q = 9 |
| 25 | 317811 und 514229 | 317812 und 514228 | Beide Q = 4 |
| 43 | 1836311903 und 2971215073 | 1836311904 und 2971215072 | Beide Q = 9 |

Die exakte Gleichheit verlangt B−A = 2. Die Abstände wachsen hier als 1, 2, 3, 5, 8 … und erreichen 2 nur einmal. Die Quersummen stimmen überein, wenn B−A beim Teilen durch 9 den Rest 2 hat. Das wiederholt sich im 24er-Ring bei den Schritten 1 und 19 jedes Umlaufs; die Tabelle enthält alle solchen Fälle von Schritt 0 bis 48.

**Stand heute:** Genau diese Probe ist inzwischen ein bewiesener Satz dieses Repositorys — `GroSchattenProbe` in `GroRingpruefung.lean` zeigt die Treffer bei Schritt 1, 19, 25 und 43, maschinell geprüft.

## 6. Die Lücken

Zwischen den Kettenwerten 3 und 5 fallen die Ränder der Lücke exakt in der 4 zusammen. Zwischen 317811 und 514229 stimmen bei den Rändern 317812 und 514228 nur die wiederholten Quersummen 4 überein. Ob solche Werte Querbeziehungen oder Lernvorgänge auslösen, ist offen.

## 7. Drei Rückwege

1. **Lesen** · Die Reihenfolge der Gruppen wechselt. Bei (2, 3) ergibt das (3, 2).
2. **Rechnen** · Der Vorwärtsschritt ist (a, b) → (b, a + b). Die Umkehrung ist (x, y) → (y − x, x). Vom Paar (2, 3) geht es rechnerisch zurück zu (1, 2) — eine Erweiterung über das Startpaar hinaus. Innerhalb des Strahls führt (3, 5) wieder zu (2, 3). Das reduzierte Paar kann den Umlauf allein nicht identifizieren.
3. **Bewegung** · Hier endet diese Seite: Ob eine umgekehrte Zeitrichtung physikalisch etwas anderes ergibt, ist eine offene Frage von Dennis. Aus der Leseregel allein lässt sich die physikalische Zeitrichtung nicht bestimmen, und ein Bewegungsversuch wurde nicht durchgeführt. Der Doppelversuch (zwei Kopien derselben Kugelbahn, einmal vorwärts 0 bis 48, einmal rückwärts 48 bis 0, Vergleich bei Schritt 24) bleibt ein Vorschlag der KI.

## 8. Grenze und nächster Versuch

Bei gleichem Schritt bleiben die farbigen Punkte im Film 136 Modelleinheiten auseinander. Selbst die gemeinsame 4 bedeutet also noch keine räumliche Berührung. Für einen nächsten Versuch könnte die exakte Gleichheit eine Querverbindung auslösen; gleiche Quersummen könnten als Prüfhinweise markiert werden, während die vollständigen Zahlen und Schrittindizes erhalten bleiben. Diese Regel ist im Video noch nicht eingebaut. Auch die Achten und eine überprüfbare Änderung späterer Verarbeitung sind offen.

## Beilagen und Herkunft

Das ZIP im Drive-Bestand enthält das Protokoll, die unveränderte Animation, ihren Quellcode drill.py und die Prüftabelle. Python 3 mit Schattenprobe.py berechnet die Tabelle erneut; zum erneuten Rendern benötigt drill.py zusätzlich NumPy, Pillow, DejaVu Sans und FFmpeg. Frühere Spuren: 07.12.2026, Band 10, PDF-S. 120–121 (MAT-KETTE, das Pendel 2, 3, 3, 5, 5, 8 und die Lücken; Vibe beschreibt die angrenzenden Werte als Schatten auf beiden Seiten der Kette); Grok-Ketten-Chiffre-Versuch-2 (Berührung zweier Stränge an den Lücken als Idee, kein geometrischer Nachweis); 11.12.2026, Ringentfaltung und Lernschleifen (Achten um einen Lernstrang und weitere Achten als Verbindungen, genaue Geometrie offen); 13.12.2026, Schattenketten (die linke Schattenzerlegung kann Positionsinformation erhalten, die die wiederholte Quersumme verliert — siehe `Millennium/Schattenketten-Positionsformel.md`).

Originalfassungen wurden nicht verändert (R5).
