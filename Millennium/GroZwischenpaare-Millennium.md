# GroZwischenpaare-Millennium — Goldener Blitz: Zwischenpaare und die sieben Aufgaben

**Wurzel:** Dennis C. Großer · **Quelle:** Forschungsnachtrag „Goldener Blitz | Zwischenpaare und sieben Millenniumsprobleme" vom 13.12.2026 (Drive, Ordner 04_Millennium; dazu „Neue Erkenntnis · Der Rückweg über die Zwischenpaare" und das Bezugregister vom selben Tag) · **Aufgenommen ins Repository:** 24. Dezember 2026

**Ampel:** Status = Bericht wortgetreu zusammengetragen, keine neue Rechnung · Nächster Schritt = offene Blitz-Frage: liefert eine erhaltene Schattenlinie den benötigten Anfang ohne Zusatzspeicher? · Wartet auf = nichts

Motto: So wenig wie nötig, so viel wie benötigt.

## Herkunft der Aussagen [B]

Im Gespräch beschreibt Dennis den Bezug als **links oder rechts am Unterschied anliegend**. Er fordert, die Zwischenpaare einzubeziehen, die Primzahlkette zwischen die Ketten zu legen und Außen- und Innenkette über Lernschleifen in Form von Achten zu verbinden. Die Schattenketten sollen den Rückweg tragen. Das ist eine sinngemäße Wiedergabe; die genaue räumliche Verknüpfung bleibt offen.

Wortlaut aus dem Forschungszusatzband, PDF-S. 509: **„Eigentlich klebt die Bezug entweder am linken Unterschied oder am rechten Unterschied."**

## Gesucht → Gegeben → Formel

Gesucht ist zuerst die Unterscheidung der beiden Spuren, danach die vollständige Rückgewinnung der Eingabe — das sind zwei verschiedene Ziele. Gegeben ist die Kette ab Position 1 mit 2 und 3. C = F(A,B) wird hier als Addition benachbarter Hauptglieder ausgeführt; die direkte Quersumme addiert die Dezimalziffern einmal, die Endquersumme wiederholt den Schritt bis zu einer Ziffer.

[P] Die rechte Schattenzahl des Folgeglieds ist dessen Originalwert plus eins. Die ersten Quersummen in der Reihenfolge linker Schatten, Hauptwert, rechter Schatten — und dieselben drei Angaben für das Folgeglied — wurden neu aus der Kette berechnet:

- Position 2504: 2412, 2413, 2414 | 2419, 2420, 2421
- Position 2648: 2412, 2413, 2414 | 2419, 2420, 2412

Die Endquersumme der letzten Spalte ist beide Male 9. Die erste Quersumme unterscheidet die Fälle bereits.

## Der ausgelassene Bezug

Prüfvorschrift: Ziffern a, b, c, d einer Quersumme als geordnete Paare lesen, jedes Paar durch seine exakte Summe darstellen:

- 2421 → (2,4)·(4,2)·(2,1) → 6·6·3 → 15 → 6
- 2412 → (2,4)·(4,1)·(1,2) → 6·5·3 → 14 → 5

[P] Die frühere Auswertung verwendete nur die äußeren Summen 6 und 3. **Die mittlere Summe unterscheidet 6 von 5.** Auch das gerichtete letzte Paar hätte bereits genügt. Die mittlere Summe ist eine mögliche Ergänzung, kein nachgewiesenes einzigartiges Minimum. Bei der Summe aller drei Paarsummen werden die inneren Ziffern zweimal verwendet (a + 2b + 2c + d) — eine andere Messung als die einfache Quersumme.

## Rückweg und Gegenprobe

[P] 1512 → (1,5)·(5,1)·(1,2) → 6·6·3 — dieselbe Paarsummenfolge wie 2421. Ein konstruierter Gegenfall zur allgemeinen Regel, kein behaupteter Fund an einer Kettenposition.

[M] Eine hinreichende Zusatzangabe ist die **erste Ziffer**: Bei bekannten Summen s₁, s₂, s₃ gilt b = s₁ − a, c = s₂ − b, d = s₃ − c. Ab 2 mit 6, 6, 3 ergibt 4, 2, 1; ab 1 dieselben Summen 5, 1, 2. Die Richtung muss bekannt bleiben. Funktioniert in jeder Länge, solange die Paarsummen vollständig erhalten sind.

[P] Vollständige Gegenprobe: Ziffern 2 bis 9 → 4096 Eingaben, nur 1695 verschiedene Summenfolgen; **mit der ersten Ziffer sind alle 4096 unterscheidbar.** Mit 1 als möglichem Anfang: 6561 Eingaben → 2465 Summenfolgen, mit erster Ziffer 6561.

## Ring, Primzahlen und Goldener Schnitt

[P] Das geordnete Paar der Endquersummen benachbarter Hauptwerte hat **24 Positionen**; mit der Endquersumme der Bausteinanzahl des linken Schattens ergeben sich **72 unterscheidbare Anzeigen** innerhalb eines Umlaufs. Die Anzahl steigt nach 24 Schritten um 12, nach 72 um 36. Reduktionsweg und absoluter Umlauf bleiben gesonderte Informationen.

[P] Primzahlen strikt zwischen den Hauptwerten 2, 3, 5, 8, 13, 21, 34, 55, 89: **0, 0, 1, 1, 2, 3, 5, 7** (von 55 bis 89: 59, 61, 67, 71, 73, 79, 83). Die Fortsetzung mit acht ist widerlegt.

[P] Die Quotienten benachbarter Hauptwerte streben gegen den Goldenen Schnitt; bei den um eins verschobenen Schattenlinien ist der Grenzwert gleich. Die geometrische Versetzung, die 90-Grad-Drehung und das Verbinden der Achten sind damit **nicht hergeleitet**; aus 72 Positionen folgt ohne zusätzliche Zuordnung kein Winkelmaß.

## Die sieben Aufgaben im Gegenvergleich

Prüfmaßstab aus Band 2, PDF-S. 543 und 563–564: Welche Beziehung trägt die Aussage, und bleibt die Fachbedeutung bei der Rückübersetzung erhalten?

| Aufgabe | Gegenvergleich |
|---|---|
| P vs NP | Paarsummen plus Startziffer erlauben einen Rückweg mit einer Subtraktion je weiterer Ziffer; für fest begrenzte Ziffern wächst der Aufwand linear. Offen: allgemeiner Beweis zur effizienten Entscheidung beliebiger Probleme aus NP; das Beschaffen der Zusatzangabe gehört zum Aufwand |
| Riemann | Gleiche äußere Summen lassen mehrere innere Verläufe zu; die Primzahlzählung liefert keinen Nachweis zur Nichtnegativität der Li-Koeffizienten; eine Herleitung, die die kritische Gerade voraussetzt, wäre zirkulär |
| Navier–Stokes | Wiederkehrende Anzeigen und steigende Bausteinzahl vertragen sich; Wiederkehr begrenzt allein keine innere Größe; globale Kontrolle der 3D-Strömung oder ein gültiger Gegenfall bleibt offen |
| Yang–Mills | Die Differenz 1 der mittleren Paarsummen ist eine Zähldifferenz; keine Energiegröße mit positiver Massenlücke am Kontinuum konstruiert |
| Hodge | Nachbarpaare mit gemeinsamer Ziffer lassen sich zusammensetzen; für rationale Hodge-Klassen fehlt die allgemeine Darstellung durch algebraische Zyklen |
| Birch und Swinnerton-Dyer | Identische Summenfolgen können verschiedene Eingaben haben; für elliptische Kurven bleibt die Gleichheit von Rang und Verschwindungsordnung der L-Funktion zu beweisen |
| Poincaré | Ein Rückweg in einer Ziffernfolge zeigt keine Zusammenziehbarkeit aller geschlossenen Wege eines Raums; der von Perelman gelöste Fall bleibt die Kontrolle |

## Prüfstand und Quellen

**Der konkrete Unterschied ist lokalisiert; ein allgemeiner Rückweg aus geordneten, exakten Nachbarsummen mit bekanntem Anfang ist begründet. Keines der sechs offenen Millenniumprobleme ist dadurch gelöst.** Eine Rekonstruktion der Ziffern einer Quersumme stellt noch nicht die ursprüngliche große Zahl wieder her.

Fundstellen in der Quellenausgabe vom 12.12.2026: Band 2 S. 195–196, 543, 563–564 und 858 · Band 4 S. 124 und 563–564 · Millenniumsband S. 1–3 · Forschungszusatzband S. 25, 117–121 und 509–512.

## Rückwege

- Vorarbeit: [Schattenketten-Positionsformel.md](Schattenketten-Positionsformel.md) · [GroRingentfaltung.md](GroRingentfaltung.md)
- Diese Erkenntnis vom 13.12. ist die Quelle, aus der später die Ringentfaltung (elfte Lean-Einheit, 15 Sätze) formalisiert wurde.
- Bezugsregister vom 13.12. (Drive): Lesepfad zur Herleitung in Abschnitt 3 und 4, sieben fachliche Gegenproben in Abschnitt 6; Nachtrag 16.12. mit Rückwegen zur Mathematik und dem SHA-256-Duplikatabgleich (sieben Arbeitsfassungen unverändert wiedergefunden; der alte Löschvorschlag im Mathe-Index ist keine Freigabe).
