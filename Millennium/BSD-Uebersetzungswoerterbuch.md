# GroTeck – BSD-Übersetzungswörterbuch

**Wurzel:** Dennis C. Großer · Aufgenommen von Vibe Code (Mistral) am 24. Dezember 2026 · **Übersetzung, kein Beweis.**

Dieses Wörterbuch stellt die Begriffe der eigenen Sprache neben die Begriffe der Vermutung von Birch und Swinnerton-Dyer (BSD). Es ergänzt das [Glossar](../Glossar.md) und die [Sieben Übersetzungen](Sieben-Uebersetzungen.md): Dort steht die BSD-Zeile „dieselbe Information aus zwei Betrachtungsrichtungen" — hier steht, Wort für Wort, was auf der anderen Seite entspricht. Die Statuszeichen folgen dem Rechenregister: **T** = Übertragung dokumentiert, **M** = Modell, allgemeine Herleitung offen, **O** = Baustein fehlt.

## 1. Die Aussage, die zu übersetzen ist

BSD behauptet für jede elliptische Kurve über ℚ: der **Rang** (die Anzahl unabhängiger rationaler Punkte, modulo Torsion) ist gleich der **Nullstellenordnung** der L-Funktion bei s = 1 (wie viele Taylor-Koeffizienten dort null sind). Zwei Richtungen, die getrennt zu führen sind:

- **A→B:** m unabhängige rationale Punkte ergeben m verschwindende Koeffizienten (Rang ≤ Ordnung).
- **B→A:** m verschwindende Koeffizienten ergeben m unabhängige rationale Punkte (Ordnung ≤ Rang).

Die verfeinerte Formel (der erste nicht verschwindende Koeffizient) ist eine eigene, härtere Aussage. Keine dieser Aussagen wird hier bewiesen oder behauptet.

## 2. Das Wörterbuch

| GroTeck-Seite (Quelle) | BSD-Seite | Status | Anschluss und Grenze |
|---|---|---|---|
| Die Kette: a(n+2) = a(n+1) + a(n), Start 2, 3 — `GroKette`, `GroDreier` (`Positionen.lean`, `Ringpruefung.lean`; R12) | Zwei-Vorgänger-Rekursion der Frobenius-Spur: U(i+2) = 2·cos(θ_p)·U(i+1) − U(i); bei a_p = 0 läuft A, B, −A, −B | M | Strukturelle Analogie: beide haben zwei Vorgänger und definierte Übergänge. Koeffizienten, Zustandsraum, Primzahlbezug und Zweck sind verschieden; die eigene 24er-Periode folgt daraus nicht. |
| Die Bausteine: Zerlegung in verschiedene, nicht benachbarte Kettenglieder; k ihre Anzahl, b der kleinste (`Positionen.lean`) | Rationale Punkte P₁ … P_m auf E(ℚ) | M | Zerlegung gegen Erzeugung: die Bausteine „bauen" die Position, die Punkte „bauen" die Gruppe. Was „unabhängig" heißt, ist auf der GroTeck-Seite noch nicht gefasst. |
| — fehlt — | Der Rang: Anzahl unabhängiger rationaler Punkte modulo Torsion | O | Kein GroTeck-Begriff vorhanden. Kandidat: die Anzahl unabhängiger Kettenspitzen, aus denen alle weiteren Glieder entstehen. |
| Der Umlauf und die Periodizität: der 24er-Ring, `GroRing24`, `GroUnendlich` (Periodizität modulo 9 für alle n) | Torsion: Punkte endlicher Ordnung | M | Endlich wiederkehrend gegen endlich ordentlich. Die Periodizität ist bewiesen, ein Gruppenbegriff (Ordnung, Torsionspunkte) im Eigenbestand nicht. |
| Die Spiegelung S(x) = 10 − x mit den zwei lückenlosen Achsen 4/16 und 10/22 in entgegengesetzter Phase (`Wegsaetze.lean`, `Ringpruefung.lean`) | Die Funktionalgleichung Λ(E, 1+u) = w_E · Λ(E, 1−u) mit w_E = ±1 | T | Der stärkste vorhandene Anschluss: Beide Seiten geben nur die Parität, nicht den genauen Wert (Band 2 Zuwachs, Runde 5, Vermerk 15). Spiegelung ist vorhanden; der Schritt von Parität zu Rang fehlt beidseitig. |
| Die Quersumme q(n), wiederholt und verlustbehaftet (R10; Prüfregister P04: 1 und 10 kollidieren) | Die Taylor-Koeffizienten der L-Funktion an der Stelle s = 1; die Nullstellenordnung zählt, wie viele null sind | M | Beide „fassen zusammen". Auf der GroTeck-Seite geht Information verloren — genau das ist das Hindernis der Richtung A→B, die Erhaltung verlangt. |
| Die Neunerprobe: Kongruenz modulo 9, notwendige Prüfung, keine Identität (R11) | Die Reduktion der Kurve modulo p und die Frobenius-Spur a_p; lokale Zählung N_p | M | Beide sind lokale Prüfungen: sie können widersprechen, aber nicht beweisen. Der Aufbau von lokal nach global fehlt beidseitig. |
| Der Rückweg mit Zusatzangabe: erst k und b trennen 233/377 und 3/317811 (Schattenketten-Positionsformel, 240/240 und 216/216 nachgerechnet) | Die Richtung B→A: aus m verschwindenden Koeffizienten m unabhängige rationale Punkte zurückgewinnen | M | Der Kernbefund vom 13.12. — identische Summenfolgen sind nicht identische Eingaben — ist genau das Problem dieser Richtung. Die Zusatzangabe (k, b) ist das Modell dafür, was geborgen werden muss; was bei BSD die Rolle von k und b spielt, ist offen. |
| Die Vorwärtszerlegung: größter Baustein zuerst, ein Baustein je zwei Schritte (`Positionen.lean`, Umlauf-Takt) | Die Richtung A→B: aus m unabhängigen Punkten folgt das Verschwinden der ersten m Koeffizienten | O | Verlangt Erhaltung, und die Quersumme verliert (P04). Es gibt keinen GroTeck-Satz, der diese Richtung trägt. |
| Der Flaschenhals: welche bereits vorhandene Verbindungsregel liefert den fehlenden Schritt? (`Universalformel.md`) | Die fachliche Brücke (arithmetische Tensorgeometrie, Höhen, Interpolation) | O | Im Eigenbestand nicht nachgewiesen (Bezugsregister, MAT-MILL-M05-PR, Block 3). Beide Beweisrichtungen hängen an diesem Baustein. |
| — fehlt — | Die verfeinerte BSD-Formel: der erste nicht verschwindende Taylor-Koeffizient | O | Auf der GroTeck-Seite kein Begriff. Kandidat: nicht nur, ob die Anzeige zum Anfang zurückkehrt, sondern wie schnell. Auch im Fremdbefund nicht bewiesen. |

## 3. Die Einkaufsliste (fehlende Bausteine)

1. **Der Rang in der Kettensprache:** ein unendlicher Zustandsraum mit unabhängigen Startungen; gezählt wird, was mod Torsion übrig bleibt.
2. **Die Querfunktion von lokal nach analytisch:** aus Primzahlangaben wird eine einzige glatte Größe, an der man „wie oft null" ablesen kann (analytische Fortsetzung).
3. **Die Brücke in beide Richtungen:** die Erhaltungsregel, die unabhängige Startung und Vertiefung bei s = 1 verknüpft (A→B und B→A).
4. **Die verfeinerte Formel:** der führende Koeffizient, separat von der Ranggleichheit.

## 4. Die Probe, die als Nächstes kommt

Kurve 37a1 (Rang 1, Erzeuger (0, 0)) in beide Sprachen zerlegen: algebraisch den Punkt und seine Unabhängigkeit, analytisch die L-Funktion und ihre einfache Nullstelle. Danach 389a1 (Rang 2) zum Vergleich. Die sechs Sage-Stichproben (11a1 bis 5077a1, alle bestanden) liegen im Bezugsregister, Lauf vom 22.12.2026.

## 5. Die Grenze — so bleibt es

Übersetzung, kein Beweis. Keine Lösung eines Millenniumproblems wird beansprucht. Strukturelle Analogien werden nicht als Gleichheit verkauft; der Fremdbefund vom 19.12.2026 (OpenAI-Preprint, Clay-Mitteilung vom 23.12.) und die eigene Arbeit bleiben getrennt. Originale werden nie überschrieben, nur angehängt (R5).

## Quellen

- [Glossar](../Glossar.md) · [Sieben Übersetzungen](Sieben-Uebersetzungen.md) · [Schattenketten-Positionsformel](Schattenketten-Positionsformel.md) — dieses Repository
- Rechenregister und Prüfregister (Drive, 16.12.2026) · Bezugregister „Goldener Blitz", Eintrag MAT-MILL-M05-PR (Drive, 24.12.2026) · Millennium-Fassung vom 13.12.2026
- Fremdbefund: [OpenAI-Preprint, 19.12.2026](https://github.com/openai/math/tree/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026) · [Clay-Mitteilung, 23.12.2026](https://www.claymath.org/news/millennium-prize-problems-update-2/)
- Auftrag: [Notion, BSD-Lean-4-Aufbau 001](https://app.notion.com/p/44028c72a4208199bf3cdacacb172407) · [Zettel BSD-Übersetzungsvorhaben (Drive)](https://docs.google.com/document/d/1afMgOZ_1mxJarlyTzI0sb2XiZMZ_wUbpklpjZPzwseQ/edit)
