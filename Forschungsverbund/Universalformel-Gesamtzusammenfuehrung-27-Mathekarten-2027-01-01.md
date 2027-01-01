# Universalformel – Gesamtzusammenführung der 27 Mathekarten

**Stand:** 01.01.2027  
**Auftrag:** Gesamtbilanz nach den Prüfrunden A (Information/Rückweg), B (Erhaltung/Addition) und C (Perioden/Spiegelung).  
**Quellenbasis:** aktuelles kanonisches Register und die darin verlinkten Kernkarten, Universalformel-Original, Praxisauftrag, zentrale Lean-Dateien und Teilbeweise.  
**Arbeitsweise:** lesender Abgleich; Originale bleiben unverändert. Keine neue Lean-Kompilierung ausgeführt. Diese Gesamtzusammenführung ist eine interne Bestands- und Strukturprüfung, keine externe fachliche Begutachtung.

## 1. Bestand und Zählweise

Das kanonische `Forschungsverbund/Teilloesungen/Gesamtregister.csv` (Blob-SHA `8b5e7f6ae3e015eedfdaba6d1c73a782ddd12118`) enthält **27 Einträge der Gruppe Mathekarte**:

- M01–M06 und M-K01: 7
- R-01–R-08: 8
- U01–U04: 4
- ABC, Collatz, Goldbach, GroNeunRaetsel, GroNeunerachse, Primzahlzwillinge, Schattenketten-Positionsformel, GroSudoku: 8

Die Zahl 27 ist der Registerbestand, nicht die Zahl unabhängiger Beweise oder Entdeckungen. R09 ist ein querschnittlicher Verlust-/Prüfblock und keine zusätzliche eigenständige Karte.

**Ergebnis der Zusammenführung:** 27/27 Registereinträge eingeordnet; 0 neue Mathekarte angelegt. Zusammengehörige Einträge werden als Forschungsstränge gezählt, nicht künstlich als getrennte Entdeckungen.

## 2. Die Universalformel als übergeordneter Prüfrahmen

Die Originalfassung lautet (C=F(A,B)), ergänzt durch eine aufgabenbezogene Auswahl (C^*=\operatorname{argmin} K(C\mid A,B)) über eine zulässige Kandidatenmenge (Z). Der Praxisauftrag vom 30.12.2026 präzisiert fünf Kriterien:

1. Erhaltung – benötigte Information und Originale bleiben erhalten; Rückweg wird benannt.
2. Vollständigkeit – alle für die konkrete Frage nötigen Angaben sind vorhanden.
3. Zulässigkeit – fachliche Voraussetzungen, Freigaben und Grenzen werden eingehalten.
4. Eindeutigkeit – Eindeutigkeit wird verlangt, wenn die Aufgabe sie verlangt; Mehrdeutigkeit bleibt sichtbar.
5. Sinnhaftigkeit – das Ergebnis genügt dem Gesuchten; das Kostenmaß ist vorab definiert.

Arbeitsreihenfolge: **GESUCHT → GEGEBEN → FORMEL**.

Die formalen Lean-Dateien beweisen endliche Auswahl-/Minimumsätze unter bereits vorgegebenen Kandidaten, Prüfern und Kosten. Sie beweisen nicht, dass die Universalformel selbst automatisch (Z), (K), Sinn, fachliche Voraussetzungen oder eine passende Formel für beliebige Aufgaben erzeugt. Eine leere zulässige Menge ist eine Lücke, keine Erlaubnis, eine Lösung zu erfinden.

## 3. Die drei übergreifenden Cluster

### Cluster A – Information, Hinreichendheit und Rückweg

**Kernkarten:** U01, R-04, U03.  
**Anschlusskarten:** R-05, GroSudoku, Collatz und Goldbach (jeweils nur als konkrete Anwendungs-/Suchbezüge).

Drei Aussagen müssen getrennt bleiben:

- **U01 – Antwort-Hinreichendheit:** Eine Darstellung reicht für eine festgelegte Zielfrage (Q), wenn gleiche Darstellungen immer dieselbe Antwort liefern. Formal: (P(x)=P(y)\Rightarrow Q(x)=Q(y)).
- **R-04 – vollständige Rekonstruktion:** Der ursprüngliche Zustand lässt sich für alle Eingaben zurückgewinnen, wenn die Abbildung injektiv ist; äquivalent dazu existiert im abstrakten Modell ein linker Rückweg auf dem Bild.
- **U03 – Urbildstruktur:** Für einen konkreten Zielwert können null, ein oder mehrere Urbilder vorliegen. Die allgemeine Injektivitätsaussage ersetzt nicht die konkrete Berechnung dieser Faser.

`GroModulkette.lean` enthält Antwortkriterium, Kettensatz und den Satz, dass ein in einer deterministischen Kette verlorener Unterschied ohne zusätzliche Information später nicht wiederhergestellt werden kann. Die abstrakte Existenzkonstruktion verwendet klassische Wahl auf erreichbaren Darstellungen; sie ist kein automatischer, effizienter Decoder.

**Abgrenzung:** R-05 verwendet Involutionen und Umkehrwörter in einem festen endlichen Permutationsmodell. Das ist ein verwandtes Werkzeug, aber eine andere Frage als die allgemeine Informations-Hinreichendheit.

### Cluster B – Erhaltung, Zählen und Addition

**Kernkarten:** R-01 und U02 (ein gemeinsamer Forschungsstrang).  
**Anschlusskarten:** ABC und Goldbach (Addition mit zusätzlichen Primzahlbedingungen), GroNeunRaetsel (behauptete Mod-Übertragung), GroSudoku (Erhaltung von Belegungsbedingungen).

Belegt sind zwei begrenzte Bausteine:

1. Für endliche, duplikatfreie, disjunkte Listen ist die Länge der Verkettung die Summe der Längen. Bei Überschneidungen oder Duplikaten darf diese Länge nicht einfach als Anzahl verschiedener Elemente gelesen werden.
2. Eine abstrakte Operation (F) ist genau dann gewöhnliche Addition, wenn sie die beiden ausdrücklich gesetzten Regeln Einerschritt (F(a,1)=a+1) und lokale Gruppierung erfüllt. Jede Regel allein genügt nicht.

Nicht belegt ist die entscheidende Herleitung: Warum sollen U-B-U, bloße Erhaltung oder das Minimalprinzip gerade diese Additionsregeln erzwingen? UP-O-09 bleibt offen. R-01 und U02 sind keine zwei unabhängigen Entdeckungen.

**Gegenprobe:** Die Bewertung „Anzahl zum Quadrat“ zeigt konkret, dass bloße Erhaltung von Elementen nicht jede denkbare Bewertung additiv macht. Die allgemeine Vereinigungsformel mit Schnittterm ist von der einfachen disjunkten Summenregel zu unterscheiden.

### Cluster C – Rekursion, Perioden und Spiegelung

**Kernkarten:** R-03, R-05, R-06.  
**Anschlusskarten:** GroNeunerachse und Schattenketten-Positionsformel.

- **R-03:** Spiegelung innerer ganzzahliger Punkte und Mittenfolge in einer festgelegten Fibonacci-artigen Kette. Die Mitten 4,17,72,305,… erfüllen (M_{j+2}=4M_{j+1}+M_j). Die Mitten-Brücke ist derselbe Forschungsstrang mit ergänzender Darstellung, nicht eine unabhängige Entdeckung.
- **R-05:** Im festen Acht-Punkte-Modell gibt es 24 kompatible Spiegelungen, drei fixpunktfrei. Für die festgelegte streng fallende Spiegelung ist STS unter dem dokumentierten Generator- und Einheitskostenmodell der kürzeste gemeinsame Rückweg. Das ist keine allgemeine Minimalitätsaussage für beliebige Systeme oder Kosten.
- **R-06:** Lernspirale/Achten/Doppelhelix bleibt ein Modellierungsentwurf ohne fachliche Abnahme. Arithmetische Ring- und Schattenbeziehungen sind teilweise formalisiert; sie definieren noch keine reale räumliche Topologie und beweisen keine Lernwirkung.
- **Schattenketten-Positionsformel:** verwendet eine andere Indexierung und Zusatzangaben (Blockanzahl und kleinster Baustein) als die Mitten-Brücke. Verwandte Zerlegungstechnik, aber nicht dieselbe Positionsfrage.
- **GroNeunerachse:** Dokumentation eines idealisierten Ringmodells. Diametralität im Kreis und vier Vierteldrehungen ergeben nicht automatisch die räumliche Schließung einer Kette.

## 4. Einordnung aller 27 Karten

| Karte | Hauptzuordnung | Aktueller belastbarer Stand |
|---|---|---|
| M01 P vs NP | Anwendung/Komplexität | Offen; GroSudoku ist Einzelprobe, kein Klassenbeweis |
| M02 Riemann | Anwendung/Zahlentheorie | Offen; Übersetzung und Suchrichtungen, kein Beweis |
| M03 Navier–Stokes | Anwendung/Analysis | Offen; keine globale Regularitätsaussage |
| M04 Hodge | Anwendung/Geometrie | Offen; keine allgemeine algebraische Darstellung bewiesen |
| M05 BSD | Anwendung/Zahlentheorie | Offen; Wörterbuch/Brückenbausteine, keine Ranggleichheit allgemein |
| M06 Yang–Mills | Anwendung/Physik | Offen; kein quantisiertes Modell mit bewiesener Massenlücke |
| M-K01 Poincaré | Kontrollfall | Extern durch Perelman gelöst; kein eigener Beweis |
| R-01 | B | Disjunkter endlicher Zählfall; Herleitung aus U-B-U offen |
| R-02 | Geometrie/Modellannahmen | Fünfeck folgt nicht aus der Kette allein; Zusatzannahmen offen |
| R-03 | C | Mitten-/Spiegelresultate im festgelegten Kettenmodell |
| R-04 | A | Injektivität ↔ linker Rückweg im abstrakten Modell |
| R-05 | A/C | Endliches Achtmodell, 24 Spiegel, begrenzte Kostenminimalität |
| R-06 | C | Räumliche Lernspirale nicht fachlich abgenommen |
| R-07 | Zahlentheorie | Keine tragende Primzahl-/ABC-Herleitung |
| R-08 | Grundsprache | Definition der Positionen 2–5, kein mathematischer Satz |
| U01 | A | Antwort-Hinreichendheitskriterium formalisiert |
| U02 | B | Gemeinsamer Strang mit R-01; keine unabhängige Entdeckung |
| U03 | A | Eindeutigkeit/Verlust im Modell; konkrete Urbildfaser separat |
| U04 | Strukturvergleich | Endliches Isomorphiekriterium; fachübergreifende Bedeutung offen |
| ABC | Zahlentheorie/B | Arbeitsübersetzung und Beispiele, kein ABC-Beweis |
| Collatz | Dynamik/A-Anschluss | Endliche Tests und lokale Teilresultate, globale Konvergenz offen |
| Goldbach | Zahlentheorie/B-Anschluss | Endliche Tests und zulässige Primzahlzerlegung, universelle Existenz offen |
| GroNeunRaetsel | Erhaltung/Abbildung | Dokumentierter Mod-26-Ansatz; Gegenprobe zeigt Abweichung der behaupteten Quersummenwerte; keine Sicherheitsgarantie |
| GroNeunerachse | C | Idealisierte Ring-/Spiegeldokumentation, keine räumliche Schließung |
| Primzahlzwillinge | Zahlentheorie | Notwendige Mittelpunkteigenschaft für p>3; kein Unendlichkeitsbeweis |
| Schattenketten-Positionsformel | C | Positions-/Zerlegungsresultate für die feste Kette; keine allgemeine Eingabeumkehr |
| GroSudoku | A-Anschluss/Constraint-Suche | Endliche Puzzle-Rechnung; kein allgemeiner Sudoku- oder P-vs-NP-Beweis |

## 5. Weitere wichtige Querverbindungen – und ihre Grenzen

- **ABC / Goldbach / Primzahlzwillinge / R-07:** teilen Primzahl- und Teilbarkeitswerkzeuge, aber die gesuchten Aussagen sind verschieden: Größenbeziehung von (a+b=c), Existenz einer Primzahlzerlegung und Unendlichkeit von Primzahlpaaren. Eine notwendige Restklassenbedingung ist kein Existenz- oder Unendlichkeitsbeweis.
- **Collatz:** deterministischer Vorwärtsschritt und mehrdeutiger Rückweg passen als Anschauung zum Cluster A. Die lokalen Abstieg-/Anstiegsaussagen decken nur bestimmte Restklassen ab; globale Konvergenz folgt nicht.
- **GroNeunRaetsel:** ein konkreter Rechengegencheck widerlegt den im Dokument angegebenen Beispielwert. Eine reversible Darstellung ist außerdem keine Sicherheitsgarantie.
- **GroSudoku:** Kandidaten- und Gruppenbedingungen sind ein endliches Suchproblem. Eine einzelne Instanz oder ein endlicher Test kann keine allgemeine Komplexitätsklasse entscheiden.
- **U04:** Isomorphie verlangt eine Bijektion, die die festgelegten Beziehungen in beide Richtungen erhält. Dass zwei Systeme dieselbe Zeichnung oder Wortanalogie besitzen, reicht nicht; fachliche Bedeutung muss gesondert geprüft werden.
- **R-02:** die Kosinus-/Fünfeckbedingung ist eine Zusatzannahme. Die arithmetische Kette erzwingt die geometrische Anordnung nicht.

## 6. Was die Gesamtprüfung über die Universalformel tatsächlich zeigt

**Befund (P):**
- Der Registerbestand enthält 27 Mathekarten.
- Es gibt drei tragfähige übergreifende Werkzeugcluster: Information/Rückweg, Erhaltung/Addition und Rekursion/Perioden/Spiegelung.
- In mehreren Clustern sind präzise Sätze für ausdrücklich definierte Modelle vorhanden.
- Mehrere unabhängige offene Aufgaben bleiben offen; ihre Übersetzungen sind Suchhilfen, keine äquivalenten Beweise.
- Es wurden keine Originalkarten überschrieben und keine neuen Karten angelegt.

**KI-Einordnung (M):**
Die Universalformel funktioniert im derzeitigen Bestand am stärksten als **Prüf- und Ordnungsrahmen**: Sie zwingt dazu, Ziel, Eingaben, Regeln, Zulässigkeit, Informationsverlust und Kosten auseinanderzuhalten. Die geprüften Teilresultate stützen einzelne Bausteine dieses Rahmens. Sie belegen noch nicht, dass eine einzige allgemeine Regel alle Fachgebiete auf dieselbe Weise löst.

**Offen (O):**
1. UP-O-09: Herleitung der Addition aus U-B-U/Erhaltung/Minimalprinzip.
2. Automatische fachlich richtige Bestimmung von (Z), (K), Sinn und benötigtem Rückweg.
3. Effiziente, konstruktive Decoder statt bloßer Existenzsätze.
4. Räumliche Topologie und messbare Lernwirkung in R-06.
5. Fachliche Rückübersetzung und unabhängige Begutachtung der 34 Fachgebiete und 351 Fachpaare.
6. Allgemeine Lösungen der sechs offenen Millennium-Aufgaben; die vorliegenden Übersetzungen liefern keinen solchen Beweis.

## 7. Zählbilanz – keine künstliche Aufblähung

- Registerkarten eingeordnet: **27 von 27**
- Neue Mathekarten in dieser Gesamtprüfung: **0**
- Hauptcluster: **3**
- Zusammengelegte/zusammengehörige Stränge: R-01/U02; R-03/Mitten-Brücke; R-05/Spiegelungs-Teilbeweise
- Eng verwandte, aber nicht identische Aussagen: U01/R-04/U03
- Gelöster externer Kontrollfall: M-K01/Poincaré
- Offene Millennium-Aufgaben im Register: M01–M06 = **6**
- Neue Lean-Kompilierung in dieser Prüfung: **keine**
- Originaldateien überschrieben: **0**

Diese Zahlen zählen verschiedene Dinge und dürfen nicht addiert werden.

## 8. Nächster sinnvoller Arbeitsschritt

Nicht sofort weitere Karten erzeugen. Zuerst eine **Prüfmatrix pro Fachgebiet** anlegen: für jeden Einsatz der Universalformel genau eine Zeile mit GESUCHT, GEGEBEN, FORMEL, Voraussetzungen, erhaltene Information, Rückweg, Kostenmaß, Gegenbeispiel, Status und Quellen-SHA. Dann drei gezielte offene Lücken bearbeiten: UP-O-09, konstruktiver Rückweg/Decoder und fachliche Operationalisierung von R-06.

**Gesamtstatus:** Die Bestands- und Clusterzusammenführung ist abgeschlossen. Sie ist kein vollständiger Audit aller GitHub-Repositories und keine externe fachliche Gesamtfreigabe.
