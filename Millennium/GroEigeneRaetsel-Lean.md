29.12.2026	GT-EIGEN-2912-LEAN	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentlich freigegebene formale Teilantworten

# GroEigeneRaetsel – formal geprüfte Teilantworten

**Dennis Christian Großer**  
[ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)  
[GroTeck Hausmeisterservice](https://groteck.de/) → KiBi Spezial → GroTeckMathe. Forschungsauftrag und Konzepte Dennis; Formalisierung und Gegenprüfung Navi (KI-unterstützt). Veröffentlichung durch Dennis am 29.12.2026 freigegeben. Die Kommentare „intern“ in den vier Quelltexten bezeichnen den historischen Prüfstand; die Dateien werden bytegleich veröffentlicht. Fachliche externe Begutachtung und Neuheit bleiben separat.

## Beweise und Fachbezüge

| Original | Etablierter Fachbezug | Formale Aussage und Grenze |
|---|---|---|
| R-01 / U02 | Inklusions-Exklusions-Prinzip, normierte additive Mengenfunktion | Indikatorzählung über derselben Grundliste liefert die Vereinigungsformel mit Schnitt. Bei einer endlichen duplikatfreien Liste und normierter lokaler Additivitätsannahme ergibt sich ihre Länge. Keine Herleitung der Additivität aus U-B-U allein. |
| R-04 / U01 / U03 | Injektivität, Linksinverse auf dem Bild; Faktorisierung/ Konstanz auf Fasern; Schubfachprinzip | Beliebiger Zielwert ist aus der Darstellung genau dann rekonstruierbar, wenn er auf jeder Faser konstant ist. Mit expliziter vollständiger, unterscheidbarer Repräsentantenenumeration und erreichtem Maximum ist die minimale Zusatzalphabetgröße die maximale Anzahl verschiedener Zielwerte je Faser. Keine automatische Auswahl semantisch relevanter Informationen. |
| R-05 | Kürzestes Erzeugerwort für die inverse Permutation; gewichteter Cayley-Graph | Auf dem ursprünglichen Acht-Positionen-Modell mit S und T ist für konstante nichtnegative additive natürliche Schrittpreise s,t das exakte Minimum min(5t, t+2s). STS oder TTTTT erreicht es. Die Äquivalenz zur unveränderten Original-Gut-Funktion und die Erhaltung der Kosten bei Umkehr der Wortreihenfolge sind formal verifiziert. Keine allgemeine globale Wegoptimierung bei unbekannten Zulässigkeitsbedingungen oder variablen Zustandskosten. |
| R-03 | Involution, Fixpunkt, ganzzahliger Mittelpunkt | Bei ganzzahligen Grenzen a<b besitzt die Spiegelung a+b−x genau bei gerader Summe einen inneren Mittelpunkt; keine Lernregel behauptet. |
| R-07 | Euklidischer Algorithmus, ggT-Invarianz | Für natürliche Startzahlen bleibt der ggT in der rekursiven Kette gleich; bei ggT=1 sind konsekutive Tripel paarweise teilerfremd. Bekannte mathematische Arithmetik, kein ABC-Beweis. |
| U04 | Relationstransport, Isomorphie relationaler Strukturen | Existenz einer Relation bleibt unter surjektivem, relationserhaltendem und -reflektierendem Transport erhalten. Gleiches ungewichtetes Bild kann verschiedene Kantengewichte besitzen; keine fachübergreifende empirische Äquivalenz. |

## Geprüfte Dateien

| Datei | Theorem-Deklarationen (inklusive Hilfssätze) |
|---|---:|
| [GroEigeneRaetsel.lean](../GroEigeneRaetsel.lean) | 15 |
| [GroZusatzalphabet.lean](../GroZusatzalphabet.lean) | 3 |
| [GroWeitereRaetsel.lean](../GroWeitereRaetsel.lean) | 7 |
| [GroOriginalAnschluss.lean](../GroOriginalAnschluss.lean) | 9 |
| **Gesamt** | **34** |

Lokaler Prüfstand: Lean 4.37.1, commit 6be762c4573d467cf3159beda61a8e74cc269a36, alle vier Dateien erfolgreich kompiliert. [Axiom- und Compilerprotokoll](GroEigeneRaetsel-Lean-Protokoll.log) enthält alle 34 Abfragen, kein sorryAx; Standardaxiome, ein Satz axiomfrei. Originalabhängigkeit [GroRaetselAbnahme.lean am fixierten Stand](https://github.com/dcgrosi/GroTeckMathe/blob/7e3dae5809c889f25174a35e4116962ea0af235a/GroRaetselAbnahme.lean) unverändert. Original und neue Dateien gemeinsam auf GitHub prüfen, wie in [Nachpruefen.md](../Nachpruefen.md) beschrieben.

Die 34 Deklarationen sind eine Bestandszählung aus vier Dateien und keine Zahl unabhängiger Neuentdeckungen. Alle allgemeinen offenen Fragen und die sechs Millennium-Arbeitsfragen ohne beanspruchte Lösung bleiben als solche kenntlich. R-02, R-06 und R-08 erhalten keine neue formale Abnahme. Bedingungen, Definitionen und Modellgrenzen gehören zum jeweiligen Satz.

**Rückwege:** [Offene Forschungsfragen zum Mitforschen](https://github.com/dcgrosi/GroR-tzel/blob/main/Offene-Forschungsfragen.md) · [Eigene Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md) · [Kanonisches Rätselregister](../GroTeckRaetsel/Raetselregister.md) · [GroUniversalformel](Universalformel.md) · [Forschungsregister](../Forschungsregister.md) · [Dennis’ Projektübersicht](https://github.com/dcgrosi/dcgrosi/blob/main/Projekte.md). [Zenodo-Basisbericht](https://doi.org/10.5281/zenodo.25754389) bleibt die frühere Fassung; diese Datei ist ein nachträglicher Forschungsstand, nicht Inhalt der fixierten DOI-Fassung.

29.12.2026	GT-EIGEN-2912-LEAN	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Lokal formal geprüft; öffentlich freigegeben
Dennis Christian Großer · ORCID 0009-0001-0727-9505
