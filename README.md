28.12.2026	GroTeckMathe	Dennis C. Großer	GroTeck	GroTeckMathe

# GroTeckMathe

[![Lean-Gegenprüfung](https://github.com/dcgrosi/GroTeckMathe/actions/workflows/lean-gegenpruefung.yml/badge.svg)](https://github.com/dcgrosi/GroTeckMathe/actions/workflows/lean-gegenpruefung.yml)

**Mathematische Forschung bei GroTeck**

[Öffentliche Projektübersicht](https://github.com/dcgrosi/dcgrosi/blob/main/Projekte.md) · [Forschungsregister](Forschungsregister.md) · [Prüfanleitung](Nachpruefen.md)

**[Mathematische Projektordner – sieben getrennte Arbeitsbereiche](Projekte/README.md)** · alle 46 Lean-Dateien nach Themen erschlossen; Originalpfade, Prüfworkflow und historische Publikationen bleiben erhalten.

Der am **01.09.2026** gegründete [GroTeck Hausmeisterservice](https://groteck.de/) ist betrieblicher Ursprung und Auftraggeber der eigenen GroTeck-Projekte. Aus der Planung von Arbeitsabläufen entstand unter anderem die Frage, wie man unter zulässigen Lösungen die mit dem geringsten Aufwand findet. [GroWissen](GroWissen/README.md) verbindet Praxisbeispiele und Gegenproben.

Autor: Dennis C. Großer
Persönliche Forscherkennung: [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

![GroTeck – GroTeckMathe](GroTeck-Vorschau.png)


Forschungsstand: 28. Dezember 2026

**Lean-Bestand (Stichtag 28.12.2026):** 339 theorem/lemma-Deklarationen in 19 Lean-Dateien (rohe Zählung aller Deklarationen), davon 172 im zentralen Verbund GroRaetselVerbund geprüft (kein `sorry`). Siehe [Lean-Bestand-2026-12-28.md](Lean-Bestand-2026-12-28.md).

**Geprüfter Zuwachs (26.12.2026):** [GroModulbauplan.lean](GroModulbauplan.lean) — die kleinste sinnvollste Verbindung. Laut Prüfvermerk wurde der Stand separat mit Lean 4.37.1 durch Navi ausgeführt: drei Sätze (`GroVierBedingungen`, `GroMinimum`, `GroKleinsteSinnvollsteVerbindung`) und fünf Originalbeispiele bestanden, kein `sorry`. Bewiesen ist die Existenz eines kostenminimalen zulässigen Kandidaten, sofern mindestens einer vorhanden ist; keine universelle Kostenfunktion, keine eindeutige Minimallösung und keine Prüfung realer Freigaben.

**Neue Rechenprobe (27.12.2026):** [GroSudoku](Millennium/GroSudoku.md) verbindet drei Feldbezüge mit einer Gruppenprüfung. Ein veröffentlichtes 9×9-Beispiel wurde vollständig gelöst; die getrennte Vergleichssuche bestätigt die eindeutige Lösung (81/81). Rechenprobe, kein neuer Lean-Satz und kein Beweis von P=NP.

**Letzter geprüfter Lean-Verbund (27.12.2026):** [GroRaetselVerbund](GroRaetselVerbund.md): 12 formale Abnahmesätze und 11 Verbindungssätze mit 149 bestehenden theorem-Deklarationen gemeinsam geprüft (172, kein `sorryAx`). Die alten Dateien bleiben unverändert; offene Forschungsfragen bleiben offen.

## Die Sprache von vorn
Neu hier? Das [Glossar](Glossar.md) erklärt in ein bis zwei Sätzen jeden Begriff der Sprache — von Unterschied, Bezug und Wechselwirkung über Kugel, Kette, Schatten und Bausteine bis zu FORM, TÜR und R5, jeweils mit dem Ort des Beweises.

## Hausordnung
Dieses Haus hat zwei Ansichten, und beide müssen angenehm passen: die **Menschenansicht** — diese Seite, das Glossar, die Startseite, alles zum Lesen — und die **Maschinenansicht** — Zweige, Beweisläufe, Freigaben, alles zum Nachrechnen. Der Hauptschalter (`main`) soll tief bleiben: Änderungen sollen über einen Vorschlag und eine Freigabe laufen. Technisch ist der Zweigschutz am 26. Dezember 2026 noch nicht aktiviert; [Nachpruefen.md](Nachpruefen.md) dokumentiert den aktuellen Stand und den Weg dorthin. Die Freigabe-Sprache ist einfach — der Hausmeister sagt, was er gebaut hat, und Dennis sagt „gib frei".

## Dokumentstandard: Kopfzeile und gespiegelte Fußzeile
Neue oder aktiv bearbeitete Zettel beginnen mit einer einzigen, tabgetrennten Kopfzeile ohne Feldbezeichnungen:

`Erstelldatum	Überschrift	Ersteller	übergeordnetes Modul	bearbeitetes Modul`

Die letzte Zeile ist die gespiegelte Fußzeile:

`Änderungsdatum	Prüf-/Statusstand	Bearbeiter	übergeordnetes Modul	bearbeitetes Modul`

Das Erstelldatum und die ursprüngliche Kopfzeile bleiben unverändert. Lesen allein ändert die Fußzeile nicht. Historische Originale bleiben wegen R5 unverändert; der Standard gilt für neue und aktiv bearbeitete Fassungen.

## Gegenstand
Untersuchung mathematischer Beziehungen, Spiegelungen, geschlossener Wege und der Rekonstruktion von Ausgangszuständen.

## Neue Forschungseinheit: der Modulbauplan
[GroModulbauplan.lean](GroModulbauplan.lean) formalisiert die kleinste sinnvollste Verbindung als Bool-Prüfer für vier Bedingungen: Erhaltung, Vollständigkeit, Freigabe und Eindeutigkeit. Laut Prüfvermerk wurde der Stand separat mit Lean 4.37.1 geprüft: drei Sätze und fünf Originalbeispiele bestanden, kein `sorry`. Im Modell ist die Existenz eines kostenminimalen zulässigen Kandidaten bewiesen, sofern mindestens einer vorhanden ist. Die tatsächliche Erfüllung in einem realen Dokument, eine universelle Kostenfunktion, eine eindeutige Minimallösung und Manipulationssicherheit bleiben offen.

## Erste Forschungseinheit
Fünfzehn formalisierte Sätze zur Spiegelung S(x) = 10 − x im natürlichen Zahlenraum von eins bis neun. Die Mitte ist die 5: sie bleibt bei der Spiegelung stehen und ist die einzige Zahl, die nicht wandert. Der Lean-Quelltext dient der unabhängigen Überprüfung. Unabhängiger Lean-Lauf: bestanden (23. Dezember 2026), kein sorry, nur die Grundaxiome von Lean.

## Zweite Forschungseinheit
Acht Kugel-Sätze (GroKugel.lean): Die Kugel liegt auf der 5, der Mitte des Zahlenraums. Sie bleibt bei der Spiegelung liegen und ist die einzige Ruhestelle. Jeder Weg von einer Zahl zu ihrer Spiegelung führt über die Kugel, und der Abstand zur Kugel bleibt erhalten, nur die Seite wechselt. Unabhängiger Lean-Lauf: bestanden (23. Dezember 2026), kein sorry.

## Dritte Forschungseinheit
Sechs Ring-Sätze (GroRingpruefung.lean): Die Ringprüfung vom 14.12.2026 ist nicht nur nachgerechnet, sondern als Beweis formalisiert. Maschinell geprüft in Lean: der Ringschluss an allen 24 Plätzen, die genau vier Paare (2/2, 3/6, 5/8, 9/9), alle 24 Drehstellungen der Treffer-Tabelle, die zwei lückenlosen Spiegelachsen 4/16 und 10/22 mit entgegengesetzter Phase, und die Schattenprobe mit Treffern bei Schritt 1, 19, 25 und 43. Alle sechs Sätze ohne Grundaxiome bewiesen. Und seit dem 23. Dezember 2026: der 24er-Rhythmus (`GroRhythmus24`) — 24 Schritte weiter in der Fibonacci-Kette kehren die Quersummen zurück, bewiesen über den Pisano-Sprung bei 9, mit nur den Grundaxiomen von Lean.

## Vierte Forschungseinheit
Vierzehn Schattenkugel-Sätze (GroSchattenkugel.lean): Die Negative Welt als Spiegelbild der Lichtwelt. Zwei Kugeln, +5 und −5, ruhen je in ihrer Welt; jede Seite spiegelt in sich, kein Zahl verlässt seine Welt. Der Gegensatz-Satz: die Schattenwelt spiegelt überall das Entgegen­gesetzte, S−(−x) = −S+(x). Der Naht-Befund: an der Grenze bricht die Eindeutigkeit — +10 und −10 spiegeln beide auf die Null (Bruch-Satz), und die Null hat zwei widersprüchliche Spiegelpartner (Doppeltür-Satz). Die Schattenwelt ist vollwertig, aber die Nahtstelle verliert die Rückfrage „woher kommst du?". Alle Sätze mit Lean bewiesen (23. Dezember 2026), nur die Grundaxiome.

## Fünfte Forschungseinheit
Acht Goldene-Blitz-Sätze (GroGoldenerBlitz.lean): das Blitz-Prinzip aus Dennis' Luna-Berichten vom 17.12.2026 als Mathematik. Der Blitz lernt über seinen Speicher: vor dem ersten Durchgang kostet der Weg Aufwand 1, nach der Bestätigung 0. Der Speicher-Satz: einmal bestätigt, bleibt bestätigt, egal wie oft der Blitz läuft. Warten ohne Durchgang ändert den Aufwand nicht. Ein künstlicher Widerspruch sperrt den direkten Weg; der Umweg kostet 2, bleibt aber begehbar. Dies ist das Prinzip als Beweis, nicht die Werkstatt-Software. Alle Sätze ohne Grundaxiome bewiesen (23. Dezember 2026).

## Sechste Forschungseinheit
Sechs Luopan-Sätze (GroLuopan.lean): die Arbeitsoberfläche vom 15.12.2026 als Mathematik. Ein Ort ist ein Weg von der Wurzel; die Wurzel bleibt gleich, der Rückweg ist offen. Die Rückreise der Verbindung ist die umgekehrte Verbindung, wer sich mit sich selbst verbindet, läuft einen geschlossenen Rundweg. Jeder Weg teilt sich an jeder Stelle in angekommenen Teil und Restweg (Zwischenhalt), und der Rückweg kostet keinen Schritt mehr als der Hinweg — so wenig wie nötig. Alle Sätze mit Lean bewiesen (23. Dezember 2026).

## GroCode — Programmieren auf Deutsch
Dennis' eigene Programmiersprache (entstanden mit Kimi und Claude, Erbe: Zuses Plankalkül). Im Ordner [GroCode/](GroCode/): die Blaupause (Sprach-Definition), der Interpreter, die Spiegelung aus der ersten Forschungseinheit als GroCode-Programm, der Kugelweg über den Spiegelwesen-Graphen mit Prüfstand (2500 Wegvergleiche identisch, am 23.12.2026 hier erneut bestanden), und der wissenschaftliche Gegencheck: GroCode Stück für Stück gegen die Fachliteratur gelegt — Urteil B, Kern bestätigt, nichts im Widerspruch, die Neuheit liegt in der Kombination.

## Die Prüfzahl V2 (Haus-Chiffre)
[Prüfzahl-V2.md](GroPruefzahl-V2.md): der Fingerabdruck für Worte — aus 1 bis 20 Großbuchstaben werden acht Zahlen zwischen 0 und 25, als deutsche Worte ausgeschrieben; wer einen Buchstaben dreht, fällt auf (EINUNDZWANZIG ≠ ZWANZIGUNDEINS). Integritätsprüfung, keine Verschlüsselung. Hier steht die Beschreibung des Weges — der lauffähige Werkzeugkasten (Luna-Modul LUNA/M13.2) bleibt privat (Schutzhaltung vom 05.12.2026).

## Siebte Forschungseinheit
Millennium-Übersetzungen (Ordner [Millennium/](Millennium/)): die Universalformel C = F(A,B) als kleinster Baustein der Sprache (dokumentiert, kein Beweis), die sieben Millenniumsprobleme in Dennis' Sprache übersetzt (Übersetzung, kein Beweis — so steht es im Original, und so bleibt es), die ABC-Vermutung als zweiter großer Prüfpfad (Referat vom 9.12.2026, kein Beweis), die Landkarte der 34 Fachgebiete, der Nachtrag mit den sechs noch offenen Gebieten und fünf Anschlüssen (23.12.2026), und als eigene Entdeckung die Positionsformel der Schattenketten: die Position in der Kette aus der Zerlegung des Schattens zurückrechnen — im definierten Modell bewiesen und am 23.12.2026 unabhängig nachgeprüft, alle 240 Positionen und alle 216 Umlauf-Vergleiche bestätigt.

## Schattenbewegung und Doppelhelix (Dokumentation)
[Doppelhelix.md](Doppelhelix.md): die zwei Forschungsnachträge vom 14.12.2026 — der Blick aus der Kugel durch die Beziehungsstrahlen, die Animation Rohrdrall (drill.py, Winkel als Modellannahmen), die Gegenprobe mit den Schatten (deren Treffer bei 1, 19, 25 und 43 inzwischen als `GroSchattenProbe` bewiesen sind), die Lücken und die drei Rückwege. Dokumentation, kein Beweis: die Helix-Geometrie ist nicht hergeleitet, physikalische Fragen bleiben als offene Fragen benannt.

## Achte Forschungseinheit
Die Positionsformel der Schattenketten als Lean-Beweis (GroPositionen.lean): Der linke Schatten L(n) = a(n) − 1 zerfällt in verschiedene, nicht benachbarte Bausteine der Liste 1, 2, 3, 5, 8, …, jeweils der größte zuerst. Bewiesen: die Zerlegung selbst (Summe, Anzahl, kleinster Baustein), die Eindeutigkeit der Position aus dem Hauptwert, die Positionsformel — b = 1 ergibt n = 2k − 1, b = 2 ergibt n = 2k —, der Umlauf-Takt (24 Schritte weiter: genau 12 Bausteine mehr), und die Gegenproben aus der Notiz (232 → Platz 11, 376 → Platz 12, Rundreise über alle 24 Plätze des ersten Umlaufs). Nur die Grundaxiome von Lean (23. Dezember 2026).

## Die Collatz-Kette
Rätsel 9 (Datei `GroCollatz.lean` und [Millennium/Collatz-Vermutung.md](Millennium/Collatz-Vermutung.md)): die Kette, die ihren Schritt vom Unterschied nimmt — gerade halbieren, ungerade verdreifachen und eins dazugeben. Die Vermutung (jede Kette kehrt zur 1 zurück) ist offen und wird nicht beansprucht. Im Haus stehen: die Übersetzung, die Rechenprobe (alle 1.000.000 Startwerte bis zur Million erreichen die 1, längste Kette 524 Schritte bei Start 837799), und die Lean-Probe der ersten acht Startwerte — darunter der Weg des Anfangspaares: 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1, über die Kugel. Probe ist nicht Beweis — genau darum geht es.

## Das Paar-Modell
Elf Sätze zur Paar-Kette (2,3) → (3,5) → (5,8) …, jede Ziffer auf 1 bis 9 reduziert (0 heißt 9): Hinweg T und Rückweg R heben sich auf, die Spiegelung kehrt sich selbst um, der Kettenschritt hat Periode 24 (Fixpunkte: 1 nach einem, 9 nach acht, alle 81 nach 24 Schritten). Und die korrigierte Stelle vom 22.12.2026: Am Anfangspaar kehrt die Spiegelung den Schritt **nicht** um — der ältere Satz `schattenweg` wurde von `decide` widerlegt und steht nirgends mehr. Auf den Ziffern gilt die Spiegelregel s∘t∘s = t⁻¹. Ein Prüfmodell der Kette, kein Millenniums-Beweis; siehe `GroPaarmodell.lean` und [Forschungsregister.md](Forschungsregister.md).

## Die kleinen Rätsel
Neben den großen stehen die klassischen kleinen: die **Goldbach-Vermutung** (der Rückweg der Addition: jede gerade Zahl ab 4 als Summe zweier Primzahlen — Übersetzung und Probe bis 1.000.000, siehe [Millennium/Goldbach-Vermutung.md](Millennium/Goldbach-Vermutung.md)) und die **Primzahlzwillinge** (das Lücken-Rätsel — Übersetzung, Probe mit 8.169 Paaren unter 1.000.000, und als Beweis der Lücken-Satz `GroZwillingMitteSechs` in `GroZwillinge.lean`: für p ≥ 5 ist die Mitte p+1 durch 6 teilbar; siehe [Millennium/Primzahlzwillinge.md](Millennium/Primzahlzwillinge.md)). Die Vermutungen selbst bleiben offen und werden nicht beansprucht.
## Die Wissenschafts-Rätsel
Neben den Mathe-Rätseln der Kreuznetz-Flügel: [Wissenschaftsraetsel.md](Wissenschaftsraetsel.md) — das Wissenschaftskreuznetz vom 09.12.2026: 351 Fachpaare über 27 Fachknoten (Physik, Biologie, Musik, Psychologie, Recht, Astronomie …), verdichtet zu zehn Suchgruppen, mit den Frageformulierungen als Rätseln („Rhythmus, Zeichen und Bedeutung", „Schall und musikalische Wahrnehmung", „Neuronale Rückmeldung und Gedächtnismodelle", „Falsifikation und Software-Gegenprobe" …) und 31 offenen Querfragen. Dokumentation der Karte — Suchbezüge, keine bewiesenen Wirkungen; die 31 offenen Fragen bleiben offene Fragen.

## Das Zettelkasten-Prinzip
Die Ordnung hinter allem: [Zettelkasten.md](Zettelkasten.md) — Kennung und Datum je Zettel, Originale nie überschrieben (R5), Lücken benannt statt gefüllt, und die Regel: nicht alles wissen, sondern wissen, wo es steht. 20.365 Kennungen aus 48 Quelldateien im Zettelregister, 7 Bände mit 3.789 Seiten — und die sechs fachlichen Querwege zu den anderen Wissenschaften (Wissenschaft, Mathematik, Quellen, Buchwege, Parallelverarbeitung, Blitz) als dokumentarische Suchbeziehungen.

## Unabhängige Nachprüfungen
**Nicht glauben, nachrechnen:** [Nachpruefen.md](Nachpruefen.md) zeigt, wie jeder alle Beweise und Proben in fünf Minuten selbst laufen lässt. Alles auf einen Blick mit Datum und ehrlichem Status: [Forschungsregister.md](Forschungsregister.md).
[Nachpruefung-Ringpruefung-2026-12-23.md](Nachpruefung-Ringpruefung-2026-12-23.md): Die Ringprüfung vom 14.12.2026 (24er-Ring, vier Paare, Dreh-Tabelle, Spiegelachsen, Schattenprobe, Schattenbewegung) wurde am 23.12.2026 mit eigenem Prüfprogramm unabhängig nachgerechnet. Alle Werte bestätigt, keine Abweichung.

## Wissenschaftlicher Anspruch
Originalaussagen, mathematische Beweise, Rechenproben, Interpretationen und offene Forschungsfragen werden getrennt. Keine Lösung offener Millenniumsprobleme wird beansprucht.

## GroTeck auf YouTube
Erklärungen, Einblicke und Videos zum Projekt gibt es auf dem [GroTeck-YouTube-Kanal @GroTube84](https://www.youtube.com/@GroTube84).

GroTeck · Unterschied · Bezug · Wechselwirkung

GroCode-Browserprobe: [Quelltext der interaktiven Probe](GroCode/browserprobe.html).

## Lizenz
Der Quelltext steht unter der [MIT-Lizenz](LICENSE): Benutzen, kopieren, verändern und weitergeben – auch in eigenen Projekten und eigener Richtung – ist ausdrücklich erlaubt, solange die Urheberzeile erhalten bleibt.

© 2026 Dennis C. Großer · GroTeck

Wenn du damit baust oder etwas Eigenes daraus machst, sag gern Bescheid – ich freu mich über deine Version.

27.12.2026	Prüfstatus: GroRaetselVerbund 172 Sätze; main-Schutz offen	Navi (ChatGPT)	GroTeck	GroTeckMathe

## Nachtrag 28.12.2026: Lean-Bestand und Zählweise

28.12.2026	Dokumentationsabgleich	Vibe	GroTeckMathe	README

Der neue [Bestandszettel](Lean-Bestand-2026-12-28.md) gleicht die Dokumentation mit den vorhandenen Lean-Dateien ab. Er weist die statisch gezählten `theorem`-Deklarationen je Datei aus, ohne daraus eine Entdeckungszahl zu machen.

Zwei frühere Statusangaben sind überholt: Die Ringentfaltung ist in `GroRingentfaltung.lean` enthalten, und für die Universalformel liegen abgegrenzte Kernpunkte in `GroUniversalformel.lean` vor. Bei der Ringentfaltung sind Periode und Rückweg in den genannten Lean-Sätzen nur über endliche Listen geprüft; bei der Universalformel bleiben automatische Formelauswahl und universelle Regeln offen. Kein Millennium-Problem wird dadurch als gelöst beansprucht.

28.12.2026	Lean-Bestand verlinkt; Originaltext unverändert	Vibe	GroTeckMathe	README

## Nachtrag 28.12.2026: PR #64 im Lean-Bestand

28.12.2026	Nachtrag zu PR #64	Vibe	GroTeckMathe	README

Der oben verlinkte Bestandszettel bleibt eine Momentaufnahme von `f60534c` mit 18 Lean-Dateien im Hauptordner. Nach dem Merge von [PR #64](https://github.com/dcgrosi/GroTeckMathe/pull/64) enthält `main` bei `497fc9b` zusätzlich [`GroMengenerhaltung.lean`](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroMengenerhaltung.lean) mit fünf statisch gezählten `theorem`-Deklarationen, also 19 Lean-Dateien im Hauptordner. Der datierte Nachtrag steht im Bestandszettel. Dies ist keine neue Lean-Ausführung und keine fachliche Abnahme.

28.12.2026	PR #64 im Bestand nachgetragen; Originaltext unverändert	Vibe	GroTeckMathe	README


## Gesamtabgleich und vorbereitete Rätselablage am 28.12.2026

- [Gesamtabgleich Drive, Notion und GitHub](Abgleich-2026-12-28.md)
- [Vorbereitete Ablage GroTeckRaetsel](GroTeckRaetsel/README.md)
- [Rätselregister mit einem Eingang je Arbeits-ID](GroTeckRaetsel/Raetselregister.md)
- [Aktualisierter kanonischer Rätselregister-Nachtrag](Millennium/GroRaetselregister.md)

Dieser neue Gesamt-PR nimmt die geprüften Dokumentänderungen aus [PR #63](https://github.com/dcgrosi/GroTeckMathe/pull/63) auf und ergänzt die noch fehlenden Status-Nachträge. PR #63 bleibt vorerst offen. Auch dieser neue PR ist ein Entwurf und wird nicht ohne separate Freigabe gemergt.

Paket B und Paket C sind in der vorbereiteten Ablage ausdrücklich als öffentliche Entwürfe gekennzeichnet. Dennis hat diese Veröffentlichung gewählt. Eine fachliche Abnahme, eine Freigabe von Modell B oder ein Abschluss von UP-O-10 ist damit nicht verbunden.

28.12.2026	Gesamtabgleich verlinkt; neue Rätselablage als Entwurf	Vibe	GroTeckMathe	GroTeckMathe

## Persönliche Forscherkennung

29.12.2026	ORCID-Verknüpfung	Navi	GroTeck	GroTeckMathe

Dennis C. Großer – ORCID iD: [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Diese Kennung dient der Zuordnung zur Person, nicht als Nachweis einer fachlichen Abnahme.

29.12.2026	ORCID-Verweis ergänzt; Original erhalten	Navi	GroTeck	GroTeckMathe


## Nachtrag 29.12.2026: aktueller Lean-Prüfstand

`main` enthält jetzt 23 nachverfolgte Lean-Dateien: 21 im Hauptordner und zwei in `GroTeckRaetsel/`. Der erfolgreiche [Lean-Lauf #74](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52408045780) hat alle 23 Dateien mit Lean 4.37.1 geprüft. Die zentrale Axiomenkontrolle bleibt bei 172 Abfragen (66 ohne Axiome, 106 mit Lean-Standardaxiomen). Die Gesamtzahl der theorem-/lemma-Deklarationen wurde für diesen neueren Bestand noch nicht neu gezählt. Der Lauf meldete 26 veraltete `if_neg`-Verwendungen; deren rein namensbezogene Ersetzung durch `ite_eq_right` wird separat vorgeschlagen.

29.12.2026	Aktueller Lean-Bestand und Lauf #74 nachgetragen; ältere Zählung als Stichtag markiert	ChatGPT	GroTeckMathe	README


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


## Rätsel in einer gemeinsamen Grundsprache

[Grundsprache und Lösungswege](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/Grundsprache-und-Loesungswege.md) · [351 Fachpaarfragen](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroWissen/Raetsel-Grundsprache.csv). Gesucht, gegeben, Bezug, Prüfung, Ergebnis und Rückweg. 19 vorhandene Arbeitskennungen und acht weitere Prüfdokumente übersetzt. Begrenzte Antworten und geprüfte Sätze sind mit ihren Originalen verknüpft; offene Fragen bleiben offen. Keine vollständige Einzelinventur der historischen Kataloge und kein neuer Millennium-Beweis.


## GroUniversalformel – veröffentlichter Forschungsverbund

29.12.2026	GroUniversalformel – Forschungsverbund	Navi	GroTeckMathe	Informationserhaltung

[Modularer Forschungsrahmen für Informationserhaltung, Beziehungen und dezentrale Systeme](Forschungsverbund/README.md). 398 bereits öffentlich gezählte Deklarationen im fixierten Ausgangsstand sowie neun zusätzliche lokal bestätigte Lean-Deklarationen; sieben Millennium-Arbeitsmodule, 34 Fachmodule, Satzmatrix, Ketten- und Zweiknotenmodell, reproduzierbare Python-Proben und Übersetzungstabelle aus Box 1. Keine eigene allgemeine Lösung eines offenen Millennium-Problems; Neuheit und produktive Netzimplementierung nicht nachgewiesen. Interne Werkstatt und Betriebsabläufe bleiben privat. Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [Zenodo-Basisbericht](https://doi.org/10.5281/zenodo.25754389) (fixierte frühere Fassung).

29.12.2026	Öffentliche Forschungsfassung nach Freigabe	Navi	GroTeckMathe	Informationserhaltung


## GroKettenSchatten – Plus-/Minusketten und Schatten

29.12.2026 · Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial.

[GroKettenSchatten.lean](GroKettenSchatten.lean): Forschungsimpuls Dennis; Entwurf Sunny (Grok), Korrektur und Gegenprüfung Navi (ChatGPT). Vier ursprüngliche Satzbehauptungen unverändert, ein allgemeiner Hilfssatz ergänzt. Plus-/Minusketten sind exakte Negationen; der vorzeichenerhaltende Schatten ist ebenfalls ungerade. `GroRing24Spiegel` und `GroRing72Spiegel` verknüpfen die ersten 24 bzw. 72 Schattenwerte; sie beweisen **keine minimale Periodenlänge**. Der Nachweis der Ringperiode ist eine separate Fragestellung. Lokale Lean-4.37.1-Gegenprüfung: fünf Axiomabfragen ohne `sorryAx`; gemeinsam mit `GroKugelVerbund` 14 ohne `sorryAx`. Keine Lösung eines allgemeinen Millennium-Problems beansprucht.

29.12.2026 · Lokale formale Gegenprobe · Navi · GroTeckMathe · Freigabe zur Übernahme erteilt, Projekt-CI vor Merge erforderlich.

31.12.2026	Projektordnung als Navigation ergänzt; Originalquellen unverändert	Navi (KI-Unterstützung)	GroTeckMathe	README
