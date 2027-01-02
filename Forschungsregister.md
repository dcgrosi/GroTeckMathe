26.12.2026	Forschungsregister	Dennis C. Großer	GroTeckMathe	Forschungsregister

# Das Forschungsregister

**Wurzel:** Dennis C. Großer · Stand: 27. Dezember 2026 · Alles auf einen Blick, mit ehrlichem Status.

Der Status sagt, was jedes Stück ist — **bewiesen** (maschinell in Lean geprüft), **nachgeprüft** (unabhängig gerechnet), **dokumentiert** (Notiz oder Referat aus dem Bestand) oder **Übersetzung** (Arbeitsbeschreibung, kein Beweis). Kein Status verschleiert den anderen.

## Aktueller Forschungsnachweis · 02.01.2027

**894 öffentlich einsehbare Lean-Satzdeklarationen** (774 im aktiven GroTeckMathe-Hauptbestand und 120 weitere geprüfte öffentliche Quell-Deklarationen, einschließlich Korrekturfassungen). Die historische Zählbasis von 898 bleibt dokumentiert. Die 172 gemeinsam geprüften Deklarationen im älteren Lean-Prüfverbund sind ein Teilbestand, nicht die Gesamtzahl. Forschungsimpulse Dennis Christian Großer; Formalisierung, Gegenprüfung und Dokumentation mit KI-Unterstützung. Keine 894 unabhängigen Entdeckungen oder gelösten Weltprobleme; unabhängige fachliche Begutachtung und Neuheitsprüfung offen.

[Gesamtübersicht und Prüfstatus](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Veroeffentlichungen/Satzbestand-0101.md) · [120 einzeln verlinkte Zusatzdeklarationen mit Originalquellen](https://github.com/dcgrosi/GroTeckMathe/blob/14826da94fe9ac98e3d1751cc0712cec0d8ae23a/Forschungsverbund/Veroeffentlichungen/Referenzquellen-0201/README.md) · [ORCID](https://orcid.org/0009-0001-0727-9505).

**Research status:** 894 publicly visible Lean source declarations, including corrected variants, not independent discoveries; the historical 172-declaration verification run is a subset. AI-assisted formalization and documentation; independent human review and novelty assessment pending.

## Die bewiesenen Einheiten (Lean, ohne Mathlib)

| Einheit | Inhalt | Quelltext | Sätze | Beobachtet seit |
|---|---|---|---|---|
| 1. Die Spiegelung | S(x) = 10 − x auf 1 bis 9, die 5 bleibt stehen | `GroWegsaetze.lean` | 15 | Originalnotizen |
| 2. Die Kugel | Die 5 als einzige Ruhestelle, alle Wege über die Mitte | `GroKugel.lean` | 8 | Originalnotizen |
| 3. Die Ringprüfung | 24 Plätze, vier Paare, zwei Achsen, Schattenprobe | `GroRingpruefung.lean` | 6 | Ringprüfung vom 14.12.2026 |
| 3a. Der 24er-Rhythmus | Quersummen der Kette kehren nach 24 Schritten zurück (Reste bei 9, Pisano-Sprung) | `GroRingpruefung.lean` | 3 | Notiz vom 11.12.2026 |
| 4. Die Schattenkugel | Die Negative Welt: −5 ruht, die Naht an der Null bricht die Eindeutigkeit | `GroSchattenkugel.lean` | 14 | Luna-Berichte, Dezember 2026 |
| 5. Der Goldene Blitz | Speicher: erster Durchgang kostet 1, danach 0; bestätigt bleibt bestätigt | `GroGoldenerBlitz.lean` | 8 | Luna-Berichte vom 17.12.2026 |
| 6. Luopan | Orte als Wege von der Wurzel; der Rückweg kostet nie mehr als der Hinweg | `GroLuopan.lean` | 6 | Arbeitsoberfläche vom 15.12.2026 |
| 8. Die Positionsformel | b = 1 ergibt n = 2k − 1, b = 2 ergibt n = 2k; Umlauf-Takt +12 | `GroPositionen.lean` | 7 | Eigene Entdeckung vom 13.12.2026 |
| 9. Das Paar-Modell | Kette (2,3)→(3,5)→…, Periode 24, Fixpunkte 1/9/81, Spiegelgrenze am Anfangspaar (Korrektur: der alte Satz schattenweg wurde am 22.12.2026 von decide widerlegt und steht nicht drin) | `GroPaarmodell.lean` | 11 | Korrektur vom 22.12.2026 |
| 10. Der Modulbauplan | Vier Bedingungen als Bool-Prüfer; Existenz eines kostenminimalen zulässigen Kandidaten unter der Annahme eines vorhandenen Kandidaten | `GroModulbauplan.lean` | 3 | Prüfstand vom 26.12.2026 |

Nachtrag vom 26. Dezember 2026: Für `GroModulbauplan.lean` ist ein unabhängiger Lauf mit Lean 4.37.1 durch Navi dokumentiert; drei Sätze und fünf Originalbeispiele bestanden, kein `sorry`. Bewiesen ist die Existenz im Modell unter der Voraussetzung, dass mindestens ein zulässiger Kandidat vorhanden ist. Eine universelle Kostenfunktion, eine eindeutige Minimallösung, die Prüfung realer Freigaben und Manipulationssicherheit sind nicht bewiesen.

Alle Einheiten: nur die Grundaxiome von Lean (propext, Classical.choice, Quot.sound), kein sorry. Die 6 Sätze der Ringprüfung stehen sogar ganz ohne Axiome.

## Verbund der alten und neuen Beweise (27.12.2026)

[GroRaetselAbnahme.lean](GroRaetselAbnahme.lean) (12) und [GroRaetselVerbund.lean](GroRaetselVerbund.lean) (11) mit GroAllesPro (146) und GroModulbauplan (3) in Lean 4.37.1 gemeinsam geprüft: 172 theorem-Deklarationen, 172 Axiomabfragen, 66 axiomfrei, 106 mit Lean-Grundaxiomen, kein `sorryAx`. [Prüfweg und Geltungsbereich](GroRaetselVerbund.md). Bestehende Einzel- und Sammeldarstellungen nicht doppelt zählen. Fachliche Abnahme der Rätselregister-Einträge separat.

## Die nachgeprüften Rechnungen

| Stück | Was geprüft wurde | Ergebnis | Datum |
|---|---|---|---|
| Ringprüfung | 24er-Ring, vier Paare, Dreh-Tabelle, Achsen, Schattenbewegung | Alle Werte bestätigt, keine Abweichung | 23.12.2026 (`Nachpruefung-Ringpruefung-2026-12-23.md`) |
| Positionsformel | Alle 240 Positionen, alle 216 Umlauf-Vergleiche (+12) | Alles bestätigt | 23.12.2026 (Abschnitt 6 der Notiz) |
| GroCode-Probe | 2500 Wegvergleiche, 3 Sperr-/Lückenproben | Identisch bestanden | 18.12.2026, erneut am 23.12.2026 |
| Kette.gro | 48 Schritte der Kette bei 9 | Paar (2,3) kehrt genau bei 24 und 48 zurück | 23.12.2026 |
| Collatz-Probe | Alle Startwerte 1 bis 1.000.000 | Alle erreichen die 1; längste Kette 524 Schritte bei 837799 | 23.12.2026 (Probe, kein Beweis) |
| Goldbach-Probe | Alle geraden Zahlen 4 bis 1.000.000 | Alle als Summe zweier Primzahlen | 23.12.2026 (Probe, kein Beweis) |
| Zwillinge-Probe | Alle Paare mit Lücke 2 unter 1.000.000 | 8.169 Paare, davon 8.168 mit durch 6 teilbarer Mitte. Einzige Ausnahme (3, 5) | 23.12.2026 (Probe + bewiesener Lücken-Satz) |

| [GroSudoku](Millennium/GroSudoku.md) | 9×9: Feld-, Zahlen- und Gruppenbezug, getrennte Vergleichssuche | 81/81, genau eine Lösung; kein allgemeiner Beweis | 27.12.2026 (`Millennium/GroSudoku.js`) |

## Die Übersetzungen und Dokumente (Übersetzung, kein Beweis)

| Stück | Inhalt | Datum | Ort | Status |
|---|---|---|---|---|
| Die sieben Millenniums-Übersetzungen | Finden/Überprüfen, Bezug mathematischer Strukturen, … | 28.11.–16.12.2026 | `Millennium/Sieben-Uebersetzungen.md` | Übersetzung |
| Die Universalformel | C = F(A,B), C* = argmin K(C\|A,B), drei Prinzipien | 11.12.2026 | `Millennium/Universalformel.md` | Dokumentiert, kein Beweis |
| Die ABC-Vermutung | Das Triplett (2,3,5) erklärt die Form, nicht die Vermutung | 9.12.2026 | `Millennium/ABC-Vermutung.md` | Suchrichtung, kein Beweis |
| Die 34 Fachgebiete | Landkarte, kein Fertigkeitsnachweis | 16.12.2026 | `Millennium/Fachgebiete-34.md` | Landkarte |
| Fachgebiete-Nachtrag | 6 S-Gebiete und 5 offene Anschlüsse übersetzt | 23.12.2026 | `Millennium/Fachgebiete-Nachtrag.md` | Übersetzung |
| Grundsprache-Modulverbindung | FORM in jeder Box, Fachsprache im Inhalt | 9.12.2026 | `Millennium/Grundsprache-Modulverbindung.md` | Arbeitsdokument |
| Schattenketten-Positionsformel | Herkunft, Herleitung, Gegenproben, Prüfung | 13.12.2026 | `Millennium/Schattenketten-Positionsformel.md` | Im Modell bewiesen + nachgeprüft |
| Das Rätselregister (RR-01 + Wiederaufnahme) | M01–M06 + M-K01, eigene Fragen R-01–R-08 und U01–U04; Physik/Leben bleiben im Drive | 24.12.2026 | `Millennium/GroRaetselregister.md` | Fragenliste, keine Prüfung |
| Das Neun-Rätsel | Neun wohnt nicht in mod 26 (kein Faktor 3, reihenfolgeblind), sondern im Zahlwort-Selbsttest mod 9 | 09.12.2026 (Zettel V1.2), 24.12.2026 (abgeschrieben) | `Millennium/GroNeunRaetsel.md` | Nachgerechnet auf dem Zettel; hier abgeschrieben, nichts neu geprüft |
| Goldener Blitz: Zwischenpaare und sieben Aufgaben | Mittlere Paarsumme, Rückweg mit Startziffer, Gegenvergleich aller sieben | 13.12.2026 (Bericht), 24.12.2026 (aufgenommen) | `Millennium/GroZwischenpaare-Millennium.md` | Bericht zusammengetragen, nichts gelöst |
| Schattenbewegung und Doppelhelix | Blick aus der Kugel, Rohrdrall, Lücken | 14.12.2026 | `Doppelhelix.md` | Dokumentation, Winkel sind Modellannahmen |
| Die Ringentfaltung | Drei Linien (E, O, P) aus einer Kette, Übergänge und Rückweg auf 1..9 | 11.12.2026 | `Millennium/GroRingentfaltung.md` | Dokumentiert + nachgerechnet (10/10, 24.12.2026), Lean offen |
| Die zwei Grundbausteine | Unterschied und Bezug auf jeder Ebene; Wechselwirkung entsteht | 11.12.2026 | `Millennium/GroGrundbausteine.md` | Dokumentation, kein Beweis |
| GroCode | Die Programmiersprache (Erbe: Zuses Plankalkül) | 01.10.2026 | `GroCode/Blaupause.md` | Sprache, wissenschaftlich gegengecheckt (Urteil B) |
| GroCode-Gegencheck | GroCode gegen die Fachliteratur | 16.11.2026 | `GroCode/Wissenschaftlicher-Gegencheck.md` | Urteil B: Kern bestätigt, nichts im Widerspruch |
| Grundsprache als Sprachregister | Jeder Begriff in ein bis zwei Sätzen | 23.12.2026 | `Glossar.md` | Register |
| Die Collatz-Vermutung | Die Kette, die ihren Schritt vom Unterschied nimmt | 23.12.2026 | `Millennium/Collatz-Vermutung.md` | Übersetzung + Probe, kein Beweis |
| Die Goldbach-Vermutung | Der Rückweg der Addition mit unteilbaren Bausteinen | 23.12.2026 | `Millennium/Goldbach-Vermutung.md` | Übersetzung + Probe, kein Beweis |
| Die Primzahlzwillinge | Das Lücken-Rätsel; für p ≥ 5 ist die Mitte p+1 durch 6 teilbar | 23.12.2026 | `Millennium/Primzahlzwillinge.md` | Übersetzung + Probe + 1 bewiesener Lücken-Satz; Unendlichkeit offen |
| Die Wissenschafts-Rätsel | Das Kreuznetz: 351 Fachpaare, 27 Fachknoten, 10 Suchgruppen, 31 offene Querfragen | 09.12.2026 | `Wissenschaftsraetsel.md` | Dokumentation der Karte; Suchbezüge, keine Wirknachweise |
| Das Zettelkasten-Prinzip | Kennung und Datum je Zettel, R5, Lücken benennen; sechs Querwege zu den anderen Wissenschaften | Bestand 12.–18.12.2026 | `Zettelkasten.md` | Dokumentation des Arbeitsprinzips |

## Was bewusst draußen bleibt

Werkstatt-Fassungen (Winzling, La-Ola, GroDenKi, GroWissen, GroNetz), Gewichtsstände, persönliche Texte und Roheinkäufe bleiben im Drive-Bestand und in der Werkstatt — nach der Freigabe-Regel: Beweise, Prüfungen und fertige Dokumente öffentlich; Werkstatt und Persönliches privat.

## Wie alles geprüft wird

Siehe [Nachpruefen.md](Nachpruefen.md): nicht glauben, nachrechnen.

27.12.2026	Prüfstatus: GroRaetselVerbund 172 Sätze; allgemeine Prüfung offen	Navi (ChatGPT)	GroTeckMathe	Forschungsregister

## Nachtrag 28.12.2026: aktuell gezählter Lean-Dateibestand

28.12.2026	Dokumentationsabgleich	Vibe	GroTeckMathe	Forschungsregister

Der [Lean-Bestand vom 28.12.2026](Lean-Bestand-2026-12-28.md) ergänzt die ältere Tabelle oben um eine eindeutige Zählweise. Die dortigen Zahlen wurden statisch als `theorem`-Deklarationen je Datei gezählt. Sie enthalten Hilfssätze und sind keine Zahl unabhängiger Entdeckungen. `GroAllesPro.lean` ist eine Sammeldatei und wird nicht zu den Einzeldateien addiert.

Zwei Statusangaben sind zu präzisieren: `GroRingentfaltung.lean` mit 15 Deklarationen und `GroUniversalformel.lean` mit 17 Deklarationen sind vorhanden. Die Ringentfaltung ist damit nicht mehr „Lean offen“; die Universalformel ist in abgegrenzten Kernpunkten formalisiert. Allgemeine Perioden- und Rückwegsaussagen der Ringentfaltung werden durch die genannten endlichen Lean-Sätze nicht allgemein bewiesen. Die automatische Formelauswahl bleibt offen. Keine Lean-Datei wurde geändert.

28.12.2026	Lean-Bestand verlinkt; Originaltext unverändert	Vibe	GroTeckMathe	Forschungsregister

## Nachtrag 28.12.2026: PR #64 nach dem Bestands-Snapshot

28.12.2026	Nachtrag zu PR #64	Vibe	GroTeckMathe	Forschungsregister

Der oben als „aktuell gezählter Lean-Dateibestand“ bezeichnete Abschnitt bleibt die Momentaufnahme von `f60534c` mit 18 Lean-Dateien im Hauptordner. Nach dem Merge von [PR #64](https://github.com/dcgrosi/GroTeckMathe/pull/64) enthält `main` bei `497fc9b` zusätzlich [`GroMengenerhaltung.lean`](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroMengenerhaltung.lean) mit fünf statisch gezählten `theorem`-Deklarationen, also 19 Lean-Dateien im Hauptordner. Für den späteren Stand ist der ältere Abschnitt daher als historischer Snapshot zu lesen. Keine neue Lean-Ausführung und keine fachliche Abnahme.

28.12.2026	PR #64 nachgetragen; Originaltext unverändert	Vibe	GroTeckMathe	Forschungsregister


## Nachtrag 28.12.2026: Vorbereitete Rätselablage

Die neue [Ablage GroTeckRaetsel](GroTeckRaetsel/README.md) trennt die vorhandenen Arbeits-IDs in eigene Ordner. Sie enthält das [Rätselregister](GroTeckRaetsel/Raetselregister.md), Verweise auf den kanonischen Bestand und die ausdrücklich nicht abgenommenen Entwürfe zu R-02, R-06 und U04.

Freigegebener Code bleibt in diesem Repository führend. Die Ablage ist zunächst ein Sammel- und Übergabebestand für das von Dennis manuell anzulegende eigene Repository. Sie ist keine automatische Synchronisation und keine zweite fachliche Abnahme.

Der vollständige öffentliche Befund steht im [Gesamtabgleich](Abgleich-2026-12-28.md).

28.12.2026	Rätselablage als vorbereiteter Übergabebestand dokumentiert	Vibe	GroTeckMathe	Forschungsregister


## GroUniversalformel – veröffentlichter Forschungsbericht

29.12.2026	GroUniversalformel – veröffentlichter Forschungsbericht	Navi	GroTeckMathe	Publikationsverweis

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

[GroUniversalformel – Ein modularer Arbeitsrahmen für zulässige Berechnungen, Erhaltung und endliche Minimierung](https://doi.org/10.5281/zenodo.25754389) (Zenodo, 29.12.2026, Bericht, CC BY 4.0). DOI: `10.5281/zenodo.25754389`.

Der Bericht dokumentiert C = F(A,B), endliche Minimalität, explizite Rückwege und Mengenerhaltung mit abgegrenzten Beweisen. Neuere Lean-Formulierungen sind noch nicht formal kompiliert. Keine universelle Formelauswahl, keine Lösung eines Millenniumsproblems und keine externe Begutachtung behauptet. Codebezug: [fixierter Stand 115b8dd](https://github.com/dcgrosi/GroTeckMathe/tree/115b8dd2f06828415e511590d5a5a03e6f67a71f). Betrieblicher Ursprung: [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial.

29.12.2026	GroUniversalformel – veröffentlichter Forschungsbericht	Navi	GroTeckMathe	Publikationsverweis


## Nachtrag 29.12.2026: Bestand nach PR #76

29.12.2026	Lean-Bestand nach PR #76	Navi	GroTeckMathe	Bestandsprüfung

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

[PR #76](https://github.com/dcgrosi/GroTeckMathe/pull/76) wurde nach Freigabe übernommen. Auf dem fixierten [Commit 8ace8dc](https://github.com/dcgrosi/GroTeckMathe/tree/8ace8dc38590da103a0973468cfddd616618e02e) wurden 25 Lean-Dateien, 398 `theorem`-Deklarationen und 5 `example`-Deklarationen gezählt. 146 der Sätze stehen in der Sammeldatei `GroAllesPro.lean`; 252 außerhalb davon. Das ist eine Bestandszählung, keine Zahl unabhängiger Entdeckungen.

Die 15 neuen benannten Sätze des Ringverbunds und der Selbstprüfung sind vor Übernahme im [Lean-Prüflauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52529964064) mit 25/25 Dateien ohne `sorryAx` geprüft worden. [Hauptzweig-Gegenprüfung](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52530423954). Keine allgemeine Universalitäts- oder Millennium-Lösung und keine externe Fachabnahme beansprucht.

29.12.2026	Lean-Bestand nach PR #76	Navi	GroTeckMathe	Bestandsprüfung


## GroUniversalformel – veröffentlichter Forschungsverbund

29.12.2026	GroUniversalformel – Forschungsverbund	Navi	GroTeckMathe	Informationserhaltung

[Modularer Forschungsrahmen für Informationserhaltung, Beziehungen und dezentrale Systeme](Forschungsverbund/README.md). 398 bereits öffentlich gezählte Deklarationen im fixierten Ausgangsstand sowie neun zusätzliche lokal bestätigte Lean-Deklarationen; sieben Millennium-Arbeitsmodule, 34 Fachmodule, Satzmatrix, Ketten- und Zweiknotenmodell, reproduzierbare Python-Proben und Übersetzungstabelle aus Box 1. Keine eigene allgemeine Lösung eines offenen Millennium-Problems; Neuheit und produktive Netzimplementierung nicht nachgewiesen. Interne Werkstatt und Betriebsabläufe bleiben privat. Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [Zenodo-Basisbericht](https://doi.org/10.5281/zenodo.25754389) (fixierte frühere Fassung).

29.12.2026	Öffentliche Forschungsfassung nach Freigabe	Navi	GroTeckMathe	Informationserhaltung


[Persönlicher und betrieblicher Rückweg: öffentliche Projektübersicht von Dennis Christian Großer / GroTeck Hausmeisterservice](https://github.com/dcgrosi/dcgrosi/blob/main/Projekte.md) · [Zettelkasten-Prinzip](Zettelkasten.md). Gemeinsame Begriffe verbinden, Originalaussagen und Geltungsgrenzen getrennt erhalten.


## Nachtrag 29.12.2026 – GroEigeneRaetsel: neue formale Teilantworten

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). [Vier freigegebene Lean-Dateien und Fachbegriffe](Millennium/GroEigeneRaetsel-Lean.md) (34 Theorem-Deklarationen inklusive Hilfssätze, lokal Lean 4.37.1 erfolgreich, kein sorryAx). Gewichtsminimum für inverse Permutation, Zusatzalphabet bei endlicher Enumeration, Inklusions-Exklusions-Prinzip und weitere abgegrenzte Aussagen. Historische Zählungen bleiben erhalten; keine 34 unabhängigen neuen Entdeckungen oder allgemeinen Millennium-Lösungen. [Prüfprotokoll](Millennium/GroEigeneRaetsel-Lean-Protokoll.log).

## Nachtrag 30.12.2026 – Drei neue öffentliche Modellprüfberichte

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“

- [GroUniversalformel – M02: Auswahl und Mengenerhaltung (Modellprüfung zur Riemannschen Vermutung)](https://doi.org/10.5281/zenodo.25808890) · [GitHub-Original GT-M02-LEAN-3012](https://github.com/dcgrosi/GroTeckMathe/blob/76f7461b9d89579ec9e30f24fce774f7e2bd6362/Forschungsverbund/Teilloesungen/GT-M02-LEAN-3012.md) · Zenodo, 30.12.2026, CC BY 4.0.
- [GroUniversalformel – Modellprüfungen zu P versus NP, Hodge und Yang–Mills](https://doi.org/10.5281/zenodo.25808968) · [GitHub-Original GT-MILL-DREI-3012](https://github.com/dcgrosi/GroTeckMathe/blob/bfeefba438d445a4a30cd1b6d4c248f57560fb0c/Forschungsverbund/Teilloesungen/GT-MILL-DREI-3012.md) · Zenodo, 30.12.2026, CC BY 4.0.
- [GroUniversalformel – Sieben Millennium-Fragen: Ergänzende Modellprüfungen und Beweisgrenzen](https://doi.org/10.5281/zenodo.25810526) · [GitHub-Original GT-MILL-VIER-3012](https://github.com/dcgrosi/GroTeckMathe/blob/26386541632e7693c8f90162dc6e4c3bdc30af1e/Forschungsverbund/Teilloesungen/GT-MILL-VIER-3012.md) · Zenodo, 30.12.2026, CC BY 4.0.

Die drei Originaldateien wurden unverändert auf Zenodo veröffentlicht und mit ihren GitHub-Quellen per Prüfsumme abgeglichen. Die Berichte dokumentieren abgegrenzte Modellbeweise und Gegenproben; keine allgemeine Lösung eines Millennium-Problems und keine unabhängige Begutachtung. [Öffentliches Autorenprofil mit Publikationsübersicht](https://github.com/dcgrosi/dcgrosi/blob/main/README.md).

30.12.2026 · Publikationsrückweg · Navi, im Auftrag Dennis Christian Großer · GroTeckMathe · Originalberichte unverändert.

## Nachtrag 31.12.2026 – Zwei ergänzende Zenodo-Verweise

- [GroUniversalformel – Zwei Millennium-Prüfrunden und mathematische Modellbeweise](https://doi.org/10.5281/zenodo.25772695) dokumentiert die beiden Prüfrunden vor den drei Einzelberichten vom 30.12.
- [Wie weit komme ich mit Reden?](https://doi.org/10.5281/zenodo.25793452) ordnet die mathematischen Arbeiten in die übergeordnete Forschung ein.

Beide Berichte stehen auch in der [Publikationsübersicht von Dennis Christian Großer](https://github.com/dcgrosi/dcgrosi/blob/main/README.md). Der Nachtrag ergänzt die Quellen. Die bisherigen Beweis- und Prüfstände bleiben unverändert.

31.12.2026 · GroTeckMathe · Registerpflege mit ChatGPT im Auftrag von Dennis Christian Großer

## Fachprüfmappe – 31.12.2026

[Originalfragen, mathematische Fachnamen und nachgewiesene Teilergebnisse](Forschungsverbund/Teilloesungen/Fachnamen/README.md). Verweist auf 101 bestehende Registerkarten; keine Umbenennung oder Änderung der Originalbeweise.


## GT-GITLAB-PRUEFSTAND-3112 – einmalige Gegenprüfung

31.12.2026 · [Öffentlicher GitLab-Prüfstand](https://gitlab.com/dcgrosi/groteck-pruefstand) · [gezielt gestartete Pipeline #2](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3267203481). Fixierte öffentliche Quellen: GroTeckMathe `980a695cc77cda2fc075c42b4f8eb59f4af23861` (53 Lean-Dateien), GroTest Modulbaukasten `972f3f4b4dbdb78b9bd1d4a35483f7fbfa802603` (Selbstprüfer). Ein GitLab-Job erfolgreich abgeschlossen: 53/53 unterschiedliche Lean-Dateien jeweils einmal, 39/39 Manifest-Prüfsummen, 14 Testprogramme mit 325/325 begrenzten Prüfpunkten, 21/21 Modulregister-Tests, zwei Quellcommit-Identitäten bestätigt; keine sorry-Warnung oder sorryAx im Protokoll. [Original-Jobprotokoll](https://gitlab.com/dcgrosi/groteck-pruefstand/-/jobs/19433559006), Dauer 103,68 Sekunden, kein Retry. Die Originalbeweise bleiben unverändert, private Quellen werden nicht übertragen. Keine neue GitHub-CI.


## GT-3112 – fachlich benannte Teilresultate, 31.12.2026
Vier zahlentheoretische Korrekturdeklarationen und acht Spiegelmitten-Deklarationen wurden in zwei getrennten internen Lean-4.37.1-Läufen ohne `sorryAx` geprüft. Öffentlicher Registerverweis, kein privater Quellcode, keine allgemeine Rätsellösung und keine externe Fachabnahme. [Zahlentheorie und Spiegelmitten – 12 formale Deklarationen](Forschungsverbund/Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md). Keine neue GitHub-CI; die öffentlich gezählten 53 Lean-Dateien sind weiterhin der separat geprüfte Stand.

### Zenodo-Teilbericht: vier formal geprüfte zahlentheoretische Aussagen (31.12.2026)
[DOI 10.5281/zenodo.25823658](https://doi.org/10.5281/zenodo.25823658) · Report v1, Open, CC BY 4.0, Dennis Christian Großer, ORCID 0009-0001-0727-9505. Vier korrigierte Lean-Aussagen zu Collatz-Schritten, Primzahlzwillings-Mittelpunkten und Quadratdifferenz; kein allgemeiner Vermutungsbeweis. Veröffentlichung und beide Dateiprüfsummen verifiziert.

### GitLab-Gegenprüfung der neuen öffentlichen Lean-Quellen – 31.12.2026
[ATG-Teilmodell](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3268211624): zwei neue Lean-Dateien und zehn Deklarationen ohne `sorryAx`, 89.625 Seiten-Tripel und 1.296 Koeffizienten, fixierter öffentlicher Quellstand `39976480e710a573fb02a5928d62d85f0546e201` im ATG-Prüfzweig. [GroCode-Rechenkern](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3268221782): neun Deklarationen erfolgreich. Zusammen mit 53 Dateien aus dem vorherigen öffentlichen GitLab-Prüflauf sind 56 unterschiedliche öffentliche Datei-Inhalte geprüft (keine neue allgemeine Millennium- oder ATG-Lösung, keine Neuheitsbehauptung). Autor ORCID 0009-0001-0727-9505; KI-Mitwirkung dokumentiert.


## GT-MAT-NULLPUNKT-3112 · 31.12.2026

[GroNullpunkt – die Fünf als Ursprung](Forschungsverbund/Teilloesungen/GT-MAT-NULLPUNKT-3112.md): affiner Koordinatenwechsel u=x−5 mit Rückweg x=u+5; Spiegelung um Fünf wird u↦−u. Die transformierte Zahlenkette und 24er-/72er-Ringbahnen erhalten ihre Struktur bei gemeinsam transformierten Operationen (Konjugation). Algebraische Herleitung; Gegenproben 81/81 Paarübergänge mod 9, 729/729 mod 27, 72/72 Schattenbeobachtungen, 198/198 ungekürzte Kettenschritte. Neue Lean-Abnahme offen; keine neue allgemeine Rätsellösung und kein physikalisches Kugelmodell. Originale unverändert. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## GT-MAT-ROLL-RAETSEL-3112 · 31.12.2026

[Rollende Nullpunkt-Kugel – Einzelnachprüfung aller zwölf eigenen Rätsel](https://github.com/dcgrosi/GroTeckMathe/blob/3fbe1d50ec1f02fa9180a4ddee2e7e4560f60fa4/Forschungsverbund/Teilloesungen/GT-MAT-NULLPUNKT-3112.md#nachtrag-rollende-nullpunkt-kugel-und-die-zwölf-eigenen-rätsel): drei begrenzte Bausteine (wechselnder Rahmen mit exakter Inversen, exakte Kandidatenzahl bei fehlenden Rahmenparametern, kürzester bidirektionaler Einheitsweg im Zyklus). R-04/R-05/U01/U03/U04 direkte Teilanschlüsse, alle R-01…R-08 und U01…U04 einzeln bewertet. 538.002/538.002 Wechselrahmenfälle, 810/810 Mehrdeutigkeitsfälle in beiden Kategorien, 52.416/52.416 Zyklusabstände; 7.371/7.371 feste Rahmenzustände. Keine neue Lean-Abnahme, allgemeine Rätselabschlüsse oder sichere Verschlüsselung behauptet. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial.


## GT-MAT-ROLL-MINIMUM-3112 · 31.12.2026

[Universalformel – notwendige Rahmeninformation nach mehreren Schritten](https://github.com/dcgrosi/GroTeckMathe/blob/99540ad4c75cfd14b7a8c480b7c4d4cba6e23a84/Forschungsverbund/Teilloesungen/GT-MAT-NULLPUNKT-3112.md#nachtrag-universalformel-wählt-den-kleinsten-ausreichenden-rückweg). Innere Rahmenwechsel kürzen sich; je nach gesuchter Information genügt der Endrahmen. Bei unbekannten freien Anfangs- und Endachsen und n bekannten Schritten genau m²/gcd(m,fₙ) mögliche transformierte Eingangskoordinatenpaare (fₙ normale Fibonacci-Hilfsfolge). 315/315 Faserzählungen und 22.113/22.113 vierstufige Rahmenfolgen erfolgreich; algebraisch hergeleitet, keine neue Lean-Abnahme. R-04/U01/U03/U04 und R-05 als direkter Prüfanschluss, R-03 Bezugsanschluss. Keine allgemeine Rätsellösung und kein Geheimschutz. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial.


## GT-MAT-ROLL-LEAN-3112 – Formale GitLab-Gegenprüfung

31.12.2026	Rollender Rahmen, Universalformel – Lean	Dennis Christian Großer / Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-LEAN-3112

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial. Öffentlicher eigenständiger [Lean-Quelltext](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/6b57d6b109130362bf8261a6363ae3af3ef9e8f3/GroRollRahmen.lean), exakt zurückgelesen, Lean 4.37.1. [GitLab-Prüflauf](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3269237705) SUCCESS (48 s), Job [19446434971](https://gitlab.com/dcgrosi/groteck-pruefstand/-/jobs/19446434971), 15/15 Satz- und Axiomabfragen ohne sorryAx. Erster [Prüflauf](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3269232871) FAIL (61 s): Nat-zu-Int-Typinferenz in endlicher Beispielzählung, 14 andere Axiomabfragen ohne sorryAx; korrigiert durch ausdrücklich typisierten Nat-Parameter und Int.ofNat. Originalfehlversuch erhalten. Kein erneuter Gesamtlauf oder Zusatzkauf.

Formal bestätigt: beide Inversen für ganzzahligen Paarschritt und Rahmen, Roll-Konjugation und beide Roll-Inversen, Kürzen beliebig vieler Zwischenrahmen per Induktion, Rekonstruktion des Anfangszustands aus dem Endrahmen (GroEndrahmenGenuegt), eindeutige Rückgewinnung der beiden Rahmenparameter im ganzzahligen Ein-Schritt-Modell, Differenzrekursion der rückwärts entfalteten Hilfsfolge, sechs konkrete modulare Differenzbild-Zählungen. Allgemeine endliche Faserzahl m²/gcd(m,fₙ) ist weiterhin schriftlich hergeleitet und separat rechnerisch geprüft, **noch nicht allgemein in Lean formalisiert**. Kein allgemeiner Rätselabschluss, keine kryptographische oder physikalische Freigabe. Quelltext auf GitLab öffentlicher Prüfzweig, kein Merge auf GitLab main oder neuer GitHub-CI-Lauf.

31.12.2026	15/15 GitLab-Lean-Axiomabfragen ohne sorryAx; allgemeine Faserzahl formal offen	Navi (KI-Unterstützung)	GroTeckMathe	GT-MAT-ROLL-LEAN-3112


## GT-RINGWECHSEL-0101
[Quellbeleg und Gegenprobe](https://github.com/dcgrosi/GroTeckMathe/blob/88ea76332f98cd7733025ef0d240617ea306c8ee/GroTeckRaetsel/Ringgegenprobe-GitLab.md#gt-ringwechsel-0101--allgemeine-dreierpotenz-ringwechselregel) · GitLab #3271460542 PASS, 4 benannte Lean-Axiomabfragen ohne sorryAx; definierte Umschaltregel modulo 3^(k+1), Periode 8·9^k, frühere Wiederholung ausgeschlossen, besuchte Zustände primitiv. 531440 Zustände in sechs endlichen unabhängigen Gegenproben; drei Skalen-Negativkontrollen. Keine Aussage über andere Regeln oder Moduli. Fehlversuche erhalten, keine unabhängige Begutachtung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## GT-RINGWECHSEL-RUECKWEG-0101
[Neue drei geprüfte Aussagen und Gegenproben](https://github.com/dcgrosi/GroTeckMathe/blob/b1993ae869897efd5e2c09c4fb969cb868ce6737/GroTeckRaetsel/Ringgegenprobe-GitLab.md#gt-ringwechsel-rueckweg-0101) – GitLab #3271472116 success, sieben Axiomabfragen ohne sorryAx (vier bereits zuvor, drei neu: mismatch, restore, inverseBoth). 28.602 Mismatch-, 915.264 Restore- und 1.195.740 Inversenproben bestanden nach Korrektur des eigenen JS-Testaufrufs; Fehlerspur erhalten. Geltung nur im definierten Umschaltmodell, keine unabhängige Begutachtung.


## GT-RINGWECHSEL-0101 – reproduzierbare Nachrechnung

01.01.2027 · Dennis Christian Großer / Navi (KI-Unterstützung) · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).

[Präzisierter Ringbericht am fixierten Quellstand](https://github.com/dcgrosi/GroTeckMathe/blob/cec50b75b73f6a7163c7b73710802e4fc14d7bb6/GroTeckRaetsel/Ringgegenprobe-GitLab.md) · [Eigenständiges JavaScript-Prüfskript](https://github.com/dcgrosi/GroTeckMathe/blob/cec50b75b73f6a7163c7b73710802e4fc14d7bb6/GroTeckRaetsel/GT-RINGWECHSEL-0101-Nachrechnung.js). Lokal mit Node.js ohne Zusatzbibliotheken und Netz ausführbar. Erwartet: 531.440 Ringzustände, 28.602 Mismatch-, 915.264 Restore- und 1.195.740 Inversenprüfungen, jeweils ohne Abweichung im abgegrenzten Test. Der Bericht hält die Skalen-Negativkontrollen und den korrigierten Testaufruf fest; die erste Wiederholung eines bereits besuchten Zustands ist nicht mit der Rückkehr zum Start zu verwechseln.

Die früheren fixierten Lean-Belege und Fehlversuche bleiben unverändert. Dieses Skript stellt die endliche numerische Nachrechnung bereit, keinen zusätzlichen allgemeinen formalen Satz, keine neue CI oder externe Begutachtung. [Öffentliche Projektübersicht und betrieblicher Rückweg](https://github.com/dcgrosi/dcgrosi/blob/main/Projekte.md).


## Satzbestand 01.01.2027 – 883 vor dem neuen Lean-Paket
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). [Nachzählung, 74 Quelldateien, Prüfstatus und 15 neue formale Aussagen](Forschungsverbund/Veroeffentlichungen/Satzbestand-0101.md). 883 Deklarationen vor dem Paket; mit 15 neuen insgesamt 898 in derselben Zählbasis, ohne korrigierte Beweisfassungen doppelt als neue Forschung zu zählen. Keine allgemeinen Millennium-Lösungen oder 898 eigenständige Entdeckungen.


## GT-MAT-PUB-0201 · 02.01.2027
[GT-MAT-PUB-0201, Quellen und Prüfprotokolle](Forschungsverbund/Veroeffentlichungen/Lean-Quellen-0201/README.md) · 84 einzeln geprüfte Deklarationen, darunter 23 Korrekturfassungen; zwei weitere Mathlib-Quellen-Aussagen separat öffentlich. [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Historische Originale erhalten.


## GT-MAT-120-0201 · 02.01.2027
[Zentraler GitHub-Zugriff: 120 weitere geprüfte Deklarationen](Forschungsverbund/Veroeffentlichungen/Referenzquellen-0201/README.md) – 9 Originalquellen, alle Satznamen und bytegleiche Lesekopien mit Herkunft/Prüfstatus; kein neues Ergebnis oder zweiter Fachbestand. ORCID 0009-0001-0727-9505 · KI-Unterstützung ausgewiesen.


## GT-MAT-UNIVERSAL-SELBST-0201 · 02.01.2027
[Universalformel im eigenen mathematischen Bestand: Ring-Faser-Minimum, 72er-Anzeige, R-05 und Quersummen-Rückweg](Forschungsverbund/Teilloesungen/GT-MAT-UNIVERSAL-SELBST-0201.md). Forschungsimpuls Dennis Christian Großer, Gegenprüfungen und Herleitung KI-unterstützt. 2.100 Kombinationen, 4.812.000 endliche Index-Ziel-Auswertungen über Ringebenen (einschließlich der ersten 600 Kombinationen); vorhandene unbeschränkte Neunerreduktion GroRingentfaltung.D wiedergefunden, Nullkonvention ausdrücklich getrennt. Reproduzierbarer JavaScript-Block; keine neue Lean-Abnahme, keine Erhöhung der Satzzahl, keine Neuheitsbehauptung. [ORCID](https://orcid.org/0009-0001-0727-9505).


## GT-QUANTENSCHUTZ-0201 · 02.01.2027
[Öffentlicher GroTest-Forschungsnachtrag: Quantenschutz, Herkunft und Beziehungsnetz](https://github.com/dcgrosi/GroTest/tree/main/Forschung/GT-QUANTENSCHUTZ-0201). Dennis Christian Großer · ORCID 0009-0001-0727-9505 · KI-Unterstützung Navi. 17/17 erwartete Softwareprüfbeobachtungen inklusive zweier Grenzen, 5/5 exakt ausgeführte quantenmathematische Standardbeispiele. Historischer Ursprung 14.09. und 16.10.2026. Keine neuen Lean-Satzdeklarationen, kein Quantencomputer, keine neue physikalische Theorie und keine unabhängige Begutachtung.
