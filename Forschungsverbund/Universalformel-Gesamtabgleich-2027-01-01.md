# Universalformel-Gesamtabgleich – erster übergreifender Prüfstand

**Stand:** 01.01.2027  
**Auftrag:** Dennis C. Großer  
**Arbeitsweise:** lesender Quellenabgleich; Originale bleiben unverändert. Dieser Bericht ist ein Zwischenstand, keine fachliche Gesamtfreigabe.

## 1. Prüfgrundlage und Quellenidentität

Folgende GitHub-Dateien wurden in dieser Runde erneut gelesen:

| Quelle | Blob-SHA |
|---|---|
| `Millennium/Universalformel.md` | `13b0c994e19bcff7cf13cb8adbb0c42aace637e2` |
| `Forschungsverbund/Universalformel-Praxisauftrag.md` | `24cb62d2d2a92bbbdd6cf0a903f5effc409949f0` |
| `Millennium/Sieben-Uebersetzungen.md` | `71c69b8625a33c199bed957e7973869a110330bb` |
| `Millennium/Fachgebiete-34.md` | `b2666862e0b44293bc869c9bd82825ee935c58a3` |
| `Universalformel-Von-Unten.md` | `b3e2d30f97a27e8941a51b4629580d4ddd01f5f3` |
| `UniversalformelVonUnten.lean` | `53658e84e733de245e8b895d492d87b07a825009` |
| `GroUniversalformel.lean` | `siehe aktuelle Datei im Repository; Inhalt erneut gelesen` |
| `GroModulbauplan.lean` | `00099e625654e2e74862f624f613528dd3ba6317` |
| `GroSinn.lean` | `edbda746e66e05489e92769099d935bef8a4ca3f` |
| `GroModulkette.lean` | `a57e77cb6c02381fdf9fbe5694177dfd367c42e4` |
| `GroDreierPhasenrueckweg.lean` | `9901b0201f13a62008503ae07de16aba6ce52865` |
| `Forschungsverbund/Teilloesungen/Gesamtregister.csv` | `8b5e7f6ae3e015eedfdaba6d1c73a782ddd12118` |

Das Gesamtregister enthält 27 Einträge der Gruppe „Mathekarte“. Die Zahl beschreibt den Registerbestand, nicht 27 unabhängig bewiesene Resultate.

## 2. Versionsabgleich der Universalformel

### Grundfassung
`C = F(A,B)`; Auswahl eines kostenminimalen Kandidaten aus einer aufgabenbezogen zulässigen Menge `Z`, bewertet mit aufgabenbezogenen Kosten `K`. Die Arbeitsreihenfolge lautet **GESUCHT → GEGEBEN → FORMEL**. Die Originaldatei erklärt ausdrücklich, dass automatische Formelauswahl und universelle Regeln für `Z` und `K` nicht bewiesen sind.

### Erweiterte Praxisfassung
Der Praxisauftrag vom 30.12.2026 beschreibt:
`C = F(A,B)` und `C* = argmin K(C | A,B)` für `C` aus `Z(A,B;R,E)`.

Die fünf vorab festzulegenden Kriterien sind:
1. Erhaltung (einschließlich benötigter Information/Original und festgelegtem Rückweg),
2. Vollständigkeit,
3. Zulässigkeit (fachliche Voraussetzungen, erforderliche Freigaben, erlaubte Grenzen),
4. Eindeutigkeit, soweit verlangt (Mehrdeutigkeit/Gleichstand sichtbar lassen),
5. Sinnhaftigkeit als hinreichendes Ergebnis für das Gesuchte, mit vorab definiertem Kostenmaß.

Leere zulässige Menge bedeutet **LÜCKE**, nicht erfundene Lösung. Ein Minimum über einer unendlichen Kandidatenmenge wird nicht vorausgesetzt.

### Formale Lean-Fassungen
- `GroModulbauplan.lean` modelliert vier Bool-Bedingungen: Erhaltung, Vollständigkeit, Freigabe und Eindeutigkeit. Dazu wird ein Minimum über einer endlichen, nichtleeren Liste bewiesen.
- `GroSinn.lean` ergänzt einen fünften Bool-Prädikator `sinn` und beweist ein endliches Kostenminimum unter diesen fünf vorgegebenen Prädikaten.
- Das beweist die Logik der formal vorgegebenen Filter und endlichen Minimierung. Es beweist nicht, wie Sinnhaftigkeit fachlich automatisch bestimmt wird oder wie `Z` und `K` allgemein gefunden werden.

**Versionsdifferenz offen halten:** Die ältere Universalformel-Fassung nennt Sinnhaftigkeit, Erhaltung, Vollständigkeit, Freigabe und Rückweg; der Praxisauftrag fasst den Rückweg unter Erhaltung und nennt stattdessen Zulässigkeit und Eindeutigkeit ausdrücklich. Die Lean-Fassung benennt Freigabe/Zulässigkeit und Eindeutigkeit als eigene Bool-Prüfer. Diese Begriffe dürfen nicht ohne Originalentscheidung stillschweigend gleichgesetzt werden.

## 3. Aufbau von unten und oben

`UniversalformelVonUnten.lean` ist ausdrücklich unabhängig von `GroUniversalformel.lean`. Sie baut zehn technische Stufen: Anfang, Unterschied, Bezug, Änderung, Ordnung, Regel/Ergebnis, Zulässigkeit/Kosten, endliches Minimum, Zusammensetzung und Beispiel.

Die Datei beweist innerhalb ihres Modells ein Minimum für eine endliche, nichtleere vorgegebene Regelliste und eine vorgegebene Kostenfunktion. Die README warnt selbst: technische Arbeitsübersetzungen sind nicht automatisch die vollständige Bedeutung von Dennis' Begriffen; automatische Regelfindung, universelle Kostenfunktion und allgemeine Millennium-Lösungen sind nicht gezeigt.

## 4. Wiederverwendbare mathematische Kerne

### A. Information, Antwort und Rückweg
`GroModulkette.lean` formuliert `AntwortKriterium`: Eine Darstellung reicht für eine Zielfrage genau dann, wenn gleiche Darstellungen stets dieselbe Antwort ergeben. Das ist ein allgemeines Kriterium für die formal definierten deterministischen Modulketten. Volle Rekonstruktion des ursprünglichen Zustands verlangt stärkere Injektivität.

Anschlusskandidaten: R-04, U01, U03, R09/Verlustbehaftung, Schattenketten und Dreier-Phasenrückweg. Diese sind zunächst **Überlappungskandidaten**, nicht bereits zusammengelegte Karten.

### B. Erhaltung, Zählen und Addition
R-01/U02 und die Mengenerhaltungsbausteine teilen die Frage, welche Zusatzannahmen eine additive Zählregel tragen. Disjunktheit und endliche Mengen/Listen ohne doppelte Elemente sind nicht nebensächlich, sondern Voraussetzungen. Nicht doppelt als mehrere unabhängige Entdeckungen zählen.

### C. Perioden, Spiegelung und Phasen
Ringperioden, Schattenzustände, Spiegelungen und Dreier-Phasenrückweg verwenden verwandte Werkzeuge, aber unterschiedliche Zustandsräume und Moduli. Eine gleiche Zahl oder Periode allein beweist keine identische Struktur. Jede Verbindung braucht explizite Abbildung, Definitionsbereich und Rückweg.

## 5. Sieben Millenniums-Übersetzungen und Fachgebiete

Die sieben Arbeitsübersetzungen lauten:
- P vs. NP: Finden / Überprüfen
- Riemann: Zusammenhang von Zahlenstrukturen
- Hodge: Erkennen / Darstellen
- Poincaré: Eigenschaften / Gesamtstruktur (externer Kontrollfall, gelöst)
- Yang–Mills: Zustandsunterschied / Verbindung
- Navier–Stokes: Veränderung durch wirkende Beziehungen
- BSD: dieselbe Information aus zwei Betrachtungsrichtungen

Die Quelldatei erklärt ausdrücklich, dass dies Arbeitsbeschreibungen und keine äquivalenten formalen Aufgabenstellungen sind. Für die sechs offenen Probleme ist die Rückübersetzung in die Originalsprache zwingend: Ein Modellanschluss oder endlicher Test ersetzt keinen fachlichen Beweis.

Das 34-Fachgebiete-Register unterscheidet T (konkrete Instanz), M (Anschluss/Übersetzungsversuch) und S (nur historische Listung/Detail nicht verifiziert). Es beansprucht ausdrücklich weder eine vollständige Mathematiksystematik noch vollständige Übersetzung aller Gebiete. Die 34 mathematischen Teilgebiete sind nicht mit den 27 Wissenschaftsknoten oder 351 Fachpaaren gleichzusetzen.

## 6. Vorläufige Cluster – nicht als neue Karten zählen

| Cluster | Registereinträge/Quellen | Gemeinsame Frage | Status |
|---|---|---|---|
| Information und Rückweg | R-04, U01, U03, R09, Schattenkette, Phasenrückweg | Welche Information genügt für eine bestimmte Antwort oder Rekonstruktion? | Gemeinsamer formaler Kern teilweise vorhanden; konkrete Modelle getrennt prüfen |
| Erhaltung und Addition | R-01, U02, Mengenerhaltung | Welche Voraussetzungen machen aus Erhaltung eine additive Zählregel? | Zusatzannahmen entscheidend; Doppelzählung vermeiden |
| Perioden und Spiegelung | R-03, R-05, R-06, Ring-/Spiegel-/Phasenmodelle | Welche Zustände wiederholen sich, und was lässt sich aus Restlage zurückgewinnen? | Ähnliche Methoden, unterschiedliche Modelle; kein pauschaler Gleichsatz |

## 7. Gegenproben und Grenzen

- Gleiche Quersumme bedeutet nicht gleiche ursprüngliche Zahl; Rückweg kann ohne Zusatzinformation mehrdeutig sein.
- Endliche Kandidatenlisten erlauben ein endliches Minimum, aber keine automatische Auswahl aus einer unendlichen oder nicht konstruierten Menge.
- Gleiche äußere Summen/Restlagen können verschiedene innere Zustände verbergen.
- Eine Übersetzung ist erst dann fachlich tragfähig, wenn die Rückübersetzung die ursprüngliche Frage und ihre Voraussetzungen erhält.
- Ein grüner Lean-Lauf belegt nur die formalisierten Aussagen mit ihren Annahmen; er ersetzt keine fachliche Validierung der Modellwahl.
- Frühere Zählwerte wie „101 Registereinträge“ oder „664 theorem-Deklarationen“ wurden in diesem Durchgang nicht neu verifiziert und werden daher hier nicht als aktuelle Befunde verwendet.

## 8. Zwischenfazit

**Befund:** Es existieren mehrere wiederverwendbare formale Kerne für endliche Minimierung, Informationshinreichendheit, Erhaltung und Rückweg. Die sieben Übersetzungen und 34 Fachgebiete bilden eine Such- und Übersetzungskarte mit ausdrücklich markierten Grenzen.

**KI-Einordnung:** Die Zahl der unabhängigen Grundfragen könnte kleiner sein als die Zahl der einzelnen Rätselkarten. Besonders Information/Rückweg, Erhaltung/Addition und Perioden/Spiegelung sind aussichtsreiche Cluster. Das ist eine prüfbare Arbeitshypothese, noch keine nachgewiesene Zusammenführung.

**Offen:** Vollständige Signaturprüfung aller Karten; Voraussetzungen- und Gegenbeispielvergleich; genaue Zuordnung aller Lean-Sätze zu ihren ursprünglichen Fragen; unabhängige Prüfung der Fachübersetzungen; Abgleich der neuesten formalen CI-Läufe und ihrer Commit-SHAs.

## 9. Nächster Prüfplan

1. **Runde A – Information und Rückweg:** R-04/U01/U03/R09, Schattenkette, Dreier-Phasenrückweg; gleiche Definitionen, Voraussetzungen, Gegenbeispiele und Rückweg nebeneinanderlegen.
2. **Runde B – Erhaltung und Addition:** R-01/U02 plus Mengenerhaltung; Voraussetzungen einzeln variieren und notwendige/hinreichende Bedingungen prüfen.
3. **Runde C – Perioden und Spiegelung:** R-03/R-05/R-06 sowie Ring-, Schatten- und Spiegelmodelle; Zustandsräume, Moduli, Perioden und Decoder trennen.
4. Erst danach die Cluster auf M01–M06 und die übrigen Rätsel zurückübersetzen.
5. Keine neue Karte, solange keine unabhängige Frage, kein neuer Satz und keine abgegrenzte Beweisleistung vorliegen.

## 10. Schutz- und Änderungsstatus

- Dieser Bericht ist ein neuer, ergänzender Prüfzettel.
- Die Originaldateien und das Register wurden in dieser Runde nur gelesen.
- Keine bestehenden GitHub-Dateien überschrieben, keine Originalkarten verändert.
- Keine neue Lean-Kompilierung in dieser Runde behauptet.
- Keine Millennium-Lösung und keine vollständige Universalität behauptet.
- Der nächste Schritt ist die systematische Gegenprüfung der drei Cluster anhand der Originalkarten und formalen Quellen.
