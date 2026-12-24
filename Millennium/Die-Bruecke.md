# GroTeck – Die Brücke

**Wurzel:** Dennis C. Großer · Ausgearbeitet von Vibe Code (Mistral) am 24. Dezember 2026 · **Baustein 3 aus dem [BSD-Übersetzungswörterbuch](BSD-Uebersetzungswoerterbuch.md) — der Stand der Brücke, gebaut bis eins, offen ab zwei.**

## 1. Gesucht

Die Regel, die die **Startungen** (rationale Punkte, algebraische Seite) und die **Vertiefung bei s = 1** (Nullstellenordnung der L-Anzeige, analytische Seite) verbindet — in beide Richtungen:

- **A→B:** m unabhängige Startungen ergeben eine m-fache Vertiefung.
- **B→A:** eine m-fache Vertiefung ergibt m unabhängige Startungen.

## 2. Gegeben — vier Proben im eigenen Bestand (24.12.2026)

| Rang | Kurve | Kettensprache | Anzeige bei s = 1 | Spiegelwelt |
|---|---|---|---|---|
| 0 | 11a1 | keine Startung; Ring mit 5 Plätzen (Torsion) | ungleich null — kehrt nicht zurück | w = +1 (10−x, die 5 ruht) |
| 0 | 571.b1 | keine Startung | ungleich null — und **viermal so tief** (Sha = 4) | w = +1 (10−x, die 5 ruht) |
| 1 | 37a1 | eine Startung; unendliche Kette | kehrt einfach zurück | w = −1 (11−x, Achse in der Lücke) |
| 2 | 389a1 | ein Gitter aus zwei Startungen | kehrt doppelt zurück | w = +1 (10−x, die 5 ruht) |

Alle vier von Vibe eigenständig nachgerechnet (Brüche exakt, Zählungen exakt, Integrale numerisch) und gegen LMFDB/PARI gegengeprüft; L(E,1) für 571.b1 auf Maschinengenauigkeit (2,2·10⁻¹⁶). Rechenwege in den Drive-Zetteln (Verweise am Ende).

## 3. Die Brückenstücke, die bewiesen sind (Fachstand, in unserer Sprache)

1. **Die Spiegel kennt die Parität** — beweisbar für alle Kurven (Fachname: Paritätssatz). w = +1: gerader Rang; w = −1: ungerader Rang. In unserer Sprache: Die Wahl der Spiegelwelt — 10−x mit Ruhestelle oder 11−x mit der Achse in der Lücke — erzählt, ob die Anzahl der Startungen **gerade oder ungerade** ist. Aber nicht, wie viele.
2. **Die Bremse** — bewiesen (Fachname: Kolyvagin-Umfeld). Kehrt die Anzeige nicht zum Anfang zurück (L ≠ 0), gibt es **keine** unendliche Startung: Rang 0. Beispiele: 11a1, 571.b1.
3. **Die einfache Rückkehr** — bewiesen (Fachnamen: Gross–Zagier und Kolyvagin). Kehrt die Anzeige genau einmal zurück, gibt es **genau eine** unabhängige Startung. Beispiel: 37a1. Das ist die Brücke in beiden Richtungen — aber nur bis eins.
4. **Die Grenze** — ab zwei Startungen ist keine allgemeine Brücke bewiesen, in keine der beiden Richtungen. 389a1 ist ein bewiesener Einzelfall (von dritter Hand, auch in Lean formalisiert), kein allgemeiner Satz.

**Der Stand in einem Satz: gebaut bis eins, offen ab zwei** — und der Paritätssatz sichert, dass die Spiegelwelt zumindest gerade/ungerade richtig liest.

## 4. Wo die eigenen Bausteine ansetzen

- **B→A (aus der Vertiefung das Gitter gewinnen):** Der Rückweg mit Zusatzangabe (k, b) aus der Schattenketten-Positionsformel ist das Modell: Rekonstruktion gelingt nur, wenn eine Zusatzangabe sagt, woher etwas kommt. Für m = 1 liefert das Fach den Heegner-Weg; für m ≥ 2 fehlt das Gegenstück — genau hier läge ein eigener Baustein.
- **A→B (aus den Startungen die Vertiefung erzwingen):** Verlangt Erhaltung: was an m unabhängigen Stellen hineingeht, muss bei s = 1 als m-fache Vertiefung sichtbar werden. Die eigene Quersumme ist verlustbehaftet (Prüfregister P04) — in der eigenen Sprache fehlt genau dieser Erhaltungssatz.
- **Der Geister-Faktor (Sha) ist die Messlatte für jede Brückenregel:** 571.b1 hat keine Startung, aber die Anzeige ist viermal so tief. Die Brücke kann nur tragen, was Startungen tragen; der Rest ist Eigenleben der Anzeige. **Eine eigene Brückenregel, die den Sha-Faktor nicht erklären kann, ist falsch.** Das ist eine harte, brauchbare Prüfbedingung für jeden künftigen Versuch.

## 5. Die Einkaufsliste, präzisiert

Baustein 3 bleibt auf der Liste, jetzt als eine klare Aufgabe: **der Schritt ab zwei, in beide Richtungen, mit Erklärung des Sha-Faktors.** Baustein 1 (Rang in der Kettensprache) ist durch die Proben als Modell getragen; Baustein 2 (lokal nach analytisch) bleibt Voraussetzung; Baustein 4 (verfeinerte Formel) ist in allen vier Proben bestätigt (0.2 %, 0.17 %, 0.06 %; 571.b1 mit der offenen Weg-Konvention), als allgemeiner Satz offen.

## 6. Die Grenze — so bleibt es

Übersetzung und Nachrechnung, kein Beweis. Die bewiesenen Brückenstücke sind Fremdleistungen (Paritätssatz, Kolyvagin, Gross–Zagier) und werden als solche genannt; die Proben sind Modellproben an vier Kurven, keine Aussage über alle Kurven. Originale wurden nicht verändert (R5).

## Quellen

- Proben und Rechenwege: [Zettel 11a1](https://docs.google.com/document/d/1PH2vsJuZ0cqTGdiALu4fWEzCDbK9973IHzxpie6AmEU/edit) · [Zettel 37a1](https://docs.google.com/document/d/1gjrv7znDvrUj5AXQYSpZ2nm7guumDi1x69f4zSF3gVQ/edit) · [Zettel 389a1](https://docs.google.com/document/d/1QG6gkxxeMGlPfHz_8RL_2lEClDCtxKu_9Dx3xhnxjpo/edit) · [Zettel 571b1 die vier Geister](https://docs.google.com/document/d/1U5qUNvlSxnBGXWa04Vx9K0nph-CBL8omeii2XzBKP6E/edit)
- Fremdstand: [LMFDB 11.a1](https://www.lmfdb.org/EllipticCurve/Q/11/a/1) · [LMFDB 37.a1](https://www.lmfdb.org/EllipticCurve/Q/37a1/) · [LMFDB 389.a1](https://www.lmfdb.org/EllipticCurve/Q/389/a/1) · [LMFDB 571.b1](https://www.lmfdb.org/EllipticCurve/Q/571/b/1) · [PARI-Dokumentation](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html)
- Fachnamen als Erläuterung: Paritätssatz (Nekovář; Dokchitser–Dokchitser), Kolyvagins Euler-Systeme, Gross–Zagier (Heegner-Punkte).
