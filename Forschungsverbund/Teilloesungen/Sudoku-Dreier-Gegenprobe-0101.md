01.01.2027 · GT-SUDOKU-DREIER-0101 · Dennis Christian Großer / Navi (KI-Unterstützung) · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · öffentlich

# GroSudoku – neue Gitter, nicht alte Ergebnisse wiederholen

## 1 Sichern
[Historischer Nachtrag](https://github.com/dcgrosi/GroTeckMathe/blob/35952427a7b86874864812785838e5349aa713a4/Forschungsverbund/Teilloesungen/Sudoku-Nachtrag.md): 49/49 eindeutige Gitter, 71/71 mehrdeutige offen; historischer Bericht, vollständige alte Rohdaten/erweiterte Fassung nicht verfügbar. Kein Vergleich 109 verschiedene Gitter, Überlappung mit Altserie nicht vollständig beweisbar. [Original 9×9-Gitter und Verfahren](https://github.com/dcgrosi/GroTeckMathe/blob/35952427a7b86874864812785838e5349aa713a4/Millennium/GroSudoku.md); [original JavaScript](https://github.com/dcgrosi/GroTeckMathe/blob/35952427a7b86874864812785838e5349aa713a4/Millennium/GroSudoku.js), Blob c8bf2f180cf2c7a51a7972ff0016d6207b9885dd, Originalprobe in V8 exakt wieder ausgeführt: 81/81, eine Lösung, sieben Durchgänge, 2337 Zuordnungen.

## 2 Neue Gegenprobe
60 neu erzeugte eindeutige Gitter aus 60 unterschiedlichen vollständigen Belegungen (Seed 202701012249, LCG; 20 je 24/28/32 Vorgaben). 20 mehrdeutige durch Entfernen weiterer Vorgaben, 10 sofort widersprüchliche und 10 nicht unmittelbar widersprüchliche aber unlösbare durch inkonsistente Zusatzvorgaben. Alle 100 Gitter untereinander verschieden. Generator mit begrenzter Bitmaskensuche klassifiziert; zusätzlich eigenständiger Exact-Cover-Prüfer (324 Bedingungen, höchstens zwei Lösungen) prüft jedes fertige Gitter. Original-GroSudoku.js unverändert auf gleichem Datensatz. Neue Testfassung kombiniert vorhandene dokumentierte Feld-/Gruppenbeschränkung (Schnittmenge und AllDifferent-Matching), gekreuzte Gruppenregel (locked candidates) und lokale Hypothesen: Kandidaten nur bei nachgewiesenem Widerspruch entfernen, keine Lösung aus Referenz übernehmen; max. 24 Hypothesen je Gitter. Der historische erweiterte Programmcode ist nicht aufgefunden; dieses Skript ist eine neue Testimplementierung der dokumentierten Idee, keine neue produktive Modulübernahme. Keine fremden Bibliotheken oder Netzaufrufe.

| Gittergruppe | Anzahl | Original-GroSudoku vollständig | Gekreuzte Gruppen + Widerspruch |
|---|---:|---:|---:|
| 24 Vorgaben eindeutig | 20 | 13 | 20 |
| 28 Vorgaben eindeutig | 20 | 14 | 20 |
| 32 Vorgaben eindeutig | 20 | 20 | 20 |
| Eindeutig gesamt | 60 | 47 | 60 |
| Mehrdeutig | 20 | 0 als eindeutig | 20 offen |
| Direkter Konflikt | 10 | 10 Widersprüche | 10 Widersprüche |
| Verdeckter Konflikt | 10 | 10 Widersprüche | 10 Widersprüche |

## 3 Gegenprüfung und Rückführung
60/60 vollständige Lösungen jeweils 81/81 mit Exact-Cover-Lösung verglichen, 4860/4860 Werte; 0 falsche vollständige Lösungen, 0 falsche Widersprüche. Referenzklassifikation aller 100 stimmt auch mit separater ursprünglicher Bitmaskensuche überein. 50 Hypothesentests / 18 eliminierte Widerspruchskandidaten über 60 eindeutige Gitter; 480 begrenzte Hypothesentests über 20 mehrdeutige. 189181 Matching-Prüfungen auf der eindeutigen Gruppe in der erweiterten Fassung; Original 35217. Gesamtaufwand beider Verfahren nicht als Laufzeitvorteil interpretieren. Fälle, die offen bleiben, sind nicht allein deshalb mehrdeutig; Referenz hat hier zwei Lösungen nachgewiesen. Die neue Fassung löst auf diesem synthetischen Test 13 mehr als der öffentlich vorliegende Originalcode, nicht 13 mehr als die unreproduzierte historische Erweiterung. Keine allgemeine Laufzeit-/P=NP-Aussage, kein neuer Lean-Beweis, keine externe fachliche Begutachtung, kein neuer CI-Lauf.

[Ausführbares Testskript](Sudoku-Dreier-Gegenprobe-0101.mjs) · [100 Rohgitter und beide Ergebnisfassungen](Sudoku-Dreier-Gegenprobe-0101.json). Tatsächlicher Lauf in V8 (JavaScript), Node-Wrapper für lokale Reproduktion beigelegt; Node-Wrapper nicht separat ausgeführt. Lokaler Node-Nachlauf: Originaldatei aus obigem fixierten Commit herunterladen und mit dem Skript starten; Ausgabe mit JSON vergleichen. Testdaten synthetisch und nicht repräsentativ. Herkunft: Todd K. Moon/Jacob H. Gunther (Originalbeispiel), bekannte AllDifferent-Zuordnungsprüfung/Matching (Régin 1994 laut Originalzettel), klassische Sudoku-Gruppenschnittregel und Algorithmus X (Exact Cover, Donald Knuth); eigene Forschungsfrage Dennis, Testkomposition Navi. [Original P/NP-Rätselregister](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/M01/README.md) (öffentliches Original bleibt unverändert).

Rückwege: [Veröffentlichungsregister](../Veroeffentlichungen/README.md) · [Teillösungsregister](README.md) · [Original Sudoku](../../Millennium/GroSudoku.md) · [M01](../../GroTeckRaetsel/M01/README.md) · [Rätselregister](../../GroTeckRaetsel/Raetselregister.md). 

Dokumentation und synthetische Daten: CC BY 4.0 (Dennis Christian Großer; KI-Unterstützung Navi). Prüfcode: MIT gemäß [Repository-Lizenz](../../LICENSE).
