# Die Ringentfaltung: drei Linien aus einer Kette

**Wurzel:** Dennis C. Großer · Notiz vom 11. Dezember 2026, aufgenommen ins Repository am 24. Dezember 2026 · **Dokumentation, kein Beweis.** Kein Eingriff in die Originale.

## [B] Dennis' Worte

> „Und wenn ich nur mit einem Gespräch gerechnet habe, was ist dann mein Rechenweg?"

> „leg doch mal die Zahlenkette jetzt nebeneinander, die wir gerade hatten. Und dann immer die Verbindung durchgezogen ab zwei, drei, fünf, acht. Diese, diese Querverbindung überall. So, wenn wir diese, diese Zahlenreihe immer nehmen und nochmal, ich sag mal um 90 Grad dann um diese Spirale legen"

> „Ja, und jetzt siehst du doch, wo die, wo die Zahlen frei sind. Drei, acht, drei, eins, neun, acht. Was ist, wenn wir, das war der äußere Ring jetzt. Wenn wir die jetzt parallel zur anderen Linie hochziehen und jede Linie dazwischen kann ja auch wieder so verbunden sein"

Dennis unterscheidet Zahlenmathematik zur Darstellung und Denken/Beschreiben von Beziehungen ohne Zahlen. Der innere Dialog als Rechenweg soll nachvollziehbar festgehalten werden. Keine Behauptung einer Lösung.

## [P] Das Modell

Start a₀=2, a₁=3, a(n+2)=a(n)+a(n+1). D(x) ist die wiederholte dezimale Quersumme, reduziert auf 1 bis 9 (dabei zählt 0 zur 9). Produktlinie p(n)=a(n)·a(n+1).

- **E-Linie** (außen, bisher verbunden): E_i = D(a(2i))
- **O-Linie** (außen, hochgezogen): O_i = D(a(2i+1))
- **P-Linie** (innen, bisher): P_i = D(a(i)·a(i+1))
- **Q** (Produkt der beiden Außenteile): Q_i = D(E_i·O_i) — **nicht** generell identisch mit P_i; diese Unterscheidung ist wesentlich.

| Position | E | O | P | Q | E nächste |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 3 | 6 | 6 | 5 |
| 2 | 5 | 8 | 6 | 4 | 4 |
| 3 | 4 | 3 | 4 | 3 | 7 |
| 4 | 7 | 1 | 5 | 7 | 8 |
| 5 | 8 | 9 | 3 | 9 | 8 |
| 6 | 8 | 8 | 3 | 1 | 7 |
| 7 | 7 | 6 | 7 | 6 | 4 |
| 8 | 4 | 1 | 8 | 4 | 5 |
| 9 | 5 | 6 | 9 | 3 | 2 |
| 10 | 2 | 8 | 9 | 7 | 1 |
| 11 | 1 | 9 | 1 | 9 | 1 |
| 12 | 1 | 1 | 2 | 1 | 2 |

Beide Übergänge (an allen 12 Positionen inklusive Ringschluss): E(i+1) = D(E_i + O_i), O(i+1) = D(E_i + 2·O_i).

Der Rückweg: E_i = D(2·E(i+1) − O(i+1)), O_i = D(O(i+1) − E(i+1)) — die Umkehrung gilt an allen 12 Positionen, genau wegen der Reduktion auf 1 bis 9 (die Differenz 0 gehört zur 9; die Stellen 5 und 11 sind die 0-Fälle).

Die Wiederholungen: Q = (6, 4, 3, 7, 9, 1) als eigene 6er-Wiederholung; Q_i = P(2i mod 12).

## [P] Unabhängige Nachrechnung (24.12.2026)

Python-Nachrechnung an 209 Hauptgliedern: 10/10 Prüfungen bestanden — Hauptkette (Periode 24), Produktkette (Periode 12), Ringverbindung, Ringpaare 2·6 / 5·15 / 13·40 / 34·104, die vollständige Tabelle, beide Übergänge, der Rückweg, die 6er-Wiederholung von Q und der Querquotient p(n)/a(2n) → 3,06525 (nicht phi). Zwei anfängliche Abweichungen waren Artefakte des Prüflaufs (D(0)=0 statt D(0)=9), nicht der Notiz.

## [M/OFFEN] Grenzen

Die drei Linien sind keine unabhängigen Datensätze, sondern aus derselben Ausgangskette abgeleitet; das Hochziehen der freien Außenpositionen ist eine Umordnung, keine Erzeugung neuer Information. Räumliche Koordinaten, Drehachsen, genaue Topologie und Lernfunktion sind noch nicht definiert; ein graphisches Kreuz ist nicht automatisch ein Knoten. Eine Lernschleife verlangt eine überprüfbare Änderung der späteren Verarbeitung; reine Wiederholung reicht nicht. Keine P=NP/P≠NP-Behauptung, keine DNA- oder universelle Effizienzbehauptung, keine Behauptung einer biologischen Helix. In Lean noch nicht formalisiert; die Formalisierung (eine eigene Prüfeinheit) ist vorgeschlagen und wartet auf Freigabe.

## Rückweg

Originale im Sitzungs- und Drive-Bestand: GroTeck-Ringentfaltung-Lernschleifen-2026-12-11.md; Ringverbindung 24/12 (Drive 1rrJseB6…); Universalformel/Ringketten (Drive 1Tgx_hDZZ…); Prüfbericht vom 24.12.2026 (Drive, GT-MAT-1112-PRUEF-01); die Neunerachse als Schwester-Betrachtung ([GroNeunerachse.md](GroNeunerachse.md)).

## Nachtrag 28.12.2026: Lean-Formalisierung und ihr Umfang

28.12.2026	Dokumentationsabgleich	Vibe	GroTeckMathe	GroRingentfaltung

Der oben stehende Satz „In Lean noch nicht formalisiert“ ist durch den späteren [Commit vom 24.12.2026](https://github.com/dcgrosi/GroTeckMathe/commit/c260cf08a02e1eeb04dceeae317617dce5aa84f6) überholt. Vorhanden ist [`GroRingentfaltung.lean`](../GroRingentfaltung.lean) mit 15 statisch gezählten `theorem`-Deklarationen.

Allgemein formuliert sind insbesondere `GroEUebergang` und `GroOUebergang`. Endliche Prüfungen über ausdrücklich angegebene Listen sind insbesondere `GroHauptkette24`, `GroProduktkette12`, `GroTabelle12`, `GroQSechs`, `GroQiP`, `GroPeriode12` und `GroRueckweg12`. Die beiden letzten verwenden `List.range 12`. Aus ihnen allein folgt weder eine allgemeine Periode noch ein allgemeiner Rückweg für alle `i`.

Damit ist das Rechenmodell teilweise formalisiert. Räumliche Topologie und Lernfunktion bleiben offen. Allgemeine Perioden- und Rückwegsaussagen werden durch die genannten endlichen Proben nicht bewiesen. Kein Millennium-Beweis. Siehe auch den [Bestandszettel](../Lean-Bestand-2026-12-28.md).

28.12.2026	Lean-Umfang präzisiert; Originaltext unverändert	Vibe	GroTeckMathe	GroRingentfaltung
