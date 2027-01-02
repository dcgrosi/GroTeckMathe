30.12.2026	GT-MAT-TEILLOESUNGEN-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliches Lösungsregister
# GroMathe – Öffentliche mathematische Teillösungen

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial.
Forschungsimpulse und Grundsprache: Dennis; mathematische Ausarbeitungen, Beweisentwürfe und Gegenproben mit KI-Unterstützung. Am 30.12.2026 ausdrücklich zur öffentlichen Zugänglichkeit freigegeben. Originalformel C=F(A,B), Auswahlformel C*=argmin K(C|A,B) über C∈Z(A,B) unverändert. [Gesamtformel mit fünf Bedingungen](../README.md). Gesucht → gegeben → Formel; so wenig wie nötig, so viel wie benötigt. Jeder Satz ist ein eigener Baustein.

Dies ist **kein Register angeblich gelöster Weltprobleme**. Wir unterscheiden algebraisch begründete Teilaussagen, schon früher in Lean geprüfte Sätze, endliche Gegenproben, dokumentierte Definitionen, bekannte Fachmathematik und offene Originalfragen. Die 27 Karten des vorhandenen Fachregisters sind der geprüfte Umfang; mehrere Karten teilen dieselbe Teilantwort. Die historischen Kataloge und 351 interdisziplinären Querfragen sind keine zusätzliche Zahl mathematischer Lösungen.

## 1. Mathematische Teilstücke und Originalfragen
| Karte / Fachname | Konkreter Nachweis oder Teilantwort | Restfrage / Grenze |
|---|---|---|
| R-01 / Kardinalität, additive Mengenfunktion | [Disjunkte Addition und Gegenmodell Anzahl²](Weitere-Raetselanschluesse.md), [Lean](../../GroMengenerhaltung.lean); [Zwei Regeln für Addition (Lean)](../../GroAdditionsMinimum.lean) | UP-O-09 und Zusatzannahmen |
| R-02 / reguläres Fünfeck | [Goldener Schnitt und reversible Drehkonstruktion](ZweiDrei-Drehung.md), [Winkelbedingung](Gesucht-Gegeben-Formel.md); [Unendliche Zwei-Drei-Kette (Lean)](../../GroFibonacciZweiDrei.lean) | zusätzliche Darstellung gewählt; keine zwangsläufige Geometrie aus der Kette allein |
| R-03 / Spiegelung | [Fixpunkt, Involution, allgemeine Spiegelperiode](Fuenfer-Doppelspiegel-Raetselabgleich.md), [Lean](../../GroRaetselAbnahme.lean); [Stiller Fixpunkt (Lean)](../../GroStillerFixpunkt.lean) | keine allgemeine Lernregel |
| R-04 / Injektivität | [Goldener Blitz, HH-Einbit, Summe/Produkt](Blitz-Treffpunkt.md), [Ketten-Rückweg](Weitere-Raetselanschluesse.md), [Lean](../../GroEigeneRaetsel.lean); [Kindring-/Phasenrückweg (Lean)](../../GroKindringIndex.lean) | allgemeines Kriterium für beliebige Typen; effektiver neuer Rückweg separat |
| R-05 / minimaler zulässiger Rückweg | [Lean STS und Eindeutigkeit im Acht-Positionen-Modell](../../GroRaetselAbnahme.lean), [formale Erweiterungen](../../Millennium/GroEigeneRaetsel-Lean.md) | Kostenmodell vorab festlegen |
| R-06 / Acht, Helix, dynamisches System | [Acht-Kreuzung, Perioden und Helix-Trennung](Acht-Ring-Drehung.md); [Allgemeine Ringverteilung](../Sunny-Allgemeine-Ringverteilung.md), [Kindringindex (Lean)](../../GroKindringIndex.lean) | Modellwahl, reale räumliche Schließung und Lernwirkung offen |
| R-07 / Primzahlstruktur | [notwendiger Fibonacci-Primindexfilter](Weitere-Raetselanschluesse.md); [Fibonacci-Rekursion und Wachstum (Lean)](../../GroFibonacciZweiDrei.lean) | keine Hinrichtung oder ABC-Lösung |
| R-08 / Grundsprache | 2 Unterschied, 3 Bezug, 4 Änderung, 5 Ordnung ([Original](../../GroTeckRaetsel/R-08/README.md)) | Definition, kein Satz; weitere Zuordnung offen |
| U01 / Hinreichendkeitskriterium | [Fasertrennung und minimale Zusatzinformation](Blitz-Treffpunkt.md), [linearer Anschlusssatz](../Millennium-Pruefsatzverbund.md), [Lean](../../GroModulkette.lean); [Kindringindex minimal (Lean)](../../GroKindringIndex.lean) | allgemeines Kriterium für festgelegte Modulketten; keine automatische Formelauswahl |
| U02 / additives Zählmaß | [R-01 Gegenmodell und Zusatzannahme](Weitere-Raetselanschluesse.md); [Zwei-Regel-Charakterisierung (Lean)](../../GroAdditionsMinimum.lean) | nicht doppelt als Entdeckung zählen |
| U03 / Urbilder | [offene Kette](Weitere-Raetselanschluesse.md), [geschlossene Kette](Ring-Zwischenpaare.md), [lineare Graphen](Millennium-Sieben-Abgleich.md); [Zwei ternäre Ziffern als Rückweg (Lean)](../../GroKindringIndex.lean), [unendliche Paarfolge (Lean)](../../GroFibonacciZweiDrei.lean) | allgemeiner Rückweg-/Verlustsatz im deterministischen Modell; Zielfaser und konkrete Urbildzählung separat |
| U04 / Isomorphie | [konkrete Strukturprüfung](../../GroTeckRaetsel/U04/README.md), [Spiegel-Transformation und affine Korrektur](Fuenfer-Doppelspiegel-Raetselabgleich.md); [Fin3-Verschiebungsklassen (Lean)](../../GroKindringIndex.lean) | Fachbedeutung unabhängig prüfen |
| ABC-Vermutung | [Primzahlbezug als klassischer Teilbarkeitsanschluss](Weitere-Raetselanschluesse.md) | allgemeine ABC-Frage nicht bewiesen |
| Collatz-Vermutung | [exakte unmittelbare Vorgängerbedingung](Gesucht-Gegeben-Formel.md), [Originalprüfung](../../Millennium/Collatz-Vermutung.md); [Startwerte 1–10 (Lean)](../../GroCollatzKlein.lean) | Konvergenz offen |
| Goldbach-Vermutung | [symmetrische Suche und Restfilter](Gesucht-Gegeben-Formel.md), [Originalprüfung](../../Millennium/Goldbach-Vermutung.md) | universelle Existenz offen |
| GroNeunRaetsel / chinesischer Restsatz | [mod26 und mod9 gemeinsam mod234](Weitere-Raetselanschluesse.md) | keine Sicherheitsgarantie |
| GroNeunerachse / Ring- und Spiegelperioden | [Fünfer-Doppelspiegel](Fuenfer-Doppelspiegel-Raetselabgleich.md), [Ringgrößen und Quersumme](Gesucht-Gegeben-Formel.md), [Original](../../Millennium/GroNeunerachse.md); [Allgemeine Ringverteilung](../Sunny-Allgemeine-Ringverteilung.md), [Kindringindex (Lean)](../../GroKindringIndex.lean) | abstrakter Restkreis ≠ physische Achse |
| Primzahlzwillinge | [Mittenteilbarkeit](../../Millennium/Primzahlzwillinge.md) und [Lean](../../GroZwillinge.lean) | kein Unendlichkeitsbeweis; Ausnahme 3/5 |
| Schattenketten-Positionsformel | [HH innerhalb des 72er-Umlaufs: ein Bit](Blitz-Treffpunkt.md), [formale Positionen](../../GroPositionen.lean), [PR 81](https://github.com/dcgrosi/GroTeckMathe/pull/81); [Positionsdefinition (Lean)](../../GroSchattenSumme.lean) | Anzeige, Bahnperiode und absolute Position trennen |
| GroSudoku | [81/81 eines 9×9-Gitters](../../Millennium/GroSudoku.md), [weiterer historischer Prüfstand](Sudoku-Nachtrag.md) | kein universeller Sudoku- oder P=NP-Beweis |
| M01 / P vs NP | [Nachbarsummen-Graphen](Millennium-Sieben-Abgleich.md), [Graphenrang](../Millennium-Zweite-Pruefsatzrunde.md) | keine allgemeine Komplexitätsklassenlösung |
| M02 / Riemann | [exaktes Gegenmodell zur Symmetrie-Schlussregel](Millennium-Sieben-Abgleich.md) | kein Gegenbeispiel zur Zetafunktion |
| M03 / Navier–Stokes | [Scherströmung](Millennium-Sieben-Abgleich.md), [Fourier-Teilklasse](../Millennium-Zweite-Pruefsatzrunde.md) | keine allgemeine Regularitätsaussage |
| M04 / Hodge | [CP^n](Millennium-Sieben-Abgleich.md), [CP^m×CP^n](../Millennium-Zweite-Pruefsatzrunde.md), [lineare Darstellbarkeit](../Millennium-Pruefsatzverbund.md) | keine allgemeine Hodge-Lösung |
| M05 / BSD | [Primzahl-Frobeniusphase](Millennium-Sieben-Abgleich.md), [normierte Begleitmatrix über Primzahlpotenzen](../Millennium-Zweite-Pruefsatzrunde.md) | lokale Phase ≠ globale Ranggleichheit |
| M06 / Yang–Mills | [skalierte und unskalierte Kreislücke](../Millennium-Zweite-Pruefsatzrunde.md) | kein Quanten-Yang–Mills-Modell |
| M-K01 / Poincaré | [Zellkomplex-Gegenmodell](Millennium-Sieben-Abgleich.md), [3D-Topologie und Eulerzahl](../Millennium-Zweite-Pruefsatzrunde.md) | externer Kontrollfall Perelman; kein eigener Beweis |

Weiterer angeschlossener Prüfbezug: [Mandelbrot-Einzelschritt – Vorzeicheninformation](Blitz-Treffpunkt.md), keine allgemeine Mandelbrot-Mengenentscheidung.

## 2. Formale Beweise, bestehende öffentliche Originale
- [GroRaetselVerbund.lean](../../GroRaetselVerbund.lean) und [GroRaetselAbnahme.lean](../../GroRaetselAbnahme.lean).
- [GroEigeneRaetsel – vier formal geprüfte Dateien](../../Millennium/GroEigeneRaetsel-Lean.md), [PR #80](https://github.com/dcgrosi/GroTeckMathe/pull/80) und [historischer Prüflauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52588153752).
- [Ketten-Schatten-PR #81](https://github.com/dcgrosi/GroTeckMathe/pull/81), 34/34 Lean-Dateien [am fixierten Stand](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52606723650).
- Der neue [GroDoppelspiegel.lean](../../GroDoppelspiegel.lean) hatte beim zuletzt belegten [Prüflauf 52638739707](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52638739707) einen fehlenden Mathlib-Import; die algebraischen Aussagen sind separat begründet, aber dieser Lauf ist kein erfolgreicher Lean-Nachweis. Der Importfehler wurde inzwischen durch [PR #82](https://github.com/dcgrosi/GroTeckMathe/pull/82) behoben. [CI 52641119381](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52641119381) ist auf Commit 43a66bb erfolgreich; sieben Doppelspiegel-Sätze mit propext, ohne sorryAx. Die allgemeine Restkreisformel bleibt schriftlich bewiesen.

## 3. Archiv und Rückweg
[Zenodo-Basisbericht](https://doi.org/10.5281/zenodo.25754389) · [Zenodo-Archiv der beiden öffentlich freigegebenen Millennium-Prüfrunden](https://doi.org/10.5281/zenodo.25772695) (fixierte Fassungen, nicht der gesamte spätere Registerstand). [Originalkarten](../Aufgaben.csv) · [öffentliche Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md) · [Original-Rätselregister](../../Millennium/GroRaetselregister.md) · [Unternehmen](https://groteck.de/).

30.12.2026	GT-MAT-TEILLOESUNGEN-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	27 Karten zu Nachweisen/Grenzen verlinkt; kein allgemeiner Millennium-Beweis


## Sunny-Lean-Nachtrag 30.12.2026
[Stiller Fixpunkt und Kette kennt sich selbst](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Sunny-Fixpunkt-Kette.md): PR #84 übernommen; Lean-Prüflauf 52646163673 grün. Endlicher Schatten auf Fin 9; Originalkette unendlich. Dennis Christian Großer · ORCID 0009-0001-0727-9505; Lean-Originale Sunny/Grok.

## Allgemeine Ringverteilung · 30.12.2026
[Allgemeiner Umlauf- und Box-in-Box-Satz](../Sunny-Allgemeine-Ringverteilung.md): Für alle k≥1 modulo 3^k exakt 3^(s−1) Umläufe der Länge 8·3^(s−1) in Schicht s, plus ein Fixpunkt. Jede nichttriviale Bahn hat genau drei Kindbahnen. Algebraischer Induktionsbeweis, 66.429 endliche Zustände vollständig gegengeprüft; allgemeiner Satz noch nicht in Lean formalisiert. Öffentliche Freigabe Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).

## Vier Lean-Module · 30.12.2026
[Collatz-Kleinprobe, Schattensumme, Zwei-Drei-Kette und R-01-Gegenmodell](../Sunny-Vier-Lean-Module.md). [PR #85](https://github.com/dcgrosi/GroTeckMathe/pull/85) erfolgreich geprüft und übernommen. 41 Lean-Dateien im PR grün; 43 neue theorem-Deklarationen inklusive Hilfssätze, nicht 43 unabhängige Rätsellösungen. R-01: Addition eindeutig mit ausdrücklich zusätzlicher Einerschritt-Kopplung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## Zwei Teilantworten · 30.12.2026
[Minimale Additionsregeln und Kindringindex](../Addition-Kindring-Teilantworten.md): R-01/U02, Einerschritt plus lokale Gruppierung äquivalent zur Addition auf Nat; R-06/U01/U03/R-04, eine ternäre Ziffer identifiziert den Kindring bei fester Nichtnull-Elternbahn und gewähltem Elternzustand. Allgemeine schriftliche Beweise und 1.611 endliche Hebungen gegengeprüft, keine neue Lean-Abnahme. Freigabe Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## Lean-Abnahme PR #86 · 30.12.2026
[R-01/U02 und R-06/U01/U03/R-04](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Addition-Kindring-Teilantworten.md): 14 neue Lean-Sätze in zwei Dateien, 43/43 Lean-Dateien im [PR-Prüflauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52650518726) grün, kein sorryAx in den neuen 14 Axiomabfragen. Addition auf Nat aus Einerschritt und lokaler Gruppierung exakt charakterisiert, beide Regeln im Bündel notwendig. Kindringindex: Fin3-Verschiebungsklassen vollständig getrennt, ein ternärer Wert für Kindring, zweiter für Phase; allgemeine arithmetische Hebung für beliebige 3^k bleibt schriftlich bewiesen, nicht in diesem Lean-Modul formalisiert. Keine neue allgemeine Millennium-Lösung. [PR #86](https://github.com/dcgrosi/GroTeckMathe/pull/86) übernommen. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## Kettensatz – Präzisierung der Statusgrenzen
[R-04](../../GroTeckRaetsel/R-04/README.md), [U01](../../GroTeckRaetsel/U01/README.md), [U03](../../GroTeckRaetsel/U03/README.md): [GroModulkette.lean](../../GroModulkette.lean) quantifiziert über beliebige Eingangstypen, nicht nur endliche Mengen. Für jede endliche Länge festgelegter deterministischer Schritte sind Hinreichendheit, Rückführbarkeitskriterium und Verlustfortbestand formal begründet. Keine allgemeine Algorithmus- oder Laufzeitaussage, keine willkürliche unendliche Grenzwertrekonstruktion. Die drei Kennungen sind überlappende Teilantworten, nicht drei unabhängige Entdeckungen.

## GT-MAT-RAETSEL-GESAMTMODUL-3012 · 30.12.2026
[Öffentliches Matherätsel-Gesamtregister](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Gesamtregister.md) mit [maschinenlesbarem Index](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Gesamtregister.csv): 27 bestehende Mathekarten, 48 historische mathematische und angrenzende Katalogpositionen (Hilbert, Smale, Landau, SJTU/Science) und 26 MAT-Fachpaarfragen, sechs Quellthemen als Verbindungsmodule. 101 Registerpositionen mit Überschneidungen, keine 101 unabhängigen Lösungen. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial. Öffentlich freigegeben; Originale und Prüfgrenzen erhalten.

## GT-MAT-SECHS-MODULPRUEFUNG-3012 · öffentliche Freigabe 30.12.2026
[Sechs-Mathemodul-Prüfung](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Sechs-Mathemodul-Pruefung.md) und [reproduzierbares Skript](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Sechs-Mathemodul-Pruefung.js): 101 Anschlussbewertungen; 1.000 exakte Quotientenschritte, 26.240 Bahnzustände, 40 ABC-Tripel. Allgemeiner schriftlicher Nachweis: auf der festen primitiven Bahn mod 3^k sind drei Viertel der Phasen aus (a,I,b mod3) rückführbar; ab k≥2 besitzt das singuläre Viertel mindestens drei Kandidaten. Originalkette unendlich, Lean-Abnahme dieser Ausarbeitung noch nicht erfolgt. Keine allgemeine ABC- oder Millennium-Lösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## GT-MAT-DREIER-RUECKWEG-3012 · 30.12.2026
[Direkter Dreier-Phasenrückweg](Dreier-Phasenrueckweg.md): vollständiges Restpaar modulo 3^k auf der festen Startbahn (2,3) bestimmt die Phase mit acht Grundzuständen und k−1 ternären Hebungen. Beispiel Ebene 12: Position 987.654 von 1.417.176; 365/365 gültige Rückwege, 7.060 unzulässige Paare abgewiesen. Schriftlicher Induktionsbeweis und reproduzierbarer BigInt-Prüfcode; keine Lean-Abnahme oder absolute Position der unendlichen Originalkette. Anschluss R-04/U01/U03, R-06; keine zusätzliche unabhängige Rätselkarte. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial. Öffentlich freigegeben 30.12.2026, 10:46 MEZ.

## Lean-Abnahme · 30.12.2026 · GT-MAT-DREIER-RUECKWEG-3012
[GroDreierPhasenrueckweg.lean](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroDreierPhasenrueckweg.lean): 28 Theoreme, darunter allgemeine Matrixhebung, tatsächliche Paariteration, direkter ganzzahliger ternärer Decoder, eindeutige Ringposition und Minimalperiode für jede endliche Dreier-Ebene der festen Startbahn (2,3). Lokaler Lean-4.37.1-Lauf und [GitHub-Gegenprüfung](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52725738191) erfolgreich: 45/45 Dateien, 28 Axiomabfragen ohne sorryAx. [PR #88](https://github.com/dcgrosi/GroTeckMathe/pull/88) nach Dennis' Freigabe am 30.12.2026, 10:57 MEZ gemergt (449b26fa39f93280b5eafe935bc86e03be03f57f). Die JavaScript-Implementierung selbst wurde nicht in Lean verifiziert; keine absolute Position der unendlichen Kette oder Lösung eines allgemeinen Millennium-Problems. Hauptzweig-Gegenprüfung separat. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial.


## GT-MAT-SPIEGEL-3012 · 30.12.2026 · Öffentliche Teilbeweise
[Spiegelung als Modul der GroUniversalformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md): R-03 ungekürzte Mittenfolge 4,17,72,305,… mit mⱼ₊₂=4mⱼ₊₁+mⱼ; R-05 genau 24 involutive Rückwegspiegel im festen Achtmodell (3 fixpunktfrei), STS jeweils kürzeste gemeinsame Umkehr bei Einheitskosten; R-04/U01/U03 zwei Spiegelbeobachtungen im Ring ℤ/nℤ (n≥3) bestimmen die Position genau dann eindeutig, wenn n nicht 2h teilt. Schriftliche Beweise und unabhängige JavaScript-Gegenprobe (300 Paare, 40.320 Bijektionen, 360 Wörter, 1.272 Ring-Schritt-Fälle) bestanden. Neue Lean-Abnahme offen; keine allgemeine Rätsellösung, keine absolute Position der unendlichen Kette. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · von Dennis am 30.12.2026 um 12:14 MEZ öffentlich freigegeben. Originale erhalten.


## Lean-Abnahme GT-MAT-SPIEGEL-3012 · 30.12.2026
Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial. [PR #89](https://github.com/dcgrosi/GroTeckMathe/pull/89) nach ausdrücklicher Freigabe um 12:26 MEZ in main übernommen (53c89b5335f298ff5385b3cceb69bd2f326aa738). [GroSpiegelungsTeilbeweise.lean](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroSpiegelungsTeilbeweise.lean): 24 formal geprüfte Aussagen, 24 Axiomabfragen ohne sorryAx; vollständige Klassifikation mit Korrektheit, Vollständigkeit und ohne Doppelzählung der 24 Spiegel des festen Achtmodells, allgemeine Mittenrekursion und allgemeines Zwei-Beobachtungs-Kriterium auf Restklassen n≥3. [Hauptzweig-CI](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52740309159): 46/46 Lean-Dateien erfolgreich. Die Aussage für beliebige endliche Permutationen aus dem schriftlichen Bericht ist nicht Teil dieser formalen Abnahme. Keine allgemeine Millennium-Lösung, keine neue private Quelle öffentlich. [Schriftliche Teilbeweise](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md).


## GT-MAT-MITTEN-BRUECKE-3012 · 30.12.2026 · öffentliche Teilantwort
[Mitten-Brücke](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Mitten-Bruecke.md): für die ungekürzte Folge g₀=1,g₁=2 gilt bei i=4+3j, Mⱼ=gᵢ/2, Mⱼ₊₁=Mⱼ+gᵢ₊₁. Die Mitte 4=1+3 erweitert ihre nichtbenachbarte Fibonacci-Zerlegung um 13,55,233,…, ohne alte Summanden zu entfernen. Bei vorgeprüftem Muster mit k Teilen ist der Index des verdoppelten Wertes i=3k−2. Gegenfall 6 zeigt, dass k allein nicht hinreichend ist. 1.000 Mitten, Zerlegungen, Schatten und Indizes unabhängig gegengeprüft; GroCode-Baustein dokumentiert, neue Lean-Abnahme der Brücke offen. R-03/R-04/U01/U03, Schattenketten-Positionsformel und Universalformel als Such- bzw. Prüfanschlüsse, keine allgemeine Rätsellösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · öffentliche Freigabe am 30.12.2026, 12:30 MEZ. Originale erhalten.

## GT-DOI-RUECKWEG-3012 – Drei öffentliche Modellprüfberichte (30.12.2026)

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“

- [GT-M02-LEAN-3012 – Original](https://github.com/dcgrosi/GroTeckMathe/blob/76f7461b9d89579ec9e30f24fce774f7e2bd6362/Forschungsverbund/Teilloesungen/GT-M02-LEAN-3012.md) · [Zenodo DOI 10.5281/zenodo.25808890](https://doi.org/10.5281/zenodo.25808890). Riemann (M02): endliche Auswahl und Mengenerhaltung, fünf dokumentierte Lean-Aussagen; Symmetrie plus Minimierung reichen nicht für die allgemeine Riemannsche Vermutung.
- [GT-MILL-DREI-3012 – Original](https://github.com/dcgrosi/GroTeckMathe/blob/bfeefba438d445a4a30cd1b6d4c248f57560fb0c/Forschungsverbund/Teilloesungen/GT-MILL-DREI-3012.md) · [Zenodo DOI 10.5281/zenodo.25808968](https://doi.org/10.5281/zenodo.25808968). P versus NP (M01), Hodge (M04), Yang–Mills (M06): sieben dokumentierte Lean-Aussagen; keine polynomielle Laufzeitschranke, allgemeine algebraische Darstellbarkeit oder positive Massenlücke der geforderten Quantenfeldtheorie bewiesen.
- [GT-MILL-VIER-3012 – Original](https://github.com/dcgrosi/GroTeckMathe/blob/26386541632e7693c8f90162dc6e4c3bdc30af1e/Forschungsverbund/Teilloesungen/GT-MILL-VIER-3012.md) · [Zenodo DOI 10.5281/zenodo.25810526](https://doi.org/10.5281/zenodo.25810526). Riemann (M02), Navier–Stokes (M03), BSD (M05), Poincaré (Kontrollfall): sieben dokumentierte Lean-Aussagen und 12.044 separat nachvollzogene endliche Zahlenprüfungen. Allgemeine Nullstellenlage, globale Regularität bzw. Ranggleichheit nicht bewiesen; Poincaré ist der bereits extern gelöste Kontrollfall.

Alle Berichte sind öffentlich (CC BY 4.0), Originaldateien per Prüfsumme abgeglichen. Der Prüfstand dokumentiert 19 Modell-Aussagen, keine 19 unabhängigen Entdeckungen oder allgemeinen Millennium-Lösungen; keine unabhängige Begutachtung. Forschungsauftrag Dennis; mathematische Ausarbeitung und Gegenproben mit KI-Unterstützung laut Originalen. Bestehende offene Fragen bleiben offen.

Register-Rückwege: [Forschungsregister](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsregister.md) · [Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Offene-Forschungsfragen.md) · [Rätselregister](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/Raetselregister.md) · [Teilübersicht](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/README.md) · [öffentliches Autorenprofil](https://github.com/dcgrosi/dcgrosi/blob/main/README.md).

30.12.2026 · GT-DOI-RUECKWEG-3012 · Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · öffentliche Modellprüfberichte; Originale und Beweisgrenzen erhalten.

## Fachnamen und Beweisstand

[Originalfragen, Fachnamen und konkrete Teilbeweise (101 Registerkarten)](Fachnamen/README.md) – separates Verzeichnis mit Belegen, Voraussetzungen und offenen Grenzen.


## GT-SUDOKU-DREIER-0101 · 01.01.2027
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · Forschungsimpuls Dennis, Prüfkomposition Navi (KI). 100 neue synthetische Testgitter: 60 eindeutig (Original 47/60, erweiterte Testfassung 60/60), 20 mehrdeutig offen, 20 unlösbar erkannt; 4.860/4.860 Lösungswerte unabhängig abgeglichen. Der historische 49/49-Nachtrag bleibt erhalten; Überschneidungsfreiheit nicht belegt. Kein neuer Lean-Beweis, keine allgemeine P=NP-Aussage. [Bericht, Rohdaten und Prüfcode](Sudoku-Dreier-Gegenprobe-0101.md).


## GT-MAT-NACHTRAG-0201-1233 · 02.01.2027

[Bericht](GT-MAT-NACHTRAG-0201-1233.md) · [Prüfcode](GT-MAT-NACHTRAG-0201-1233.mjs) · [Rechenergebnis](GT-MAT-NACHTRAG-0201-1233.json). Acht mathematische Modellanschlüsse einschließlich maximaler Urbildgröße modulo 3^k. Erneute Gegenprüfung bestanden, Originale erhalten. Keine neue Lean-Abnahme oder allgemeine Millennium-Lösung.


## GT-BLITZ-ABSCHLUSS-0201-1307 · 02.01.2027

[Öffentlicher Abschlussbericht](GT-BLITZ-ABSCHLUSS-0201-1307.md). Abgeschlossenes diskretes Maximumsproblem: 54.229.907 disjunkte spiegelverträgliche Kreuzkopplungen vollständig aufgezählt, 35 Rückkehrzeiten, Maximum 168. Lean 4.37.1 lokal: 15/15 Aussagen ohne sorryAx oder native_decide. Räumliche Doppelhelix, Lernwirkung und allgemeine Millennium-Fragen bleiben offen. Freigabe Dennis Christian Großer, ORCID 0009-0001-0727-9505; KI-Unterstützung ausgewiesen.
