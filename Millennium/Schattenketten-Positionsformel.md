# Der goldene Blitz · Schattenketten und die sieben Millenniumsprobleme

**GroTeck · 13. Dezember 2026 · Eigenständige Forschungsnotiz zum Gespräch**

Die linke Schattenzerlegung bestimmt für die feste Kette die absolute Position. Erhalten bleiben müssen die Anzahl der Bausteine und der kleinste Baustein. Eine wiederholte Quersumme allein verliert die Information über den Umlauf.

## 1. Herkunft und Prüffrage

**Gespräch mit Dennis.** Die Frage ist, auf welcher Ebene eine Spur liegt und über welche Verbindung sie entstanden ist. Dennis wies auf die Schattenketten und auf die Versetzung im Goldenen Schnitt hin. Die Eins wird hier als Anfang behandelt.

**Vorhandener Bestand.** Band 2, PDF-S. 195–196, enthält das Universalprinzip. Band 2, S. 858 und 949–950, dokumentiert unter UP-P-008 die frühere KI-Gegenprobe zur Zerlegung von Zwischenzahlen. Band 4, S. 124 und 167, unterscheidet Zustandsfortschritt, Identität und Pfad. Der Forschungszusatzband, S. 120–121, enthält das Pendel und die Ausarbeitung der Schattenketten durch Vibe, S. 511–512 die Ringentfaltung. Der Satz von Zeckendorf ist bekannte Mathematik.

**Neue Herleitung der KI in diesem Gespräch.** Die unten stehende Positionsformel und ihre Anwendung auf die sieben Prüfpfade sind eigene Folgerungen aus diesen Angaben. Sie sind keine wörtlichen Originalaussagen von Dennis. Die räumliche Drehung und eine Kopplungsregel werden hier nicht vorausgesetzt.

## 2. Gesucht → Gegeben → Formel

**Gesucht** ist die genaue Position n ab dem ersten Kettenglied 2, einschließlich des Umlaufs.

**Gegeben** sind a₁ = 2, a₂ = 3 und die Verbindung C = F(A,B) mit der im Bestand ausdrücklich gewählten Addition. Also gilt aₙ₊₂ = aₙ₊₁ + aₙ. Die linke Schattenzahl ist Lₙ = aₙ − 1. Als Anfangsbaustein für deren Zerlegung dient a₀ = 1. Die Nummerierung ab Position 1 verschiebt die frühere Zählung ab Index 0 um eins.

**Rechenweg.** Zerlege Lₙ in verschiedene, nicht benachbarte Glieder der Liste 1, 2, 3, 5, 8, … . Dazu jeweils den größten passenden Baustein abziehen. Es sei k ihre Anzahl und b der kleinste Baustein. Dann gilt

- b = 1 ergibt n = 2k − 1.
- b = 2 ergibt n = 2k.

**Begründung.** Die ersten Schatten sind 1 und 2. Aus der Addition folgt Lₙ₊₂ = aₙ₊₁ + Lₙ. Beim Schritt um zwei kommt genau ein Baustein vor die vorhandene Zerlegung. Deren größtes Glied ist aₙ₋₁. Das Glied aₙ dazwischen bleibt frei. Die Darstellung bleibt damit zulässig und der kleinste Baustein bleibt unverändert. Von den beiden Startfällen aus folgt die Formel für alle Positionen. Nach 24 Schritten sind es genau zwölf Bausteine mehr.

**Rückweg.** Bei bekannter Position n erhält man die Zerlegung durch Rückwärtsgehen in Zweierschritten ab aₙ₋₁ bis 1 oder 2. Die Summe plus eins gibt den Hauptwert zurück. Der Umlauf ist die aufgerundete Zahl n/24. Der Platz im Umlauf ist 1 + Rest von (n−1) bei Division durch 24.

## 3. Gegenproben und Reichweite

- 233 und 377 haben beide die Quersumme 8 und beide die reduzierte Schattenzeile (7,8,9).
- 232 = 144 + 55 + 21 + 8 + 3 + 1. Sechs Teile, kleinster Teil 1, also Position 11.
- 376 = 233 + 89 + 34 + 13 + 5 + 2. Sechs Teile, kleinster Teil 2, also Position 12.
- Die Werte 3 und 317811 belegen beide Platz 2, einmal im ersten und einmal im zweiten Umlauf. Ihre linken Schatten 2 und 317810 haben 1 bzw. 13 Bausteine, beide mit kleinstem Teil 2. Die Positionsformel ergibt 2 und 26.

**Prüfung auf Entfernbarkeit.** Ohne b scheitert die Trennung von 233 und 377. Ohne k scheitert die Trennung von 3 und 317811. Das belegt, dass innerhalb dieser Darstellung beide Angaben gebraucht werden. Für ein globales Minimum über alle Codierungen müsste das Aufwandsmaß K festgelegt sein.

**Grenze.** Bei bekanntem Start und exaktem Hauptwert ist die Position schon durch die streng wachsende Kette bestimmt. Die Zerlegung liest vorhandene Information aus. Wer nur die reduzierten Werte besitzt, kann daraus k nicht für beliebig viele Umläufe rekonstruieren. Primzahlmerkmale, Drehungen und räumliche Versetzungen wurden für diesen Beweis nicht benötigt. Für beliebige Eingangsdaten ist die Positionsformel nicht belegt.

## 4. Abgleich mit den sieben Aufgaben

Die Arbeitsübersetzungen folgen dem Millenniumsband, PDF-S. 1–3, und den Prüfstellen im Zusatzband, S. 25 und 117–120. Die Einschätzung unten ist die heutige Gegenprüfung.

| Aufgabe | Was die Schattenprobe zeigt | Offene Grenze |
|---|---|---|
| P vs. NP | Für gültige Kettenglieder gibt es einen direkten Rückweg aus k und b. | Ein Verfahren für beliebige effizient prüfbare Entscheidungsprobleme folgt daraus nicht. Auch die Gewinnung von k und b zählt zum Aufwand. |
| Riemann | Gleiche reduzierte Muster können bei verschiedenen Ausgangszahlen auftreten. | Die im Bestand geforderte Nichtnegativität aller Li-Koeffizienten folgt aus der Positionsformel nicht. |
| Navier–Stokes | Ein Muster kehrt wieder, während die Anzahl der Teile wächst. | Wiederkehr allein kontrolliert keine Wirbelstärke. Es fehlt eine globale Abschätzung oder ein zulässiges Gegenbeispiel. |
| Yang–Mills | Der Zuwachs ist in diesem Zählsystem genau ein Teil pro zwei Schritte. | Das ist keine Energie. Konstruktion der Theorie und positive Masselücke im Kontinuum bleiben offen. |
| Hodge | Für diese Schatten ist die Zerlegung in erlaubte Glieder bewiesen. | Bei rationalen Hodge-Klassen fehlt die allgemeine Darstellung durch algebraische Zyklen. |
| Birch und Swinnerton-Dyer | Position und Schattenzerlegung lassen sich auf dieser Kette in beide Richtungen übersetzen. | Für elliptische Kurven fehlt der entsprechende allgemeine Beweis der Ranggleichheit. |
| Poincaré | Ein geschlossener Verlauf der Anzeige kann zu einer fortschreitenden Kette gehören. | Rückkehr und Zusammenziehbarkeit sind getrennte Fragen. Der Satz ist durch Perelman gelöst. Hier liegt kein neuer Beweis vor. |

**Ergebnis.** Abgeschlossen ist die Positionsfrage im angegebenen Rechenmodell. Keine neue Lösung eines Millenniumproblems. Der konkrete nächste Test für jedes Gebiet ist zu benennen, welche Originalinformation bei der Übersetzung erhalten bleibt und wie man sie aus den zulässigen Eingabedaten gewinnt.

## 5. Prüfprotokoll

Die unabhängige Rechenprobe verwendete ganze Zahlen. Für die Positionen 1 bis 240 wurde jeder linke Schatten durch Abziehen des größten passenden Bausteins zerlegt und die Position zurückgerechnet. Alle 240 stimmten. Alle 216 mögliche Vergleiche mit der Position 24 Schritte weiter ergaben den Zuwachs 12. Der allgemeine Beweis steht in Abschnitt 2.

Im ersten Umlauf sind die 24 gerichteten Paare aus zwei aufeinanderfolgenden reduzierten Hauptwerten verschieden. Danach kehrt (2,3) zurück. Die Addition bestimmt das nächste Paar, daher wiederholt sich die Anzeige. Eine Zeile zeigt die Quersummen des linken Schattens, des Hauptwerts und des rechten Schattens.

| Position | Hauptwert | Schattenzeile | k | b |
|---:|---:|:---:|---:|---:|
| 1 | 2 | 1 · 2 · 3 | 1 | 1 |
| 2 | 3 | 2 · 3 · 4 | 1 | 2 |
| 3 | 5 | 4 · 5 · 6 | 2 | 1 |
| 4 | 8 | 7 · 8 · 9 | 2 | 2 |
| 5 | 13 | 3 · 4 · 5 | 3 | 1 |
| 6 | 21 | 2 · 3 · 4 | 3 | 2 |
| 7 | 34 | 6 · 7 · 8 | 4 | 1 |
| 8 | 55 | 9 · 1 · 2 | 4 | 2 |
| 9 | 89 | 7 · 8 · 9 | 5 | 1 |
| 10 | 144 | 8 · 9 · 1 | 5 | 2 |
| 11 | 233 | 7 · 8 · 9 | 6 | 1 |
| 12 | 377 | 7 · 8 · 9 | 6 | 2 |
| 13 | 610 | 6 · 7 · 8 | 7 | 1 |
| 14 | 987 | 5 · 6 · 7 | 7 | 2 |
| 15 | 1597 | 3 · 4 · 5 | 8 | 1 |
| 16 | 2584 | 9 · 1 · 2 | 8 | 2 |
| 17 | 4181 | 4 · 5 · 6 | 9 | 1 |
| 18 | 6765 | 5 · 6 · 7 | 9 | 2 |
| 19 | 10946 | 1 · 2 · 3 | 10 | 1 |
| 20 | 17711 | 7 · 8 · 9 | 10 | 2 |
| 21 | 28657 | 9 · 1 · 2 | 11 | 1 |
| 22 | 46368 | 8 · 9 · 1 | 11 | 2 |
| 23 | 75025 | 9 · 1 · 2 | 12 | 1 |
| 24 | 121393 | 9 · 1 · 2 | 12 | 2 |
| 25 | 196418 | 1 · 2 · 3 | 13 | 1 |
| 26 | 317811 | 2 · 3 · 4 | 13 | 2 |
| 49 | 20365011074 | 1 · 2 · 3 | 25 | 1 |
| 50 | 32951280099 | 2 · 3 · 4 | 25 | 2 |

Die letzten vier Zeilen zeigen die ersten beiden Plätze des zweiten und dritten Umlaufs.

## 6. Unabhängige Nachprüfung (23.12.2026)

Die Positionsformel wurde am 23.12.2026 mit einem eigenständig geschriebenen Prüfprogramm (exakte Großzahlen, da die Kette bis über 50 Stellen wächst) erneut geprüft:

- Alle 240 Positionen: Zerlegung des linken Schattens in verschiedene, nicht benachbarte Glieder mit dem größten-passenden-Verfahren, dann Rückrechnung über k und b — **alle 240 stimmten**.
- Alle 216 Umlauf-Vergleiche: Position + 24 Schritte ergibt genau **12 Bausteine mehr** — **alle bestätigt**.
- Zwei vorläufige Abweichungen des Prüfprogramms erwiesen sich als Fehler der Prüfung (zu kurze Zahlenleiter), nicht der Formel.

Das bestätigt das Prüfungsergebnis von Abschnitt 5 aus eigener Rechnung.
