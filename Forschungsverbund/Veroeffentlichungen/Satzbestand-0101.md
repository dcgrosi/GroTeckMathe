# GroTeckMathe – Satzbestand und Prüfstatus zum Jahresanfang 2027

**Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)** · GroTeck Hausmeisterservice / KiBi Spezial · Forschungsimpulse Dennis, Beweisausarbeitung, Formalisierung und Dokumentation mit KI-Unterstützung von Navi und weiteren in den Originalen benannten Mitwirkenden.

## 883 Satzdeklarationen vor dem neuen Prüfpaket

Stand 01.01.2027, 23:26 MEZ: inventarisierte theorem-/lemma-Deklarationen nach Abzug bytegleicher Dateikopien, keine Anzahl eigenständiger mathematischer Entdeckungen oder allgemeiner gelöster Rätsel.

| Bestand | Deklarationen |
|---|---:|
| [GroTeckMathe Hauptzweig zum Stichtag](https://github.com/dcgrosi/GroTeckMathe/tree/b41ca8ab37c803c65fb4c38736c3b98f5bf7c5b5) (55 Lean-Dateien) | 675 |
| Weitere GitHub-Originaldateiinhalte einschließlich [ATG-Prüfstand](https://github.com/dcgrosi/GroTeckMathe/blob/d013fb841751adc899fd0a31eb7cc1d7fa2c43a1/Forschungsverbund/GT-ATG-Abschlussbericht.md), GroTest und private Entwicklungsfassungen | 109 |
| Fünf weitere GitLab-Quelldateien: [GroAlleRinge, GroRing5832, GroRing648, GroRingwechsel](https://gitlab.com/dcgrosi/groteck-pruefstand/-/tree/ef27a179fe849bf7f6f47e7672d25956dbaf4eae) (72 + 4 + 4 + 4), [GroRollRahmen](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/6b57d6b109130362bf8261a6363ae3af3ef9e8f3/GroRollRahmen.lean) (15) | 99 |
| **Summe** | **883** |

Umfang: vier eigene GitHub-Hauptzweige, zwei fixierte ATG-Dateien und die 27 damaligen Zweige der beiden eigenen GitLab-Prüfprojekte; insgesamt 74 unterschiedliche Quellblobs. Kein globaler Vollständigkeitsanspruch über jedes ältere Archiv, kein Zählen fremder Forks als eigene Arbeit. Private Dateien und ihre internen Links werden hier nicht veröffentlicht. Der geschichtliche 664er-Hauptstand und der 778er-Dateiinhaltsstand waren frühere Bestandszählungen, keine weiteren addierbaren Ergebnisse.

## Gegenprüfung des 883er-Bestands

Mit Lean 4.37.1 lokal am 01.01.2027 aus den festgehaltenen Originalblobs, Importabhängigkeiten in Bauordnung:
- 69/74 Dateien erneut PASS (854 Deklarationen in diesen Dateien; vorhandene Axiomabfragen kontrolliert; einzelne ältere Deprecation-Hinweise zulässig).
- Eine weitere, zwei Deklarationen enthaltende Mathlib-Datei: früherer exakter GitLab-Lauf PASS, nicht lokal wiederholt, weil Mathlib lokal fehlte.
- Vier historische private Entwurfsfassungen (27 Deklarationen in diesen Dateien) erneut FAIL; das bedeutet nicht, alle 27 Aussagen seien falsch. Fehlende Beweisschritte/alte Syntax wurden in getrennten Fassungen korrigiert, drei komplette Korrekturdateien und die bereits vorhandene öffentliche Ketten-Schatten-Gegenfassung erfolgreich nachgeprüft. Historische Originale bleiben unverändert und werden nicht als PASS umetikettiert. Alle 55 Lean-Dateien des öffentlichen Hauptzweigs im Stichtagsbestand lokal PASS.
- Neue Warnungsbereinigung für einen bereits geprüften Korrekturstand: getrennte Fassung, keine neue mathematische Entdeckung.

## 15 weitere formal geprüfte Aussagen

[GroSudokuTransfer.lean](../../GroSudokuTransfer.lean) · [Lean-Ausgabe](../Teilloesungen/GT-SUDOKU-TRANSFER-LEAN-0101.log) · [Sudoku-Experiment mit 100 Gittern](../Teilloesungen/Sudoku-Dreier-Gegenprobe-0101.md).

Der neue Quellstand enthält 15 theorem-Deklarationen und 15 Axiomabfragen; Lean 4.37.1, warningAsError=true, Exit 0, kein sorryAx, kein native_decide-Zwang. Der erste Lauf scheiterte an der Decidable-Erkennung der Definition good; nach Umstellung auf abbrev erfolgreicher Lauf, keine rückwirkende Abnahme der alten Fassung. Der bestehende Modulregisterprüfer mit 56 Lean-Modulen meldet 0 Fehler/0 Hinweise, 21 Testfälle PASS.

- R-05: konkrete Inversen, STS, TTTTT, kurze reine T-Wörter, Ein-T-zwei-S-Varianten und gewichtete Untergrenze unter der ausdrücklich angegebenen Wortklassenbedingung; Gleichstand bei s=2t. Vollständige Normalformbegründung schriftlich, nicht als zusätzlicher formaler Satz beansprucht.
- U04: allgemeine Erhaltung von Rückkehr und kleinster Rückkehr durch injektive kommutierende Abbildung; konstruktiver Labeltransport bei gegebenen gegenseitigen Inversen. Der vollständige Zykeltyp-Satz liegt als schriftliche Herleitung und endliche Gegenprobe vor.
- W-01 / U01 / U03 / R-04: exakte Wiederherstellung zweier ganzzahliger bzw. auf gemeinsamen Nenner skalierter Gewichte, Zulässigkeitsgrenze und allgemeine Marginalkollision. Die 21-Dimensionen-Minimalität für beliebige reelle Verteilungen ist schriftlich hergeleitet, nicht vollständig in dieser Lean-Datei formalisiert.

**Fortschreibung:** 883 inventarisierte Deklarationen vor diesem Paket + 15 neue kompilierte Deklarationen = **898** in derselben Zählbasis (Hauptzweig nun 690 Deklarationen in 56 Dateien), ohne nochmals die Korrekturfassungen als zusätzliche Forschungsergebnisse zu addieren. Kein P=NP- oder anderer allgemeiner Millennium-Beweis; keine unabhängige fachliche Begutachtung behauptet.

## Veröffentlichungs- und ORCID-Gegenabgleich

Acht vorliegende Zenodo-DOIs waren am 01.01.2027 über die öffentliche DataCite-DOI-Registrierung auffindbar, jeweils mit derselben ORCID; sechs davon im öffentlichen ORCID-Werkeregister sichtbar. Die DOI-Einträge [25823658](https://doi.org/10.5281/zenodo.25823658) und [25823871](https://doi.org/10.5281/zenodo.25823871) fehlen dort weiterhin als Werke. Weitere Nachweise: [25808890](https://doi.org/10.5281/zenodo.25808890), [25808968](https://doi.org/10.5281/zenodo.25808968), [25810526](https://doi.org/10.5281/zenodo.25810526), [25772695](https://doi.org/10.5281/zenodo.25772695), [25793452](https://doi.org/10.5281/zenodo.25793452), [25754389](https://doi.org/10.5281/zenodo.25754389).
Direkte Zenodo-Abfrage war HTTP 403 (Zugriff aus Prüfverbindung beschränkt), daher neue Zenodo-Sudoku-/Lean-Veröffentlichung nicht bestätigt. Kein neuer DOI oder ORCID-Eintrag ausgelöst. 


## Nachtrag am 01.01.2027 – Warum nicht alle 898 im Hauptzweig liegen

**690** Deklarationen sind im Mathe-Hauptzweig (56 Lean-Dateien), **118** zusätzlich als öffentlich zugängliche Originalquellen in anderen Projekten bzw. Prüfständen, **90** in privaten Entwicklungs- und historischen Fassungen. Die 118 sind hier zusätzlich als direkte Quellverweise auffindbar, nicht als Kopien in den Hauptzweig übernommen:

| Öffentlicher Bestand außerhalb des Mathe-Hauptzweigs | Deklarationen | Prüfnachweis |
|---|---:|---|
| [GroATG01.lean](https://github.com/dcgrosi/GroTeckMathe/blob/d013fb841751adc899fd0a31eb7cc1d7fa2c43a1/GroATG01.lean) | 5 | fixierter ATG-Prüfstand, Lean-PASS |
| [GroATG02.lean](https://github.com/dcgrosi/GroTeckMathe/blob/d013fb841751adc899fd0a31eb7cc1d7fa2c43a1/GroATG02.lean) | 5 | fixierter ATG-Prüfstand, Lean-PASS |
| [GroCode-Rechenkern.lean](https://github.com/dcgrosi/GroTest/blob/main/Rattle-Pruefung/lean/GroCode-Rechenkern.lean) | 9 | eigenes GroTest-Fachprojekt, Lean-PASS |
| [GroAlleRinge.lean](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/ef27a179fe849bf7f6f47e7672d25956dbaf4eae/GroAlleRinge.lean) | 72 | öffentlicher GitLab-Prüfzweig, Lean-PASS |
| [GroRing5832.lean](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/ef27a179fe849bf7f6f47e7672d25956dbaf4eae/GroRing5832.lean) | 4 | Lean-PASS |
| [GroRing648.lean](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/ef27a179fe849bf7f6f47e7672d25956dbaf4eae/GroRing648.lean) | 4 | Lean-PASS |
| [GroRingwechsel.lean](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/ef27a179fe849bf7f6f47e7672d25956dbaf4eae/GroRingwechsel.lean) | 4 | Lean-PASS |
| [GroRollRahmen.lean](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/6b57d6b109130362bf8261a6363ae3af3ef9e8f3/GroRollRahmen.lean) | 15 | Lean-PASS |

Von den 90 privaten Deklarationen finden sich 63 in sieben technisch bestätigten Dateiinhalten (einschließlich der zwei früher in Mathlib geprüften Aussagen), 27 in vier historisch fehlgeschlagenen Originaldateien mit grünen Gegenfassungen. Diese Zahlen sind keine Aussage, dass 27 einzelne Sätze falsch sind oder 63 neue eigenständige Veröffentlichungen vorliegen. Private Quellen, Namensdopplungen, Überschneidungen und abweichende Importbedingungen müssen fachlich und hinsichtlich Freigabe einzeln geklärt werden. Die historischen Originale bleiben unverändert. Kein ungeprüftes Zusammenführen, keine neue Veröffentlichungsfreigabe privater Quellen.

**Öffentlich nachvollziehbarer Quellumfang: 808 Deklarationen** (690 + 118) in der gleichen Dateiinhaltszählung. Der 898er-Gesamtstand bleibt einschließlich privater Bestände und historischer Fassungen. Dennis Christian Großer · [ORCID](https://orcid.org/0009-0001-0727-9505) · KI-Unterstützung ausgewiesen.


## Herkunft der 118 öffentlich verlinkten Deklarationen · 02.01.2027

**Alle 118 Deklarationen gehören zum eigenen GroTeck-Forschungs- und Prüfbestand von Dennis Christian Großer (ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)), ausgearbeitet und formalisiert mit KI-Unterstützung.** Sie sind keine übernommene Anzahl fremder GitHub-Beiträge, keine Behauptung allein von Dennis handgeschriebener Lean-Beweise und keine Zahl unabhängiger mathematischer Entdeckungen. Die drei Quellgruppen liegen in seinen eigenen Projekten beziehungsweise Prüfzweigen, nicht in Fremdprojekt-Forks:

- **10 ATG-Modellaussagen:** Dennis' Forschungsimpuls, Ausarbeitung/Formalisierung und Gegenrechnung mit ChatGPT. [Abschlussbericht](https://github.com/dcgrosi/GroTeckMathe/blob/d013fb841751adc899fd0a31eb7cc1d7fa2c43a1/Forschungsverbund/GT-ATG-Abschlussbericht.md). OpenAIs arithmetische Tensorgeometrie ist die externe Vergleichsarbeit, nicht Dennis' eigene Forschung; die zehn begrenzten Modellbeweise bestätigen nicht den allgemeinen ATG-Satz.
- **9 GroCode-Rechenkern-Deklarationen:** eigener Begriff und Rechenkern von GroTeck, Prüfung/Ausarbeitung mit KI-Unterstützung im [eigenen GroTest-Fachprojekt](https://github.com/dcgrosi/GroTest). [Rattle/AnTT von Anthropic](https://github.com/anthropics/rattle) und Lean sind fremde Werkzeuge, keine GroTeck-Erfindungen. Der historische Bericht nennt 11; der festgehaltene tatsächliche Lean-Quellblob `4c0b52e92fb5207f1b5e4ab50eb7d078dcf6aa9c` enthält neun theorem/lemma-Deklarationen, daher hier neun gezählt und der historische Wortlaut nicht überschrieben.
- **99 Ring-/Rollrahmen-Deklarationen:** 84 Ringwechsel (alle vier Quelldateien mit Dennis und ORCID gekennzeichnet) und 15 Rollrahmen (Dennis und Navi/KI-Unterstützung ausdrücklich angegeben). [Ringbericht](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/Ringgegenprobe-GitLab.md); Sunny-Allgemeine-Ringverteilung, bisherige HH-Prüfungen und bekannte mathematische Verfahren bleiben als Herkunft bzw. Fachkontext erhalten. [Rollrahmen-Quelltext](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/6b57d6b109130362bf8261a6363ae3af3ef9e8f3/GroRollRahmen.lean).

**Veröffentlichungskandidaten aus dem internen Bestand:** 63 Deklarationen in sieben technisch bestätigten Dateien; 61 in sechs Kern-/Std-kompatiblen Quellen, zwei in einer Mathlib-Datei (separater bestätigter Prüfweg, nicht ohne Änderung in den bisherigen Lean-Kern-Prüflauf einbinden). Unter den 61 liegen vier bereits als Zenodo-Bericht veröffentlichte Korrekturaussagen ([DOI 25823658](https://doi.org/10.5281/zenodo.25823658)); der Dateiinhaltsvergleich des DOI-Anhangs selbst war beim letzten Zenodo-Zugriff nicht möglich. Die übrigen 57 sind Kandidaten für die fachlich geprüfte, freizugebende Übernahme, keine 57 nachweislich neuen Entdeckungen. Die 27 Deklarationen in historisch roten Originalfassungen haben grüne getrennte Nachfolger, werden aber nicht als rote Originale veröffentlicht oder als weitere Entdeckungen addiert. Quelle, Überschneidungen, Lizenz und Freigabe bleiben getrennt. Keine neue private Quelle veröffentlicht.


## GT-MAT-PUB-0201 · 02.01.2027
[GT-MAT-PUB-0201, Quellen, Prüfprotokolle und neue Sichtbarkeitsbilanz](Lean-Quellen-0201/README.md) · 84 einzeln geprüfte Deklarationen, darunter 23 Korrekturfassungen; zwei weitere Mathlib-Quellen-Aussagen separat öffentlich. [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Historische Originale erhalten.


## GT-MAT-120-0201 – zentraler Zugriff

[Alle 120 weiteren öffentlichen Deklarationen](Referenzquellen-0201/README.md) mit ihren einzelnen Satznamen, neun bytegleichen Lesekopien, Original-Quellverweisen und Maschinenregister. 774 im aktiven Hauptbestand plus 120 weitere = 894 sichtbare Quell-Deklarationen; die Kopien erhöhen den Zählstand nicht. Keine neue fachliche Abnahme oder unabhängige Entdeckung behauptet.
