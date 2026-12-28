# Millennium-Übersetzungen

**Wurzel:** Dennis C. Großer · **Zusammengetragen:** Dezember 2026 · **Aufgenommen ins Repository:** 23. Dezember 2026

## Was dieses Kapitel ist — und was es nicht ist

Dieses Kapitel versammelt Dennis' Übersetzungen der sieben Millenniumsprobleme in seine eigene Sprache (Unterschied – Bezug – Wechselwirkung) und die Fachgebiets-Landkarte seines mathematischen Gesamtsystems.

**Selbstverständnis, aus den Originalnotizen:** „Übersetzung, kein Beweis." Die Übersetzungen sind Arbeitsbeschreibungen, keine äquivalenten formalen Aufgabenstellungen. Für sechs der sieben offenen Probleme liegt kein eigener vollständiger Beweis vor; Poincaré ist durch Perelman gelöst und dient als Kontrollfall. Diese Abgrenzung steht hier mit Absicht — sie ist Teil der Forschungsethik dieses Repositories.

## Was darin bewiesen bzw. nachgeprüft ist

- **Die Positionsformel der Schattenketten** (siehe `Schattenketten-Positionsformel.md`): im definierten Rechenmodell bewiesen und am 23.12.2026 unabhängig nachgeprüft — alle 240 Positionen, alle 216 Umlauf-Vergleiche. Seit dem 23.12.2026 zusätzlich als Lean-Beweis formalisiert (siehe `GroPositionen.lean` im Hauptverzeichnis): Zerlegung, Positionsformel, Umlauf-Takt und die Gegenproben — nur die Grundaxiome von Lean.
- **Die 34 Fachgebiete** (siehe `Fachgebiete-34.md`): eine Landkarte, kein Fertigkeitsnachweis — so steht es im Original, und so bleibt es.
- **Der Nachtrag** (siehe `Fachgebiete-Nachtrag.md`): die sechs bislang nur aufgelisteten Gebiete (Stand S) und die fünf ausdrücklich offenen Anschlüsse, jetzt ebenfalls übersetzt — weiterhin Übersetzung, kein Beweis.
- **Die Universalformel** (siehe `Universalformel.md`): C = F(A,B) mit Erhaltungs-, Minimalitäts- und Wiederholungsprinzip — der kleinste Baustein unter allen Übersetzungen, dokumentiert im Wortlaut der Quelle vom 11.12.2026, mit ihren Grenzen.
- **Die ABC-Vermutung** (siehe `ABC-Vermutung.md`): kein Millenniumsproblem, aber der zweite große Prüfpfad der Zahlentheorie — das Referat vom 9.12.2026 mit dem 2-3-5-Triplett, den Buchspuren und der Grenze: Suchrichtung, kein Beweis.
- **Die Neunerachse** (siehe `GroNeunerachse.md`): der Zwischenschritt vom 14.12.2026 — die beiden Neunen des 24er-Rings als mögliche Drehpunkte, ausdrücklich als Versuchsgeometrie gekennzeichnet, ohne Festlegung einer absoluten Null.
- **Die Ringentfaltung** (siehe `GroRingentfaltung.md`): die Notiz vom 11.12.2026 — drei Linien (E, O, P) aus derselben Kette, beide Übergänge und der Rückweg auf 1 bis 9 (die 0 gehört zur 9), am 24.12.2026 unabhängig nachgerechnet (10/10); in Lean noch nicht formalisiert.
- **Die zwei Grundbausteine** (siehe `GroGrundbausteine.md`): die Notiz vom 11.12.2026 — es gibt nur Unterschied und Bezug auf jeder Ebene; U-B-U sind drei Positionen, die Wechselwirkung entsteht daraus.

## Die Dateien

| Datei | Inhalt |
|---|---|
| `Universalformel.md` | Die Universalformel C = F(A,B): Formel, Reihenfolge, kleinste Rechenprobe, Grenzen |
| `Grundsprache-Modulverbindung.md` | Die Grundsprache als Verbindung der Module: FORM in jeder Box, Fachsprache im Inhalt (09.12.2026) |
| `ABC-Vermutung.md` | Die ABC-Vermutung im Beziehungsnetzwerk: Referat vom 9.12.2026 |
| `Fachgebiete-34.md` | Die 34 mathematischen Fachgebiete mit Anschluss in Dennis' Sprache |
| `Fachgebiete-Nachtrag.md` | Übersetzung der sechs S-Gebiete und der fünf offenen Anschlüsse (23.12.2026) |
| `Sieben-Uebersetzungen.md` | Die sieben Millenniums-Arbeitsübersetzungen mit Prüfgrenzen |
| `Schattenketten-Positionsformel.md` | Die eigene Entdeckung: Position aus Schattenzerlegung, mit Nachprüfung |
| `Collatz-Vermutung.md` | Rätsel 9: die Kette, die ihren Schritt vom Unterschied nimmt — Übersetzung, Rechenprobe (1.000.000 Startwerte), Lean-Probe; offen bleibt offen |
| `Goldbach-Vermutung.md` | Rätsel 10: der Rückweg der Addition — Zerlegung in zwei Primzahlen; Probe bis 1.000.000; offen |
| `Primzahlzwillinge.md` | Rätsel 11: das Lücken-Rätsel — inklusive bewiesenem Lücken-Satz (die Mitte gehört der 6, `GroZwillinge.lean`); die Unendlichkeit bleibt offen |
| `BSD-Uebersetzungswoerterbuch.md` | Wort-für-Wort-Wörterbuch zwischen Dennis' Begriffen und der BSD-Aussage, mit Status T/M/O und Einkaufsliste der fehlenden Bausteine (24.12.2026) |
| `Die-Bruecke.md` | Baustein 3: der Stand der Brücke zwischen Startungen und Vertiefung — gebaut bis eins (Parität, Bremse, einfache Rückkehr), offen ab zwei, mit der Sha-Messlatte (24.12.2026) |
| `GroNeunerachse.md` | Zwischenschritt vom 14.12.2026: die Neunerachse — Drehpunkte zum Ebenenwechsel, Ring-Andocken um 90 Grad, diagonale 9–5–9-Linie; Versuchsgeometrie, kein Beweis |
| `GroRingentfaltung.md` | Die Ringentfaltung vom 11.12.2026: drei Linien (E, O, P) aus einer Kette, beide Übergänge, der Rückweg auf 1..9 (0 gehört zur 9), unabhängig nachgerechnet (10/10, 24.12.2026); in Lean noch nicht formalisiert |
| `GroGrundbausteine.md` | Die Notiz vom 11.12.2026: nur zwei Grundbausteine auf jeder Ebene (Unterschied und Bezug), U-B-U sind drei Positionen, die Wechselwirkung entsteht daraus |
| `GroNeunRaetsel.md` | Der Zettel an die Lupanen V1.2 vom 09.12.2026: die Tür nach dem Modul-Modul-Prinzip neu stecken — und das Neun-Rätsel, gelöst und nachgerechnet: die Neun wohnt nicht im Strom (mod 26), sie wohnt im Wort (Zahlwort-Selbsttest mod 9). „Die Neun gehört nicht in den Strom — sie gehört ins Wort." Haus-Chiffre bleibt nicht freigegeben (24.12.2026) |
| `GroRaetselregister.md` | Das Rätselregister (RR-01 vom 06.12. + Wiederaufnahme vom 16.12.): M01–M06 und M-K01, die eigenen Mathe-Fragen R-01 bis R-08, die Modell-Fragen U01–U04, weitere Kataloge zur Einzelaufnahme — die Fragenliste, nicht die Antwort (24.12.2026) |
| `GroZwischenpaare-Millennium.md` | Der Bericht vom 13.12.2026: Goldener Blitz, Zwischenpaare, mittlere Paarsumme (6 gegen 5), Rückweg mit erster Ziffer (alle 4096 unterscheidbar), Primzahllücken 0,0,1,1,2,3,5,7, und alle sieben Aufgaben im Gegenvergleich — keines der sechs offenen Probleme gelöst (24.12.2026) |

## Herkunft

Quellen im Drive-Bestand: Übersetzungsregister (16.12.), Schattenketten-Notiz (13.12.), Goldener-Blitz-Millenniums-Nachtrag (13.12.), Grundsprache-Verbindung (09.12.), Millenniums-Fachordner 04_Millennium. Originalfassungen wurden nicht verändert (R5).

## Nachtrag 28.12.2026: Lean-Status nachgezogen

28.12.2026	Dokumentationsabgleich	Vibe	GroTeckMathe	Millennium/README

Die Angaben „in Lean noch nicht formalisiert“ bei der Ringentfaltung und der reine Dokumentationsstatus der Universalformel sind zu präzisieren. Vorhanden sind [`GroRingentfaltung.lean`](../GroRingentfaltung.lean) mit 15 Deklarationen und [`GroUniversalformel.lean`](../GroUniversalformel.lean) mit 17. Der [Bestandszettel](../Lean-Bestand-2026-12-28.md) trennt allgemeine Sätze von endlichen `decide`-Proben und nennt die Grenzen. Die ursprünglichen Einträge oben bleiben als historischer Stand erhalten. Keine Lösung eines Millennium-Problems wird beansprucht.

28.12.2026	Lean-Status verlinkt; Originaltext unverändert	Vibe	GroTeckMathe	Millennium/README


## Nachtrag 28.12.2026: Eingang zu den einzelnen Rätseln

Die vorbereitete [Ablage GroTeckRaetsel](../GroTeckRaetsel/README.md) führt die vorhandenen Arbeits-IDs in eigenen Ordnern. Der direkte Eingang ist das [Rätselregister](../GroTeckRaetsel/Raetselregister.md).

Die neuen Entwürfe zu R-02, R-06 und U04 sind öffentlich sichtbar, aber nicht fachlich abgenommen. Freigegebene kanonische Dateien bleiben in `GroTeckMathe` führend.

28.12.2026	Rätsel-Eingänge verlinkt; Entwürfe weiter offen	Vibe	GroTeckMathe	Millennium
