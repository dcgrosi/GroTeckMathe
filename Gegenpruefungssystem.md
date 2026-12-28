# Gegenprüfungssystem – GroTeckMathe

**Stand:** 29.12.2026  
**Arbeitszweig:** `addon/universalformel-extern`  
**Hauptzweig:** `main`

## Zweck

Neue und bestehende Aussagen werden nachvollziehbar geprüft, ohne Originalformulierungen oder bestehende Dateien stillschweigend zu ersetzen. Ein negatives Prüfergebnis löscht keine Aussage: Es wird als Befund dokumentiert und kann zu einer präziseren Fassung oder einem Gegenbeispiel führen.

## Die fünf Prüfschritte

1. **Original sichern** – Wortlaut, Fundstelle, Datum und betroffene Datei festhalten.
2. **Aussage abgrenzen** – Voraussetzungen, Definitionsbereich, verwendete Regeln und gewünschte Schlussfolgerung ausdrücklich nennen.
3. **Lean technisch prüfen** – Die Datei muss mit der festgelegten Lean-Version kompilieren. Der Workflow sucht zusätzlich nach erkannten `sorry`-Hinweisen in der Lean-Ausgabe.
4. **Mathematisch gegenprüfen** – bekannte Sätze, Definitionen, Gegenbeispiele und alternative Modelle heranziehen. Eine erfolgreiche Kompilierung ersetzt diesen Schritt nicht.
5. **Ergebnis einordnen** – Status und offene Fragen dokumentieren; Original und spätere Fassungen bleiben unterscheidbar.

## Statuskennzeichnung

| Status | Bedeutung |
|---|---|
| **P – formal geprüft** | Die konkrete Lean-Aussage kompiliert mit einem akzeptierten Beweisterm. Der genaue Geltungsbereich bleibt Teil der Aussage. |
| **T – endlich getestet** | Eine endliche Probe oder Berechnung stimmt; daraus folgt kein allgemeiner Satz. |
| **M – mathematisch eingeordnet** | Vergleich mit bekannten Definitionen, Sätzen oder Verfahren wurde dokumentiert. Das ist allein kein Beweis. |
| **O – offen** | Voraussetzungen, allgemeine Gültigkeit, Neuheit oder Anschluss sind noch ungeklärt. |
| **G – Gegenbeispiel/Befund** | Eine präzise Gegenprobe widerlegt eine zu starke Fassung oder zeigt eine Grenze. Die ursprüngliche Fassung bleibt dokumentiert. |

Ein Ergebnis kann mehrere Kennzeichnungen tragen, etwa **P + M + O**: Ein abgegrenzter Satz ist formal geprüft, sein Verhältnis zu einer größeren offenen Behauptung bleibt aber offen.

## Was der Lean-Workflow aussagt – und was nicht

- Ein erfolgreicher Lauf zeigt, dass die geprüften Lean-Dateien in der verwendeten Umgebung akzeptiert werden.
- Ein erfolgreicher Lauf beweist nicht automatisch, dass eine informelle Beschreibung dieselbe Aussage meint.
- Er beweist weder mathematische Neuheit noch eine Millennium-Lösung.
- Die Ausgabe von `#print axioms` muss gesondert interpretiert werden. Abhängigkeiten wie `propext`, `Classical.choice` und `Quot.sound` sind nicht mit `sorry` gleichzusetzen.
- Endliche Beispiele bleiben endliche Beispiele, auch wenn Lean sie vollständig überprüft.

## Bestand zum Ausgangspunkt

Der rekursive Git-Baum von `main` bei Commit `4c170af14a705013d14a0d9cded4713568e176bf` enthielt **132 Dateien**, darunter **21 Lean-Dateien** und **84 Markdown-/Textdateien**. Diese Zahlen sind eine Momentaufnahme dieses Commits, keine Aussage über spätere Stände.

Der Lean-Workflow auf diesem Ausgangsstand lief am 28.12.2026 erfolgreich: [Run 52404516323](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52404516323).

## Erster externer Universalformel-Test

PR [#67](https://github.com/dcgrosi/GroTeckMathe/pull/67) ergänzt zwei Dateien und verändert die bestehende Universalformel-Datei nicht.

Der erste Lauf [52404571434](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52404571434) scheiterte beim neuen Test, weil der `import`-Befehl nicht am Dateianfang stand. Die zuvor durchlaufenen bestehenden Lean-Dateien zeigten in diesem Lauf keinen Kompilierungsfehler.

Korrektur im Arbeitszweig:
- `import GroUniversalformel` steht jetzt an erster Stelle in `UniversalformelExtern.lean`.
- `GroUniversalformel.lean` wird im Workflow vor der davon abhängigen Testdatei als OLean-Modul gebaut.

Die Korrektur ist erst dann als technisch erfolgreich einzustufen, wenn der neue Actions-Lauf mit dem aktuellen Branch-Stand abgeschlossen ist.

## Arbeitsregel

**Nichts im Hauptzweig überschreiben, solange ein Gegencheck im Addon-Zweig möglich ist.** Änderungen werden über einen Pull Request sichtbar verglichen. Erst nach Prüfung und ausdrücklicher Freigabe wird über eine Übernahme in `main` entschieden.
