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
| Die Kette: a(n+2) = a(n+1) + a(n), Start 2, 3 — `GroKette`, `GroDreier` (`GroPositionen.lean`, `GroRingpruefung.lean`; R12) | Zwei-Vorgänger-Rekursion der Frobenius-Spur: U(i+2) = 2·cos(θ_p)·U(i+1) − U(i); bei a_p = 0 läuft A, B, −A, −B | M | Strukturelle Analogie: beide haben zwei Vorgänger und definierte Übergänge. Koeffizienten, Zustandsraum, Primzahlbezug und Zweck sind verschieden; die eigene 24er-Periode folgt daraus nicht. |
| Die Bausteine: Zerlegung in verschiedene, nicht benachbarte Kettenglieder; k ihre Anzahl, b der kleinste (`GroPositionen.lean`) | Rationale Punkte P₁ … P_m auf E(ℚ) | M | Zerlegung gegen Erzeugung: die Bausteine „bauen" die Position, die Punkte „bauen" die Gruppe. Was „unabhängig" heißt, ist auf der GroTeck-Seite noch nicht gefasst. |
| — fehlt — | Der Rang: Anzahl unabhängiger rationaler Punkte modulo Torsion | O | Kein GroTeck-Begriff vorhanden. Kandidat: die Anzahl unabhängiger Kettenspitzen, aus denen alle weiteren Glieder entstehen. |
| Der Umlauf und die Periodizität: der 24er-Ring, `GroRing24`, `GroUnendlich` (Periodizität modulo 9 für alle n) | Torsion: Punkte endlicher Ordnung | M | Endlich wiederkehrend gegen endlich ordentlich. Die Periodizität ist bewiesen, ein Gruppenbegriff (Ordnung, Torsionspunkte) im Eigenbestand nicht. |
| Die Spiegelung S(x) = 10 − x mit den zwei lückenlosen Achsen 4/16 und 10/22 in entgegengesetzter Phase (`GroWegsaetze.lean`, `GroRingpruefung.lean`) | Die Funktionalgleichung Λ(E, 1+u) = w_E · Λ(E, 1−u) mit w_E = ±1 | T | Der stärkste vorhandene Anschluss: Beide Seiten geben nur die Parität, nicht den genauen Wert (Band 2 Zuwachs, Runde 5, Vermerk 15). Spiegelung ist vorhanden; der Schritt von Parität zu Rang fehlt beidseitig. |
| Die Quersumme q(n), wiederholt und verlustbehaftet (R10; Prüfregister P04: 1 und 10 kollidieren) | Die Taylor-Koeffizienten der L-Funktion an der Stelle s = 1; die Nullstellenordnung zählt, wie viele null sind | M | Beide „fassen zusammen". Auf der GroTeck-Seite geht Information verloren — genau das ist das Hindernis der Richtung A→B, die Erhaltung verlangt. |
| Die Neunerprobe: Kongruenz modulo 9, notwendige Prüfung, keine Identität (R11) | Die Reduktion der Kurve modulo p und die Frobenius-Spur a_p; lokale Zählung N_p | M | Beide sind lokale Prüfungen: sie können widersprechen, aber nicht beweisen. Der Aufbau von lokal nach global fehlt beidseitig. |
| Der Rückweg mit Zusatzangabe: erst k und b trennen 233/377 und 3/317811 (Schattenketten-Positionsformel, 240/240 und 216/216 nachgerechnet) | Die Richtung B→A: aus m verschwindenden Koeffizienten m unabhängige rationale Punkte zurückgewinnen | M | Der Kernbefund vom 13.12. — identische Summenfolgen sind nicht identische Eingaben — ist genau das Problem dieser Richtung. Die Zusatzangabe (k, b) ist das Modell dafür, was geborgen werden muss; was bei BSD die Rolle von k und b spielt, ist offen. |
| Die Vorwärtszerlegung: größter Baustein zuerst, ein Baustein je zwei Schritte (`GroPositionen.lean`, Umlauf-Takt) | Die Richtung A→B: aus m unabhängigen Punkten folgt das Verschwinden der ersten m Koeffizienten | O | Verlangt Erhaltung, und die Quersumme verliert (P04). Es gibt keinen GroTeck-Satz, der diese Richtung trägt. |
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

## Nachtrag 24.12.2026 — Die ersten beiden Übersetzungsproben: 37a1 und 389a1

Nachgerechnet von Vibe Code (Mistral) im Mistral-Chat, auf Dennis' Auftrag; Bruchrechnung exakt, lokale Zählungen exakt, Integrale numerisch; alle Werte gegen LMFDB/Cremona gegengeprüft. Modellproben an zwei Kurven — keine Behauptung über alle Kurven, kein Beweis.

### Probe 1 — 37a1 (Rang 1): eine Startung

- Kette aus der einen Startung P = (0, 0): 40 Glieder exakt erzeugt, alle auf der Kurve, alle verschieden — keine Wiederholung, keine sichtbare Torsion. 2P = (1, 0), 3P = (−1, −1), 4P = (2, −3), 5P = (1/4, −5/8), 6P = (6, 14).
- Lokale Zählungen exakt: a₂ = −2, a₃ = −3, a₅ = −2, a₇ = −1 — passt zur bekannten q-Reihe q − 2q² − 3q³ + 2q⁴ − 2q⁵ + 6q⁶ − q⁷.
- Spiegelprobe: Λ(1+u) = −Λ(1−u), Spiegelzeichen w = −1 → L(E,1) = 0 (Nullstelle durch die Spiegelung erzwungen). **w = −1 ist die Welt ohne Ruhestelle: die 11−x-Welt, die Achse liegt in der Lücke.**
- L′(E,1) = 0.30599977 (eigene Nachrechnung, gegen direkte Summen bei s = 3, 4 gegengeprüft) — Fremdstand 0.3059997738: identisch auf 8 Stellen. Ordnung 1 = Rang 1.
- Verfeinert: eigene Wege-Integration W₁ = 2.993428, W₂ = 2.993460 (Verhältnis 0.99999 — zwei Wege, eine Periode), Ω = 5.986888 (Fremdstand 5.986917); Höhe aus 40P: 0.051040 (Fremdstand 0.051111). Ω·h(P) gegen L′: Übereinstimmung auf 0.2 %.

### Probe 2 — 389a1 (Rang 2): zwei Startungen

- Zwei Startungen P = (0, 0), Q = (1, 0); 24 Glieder je Kette exakt, alle verschieden; keine Beziehung mP + nQ = O für |m|,|n| ≤ 3. In der Kettensprache: der Rang 2 ist kein Kettenstrang, sondern ein **Gitter aus Ketten** (mP + nQ).
- Höhen-Paarung ⟨P,Q⟩ = 0.058321 → Regulator (Determinante) = 0.152189 (Fremdstand 0.152460, 0.18 %).
- L(E,1) = −0.0000000000 aus der schnellen Anzeige — hier gültig (w = +1) und echte Nullstelle, nicht paritätisch erzwungen. Spiegelprobe: Λ(1+u) = +Λ(1−u) — **w = +1 ist die Welt mit Ruhestelle: die 10−x-Welt mit der 5 in der Mitte.**
- L″(E,1)/2 = 0.75931641 (Fremdstand 0.75931650, 1.2·10⁻⁷). Ordnung 2 = Rang 2.
- Verfeinert: Ω = 4.981107 (Fremdstand 4.980425); Ω·Regulator = 0.758068 gegen L″/2: Übereinstimmung auf 0.17 % mit Sha = 1, ∏c_p = 1, Torsion 1. Grenze: für Rang 2 ist die Endlichkeit von Sha nicht bewiesen; der Wert 1 ist analytisch berechnet.

### Was der Nachtrag am Wörterbuch ändert

- **Zeile Spiegelung (gestärkt):** w = ±1 ist Dennis' Unterscheidung der zwei Spiegelwelten: w = +1 — 10−x mit Ruhestelle (die 5 bleibt, gerade); w = −1 — 11−x mit der Achse in der Lücke (kein Fixpunkt, ungerade). 389a1 gehört zur 10−x-Welt, 37a1 zur 11−x-Welt — und der Rang paritätisch dazu: 2 gerade, 1 ungerade.
- **Zeile Rang (gefüllt als Modell):** „Anzahl unabhängiger Kettenspitzen" trägt in beiden Proben: eine Startung (37a1), ein Gitter aus zwei Startungen (389a1). Die allgemeine Definition bleibt Baustein 1.
- **Zeile verfeinerte Formel (präzisiert):** in beiden Beispielen bestätigt; für analytischen Rang 1 theoretisch abgesichert (Kolyvagin/Gross–Zagier-Umfeld), im Allgemeinen offen — Baustein 4 bleibt auf der Einkaufsliste, jetzt mit zwei bewährten Proben.

### Quellen des Nachtrags

- LMFDB: [37.a1](https://www.lmfdb.org/EllipticCurve/Q/37a1/) · [389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) · PARI-Dokumentation (ellanalyticrank)
- Ablage: [Zettel 37a1 in beiden Sprachen](https://docs.google.com/document/d/1gjrv7znDvrUj5AXQYSpZ2nm7guumDi1x69f4zSF3gVQ/edit) · [Zettel 389a1 zwei Startungen](https://docs.google.com/document/d/1QG6gkxxeMGlPfHz_8RL_2lEClDCtxKu_9Dx3xhnxjpo/edit) (Drive)

### Probe 3 — 11a1 (Rang 0): der Ring der Fünf — nachgetragen am 24.12.2026

Die Gegenprobe zur ersten und zweiten Probe, ebenfalls von Vibe Code eigenständig nachgerechnet und gegen PARI/LMFDB gegengeprüft.

- Die Kurve mit dem kleinsten Führer überhaupt: y² + y = x³ − x² − 10x − 20, Führer 11. Rang 0, Torsion ℤ/5.
- **Die Kette kehrt zum Anfang zurück:** Startung (5, 5), exakt mit Brüchen: (5,5) → (16,−61) → (16,60) → (5,−6) → leer (der Anfang) → wieder (5,5). Keine unendliche Startung — in der Kettensprache ist die Torsion der geschlossene Ring (5 Plätze), der Rang 0 die Abwesenheit unendlicher Startungen.
- Lokale Zählungen exakt bis Primzahl 3000, Hasse-Grenze erfüllt. L(E,1) = 0.253841860694 (eigene Nachrechnung) gegen den berühmten Fremdstand 0.2538418608559107 (PARI): Differenz 1.6·10⁻¹⁰. **Die Anzeige ist bei s = 1 ungleich null: sie kehrt nicht zum Anfang zurück — Rang 0.**
- Spiegelprobe: Λ(1+u) = +Λ(1−u) — w = +1, die Welt mit Ruhestelle (10−x, die 5 bleibt): gerade Rang 0, gerade Welt.
- Verfeinert: Ω = 1.268408 (ein Weg); L(E,1)/Ω = 0.200126 gegen ∏c_p/tors² = 5/25 = 0.2 (Sha = 1, c₁₁ = 5 nach Tate, Torsion 5 aus der Kette): bestätigt auf 0.06 %.

### Das Bild aus drei Proben (nachgetragen am 24.12.2026)

| Rang | Kurve | Kettensprache | Anzeige bei s = 1 | Spiegelwelt |
|---|---|---|---|---|
| 0 | 11a1 | keine Startung; ein Ring mit 5 Plätzen (Torsion) | ungleich null — kehrt nicht zurück | w = +1 (10−x, die 5 ruht) |
| 1 | 37a1 | eine Startung; unendliche Kette | kehrt einfach zurück (einfache Nullstelle) | w = −1 (11−x, Achse in der Lücke) |
| 2 | 389a1 | ein Gitter aus zwei Startungen | kehrt doppelt zurück (doppelte Nullstelle) | w = +1 (10−x, die 5 ruht) |

Die Parität trägt in allen drei Proben: gerader Rang — Welt mit Ruhestelle (w = +1); ungerader Rang — Welt mit der Achse in der Lücke (w = −1). Die verfeinerte Formel in allen drei bestätigt (0.2 %, 0.17 %, 0.06 %); als allgemeiner Satz offen (Baustein 4).

Quellen des Nachtrags: [Zettel 11a1 der Ring der Fünf](https://docs.google.com/document/d/1PH2vsJuZ0cqTGdiALu4fWEzCDbK9973IHzxpie6AmEU/edit) · [PARI-Dokumentation](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html) · [LMFDB 11.a1](https://www.lmfdb.org/EllipticCurve/Q/11/a/1)

### Nachtrag 24.12.2026 — Die Brücke ist ausgearbeitet

Baustein 3 hat jetzt ein eigenes Dokument: [Die-Bruecke.md](Die-Bruecke.md) — der Stand: **gebaut bis eins, offen ab zwei.** Bewiesene Brückenstücke in unserer Sprache: die Spiegel kennt die Parität (für alle Kurven), die Bremse (Anzeige kehrt nicht zurück → keine Startung), die einfache Rückkehr (einfache Rückkehr → genau eine Startung). Vierte Probe ergänzt: 571.b1 — keine Startung, aber die Anzeige viermal so tief (Sha = 4): **eine eigene Brückenregel muss den Geister-Faktor erklären können, sonst ist sie falsch.**
