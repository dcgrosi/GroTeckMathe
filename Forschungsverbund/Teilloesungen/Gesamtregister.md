30.12.2026	GT-MAT-RAETSEL-GESAMTMODUL-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliches Gesamtregister

# GroMathe – Alle mathematischen Rätsel als Modulverbund

**Dennis Christian Großer**  
[ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)  
[GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial · Forschungsprojekt „Wie weit komme ich mit Reden?“

Öffentlich freigegebene Zusammenführung vom 30.12.2026. Forschungsideen und Grundsprache: Dennis; Zusammenführung und mathematische Ausarbeitungen mit KI-Unterstützung. Originale, einzelne Aussagen und bisherige Prüfstände bleiben an ihren Orten. Dieses Register führt **27 mathematische Karten**, **48 mathematische und mathematisch angrenzende historische Katalogpositionen** (23 Hilbert, 18 Smale, 4 Landau, 3 SJTU/Science) sowie **26 mathematische Fachpaarfragen** zusammen. Das sind 101 Registerpositionen in drei unterschiedlichen Gruppen, keine 101 unabhängigen oder gelösten Rätsel. Zusätzlich sechs Quellthemen als Verbindungsmodule, nicht als weitere Rätsel gezählt. [Maschinenlesbarer Index](Gesamtregister.csv).

## Gemeinsamer Arbeitsbauplan

Gesucht → gegeben → Zahlbereich und Voraussetzungen → Formel → Gegenprobe → Rückweg. Mit der [Universalformel](../README.md) C=F(A,B), Auswahl der kleinsten sinnvollen zulässigen Verbindung C*=argmin K(C|A,B), zugelassen über Erhaltung, Vollständigkeit, Zulässigkeit, Eindeutigkeit und Sinnhaftigkeit. Unendliche Originalketten werden nicht mit endlichen Restbildern gleichgesetzt. Jeder Satz und jedes der [34 Fachmodule](../Fachmodule.csv) bleibt separat zuschaltbar. Ein formaler Satz gilt nur unter seinen tatsächlichen Voraussetzungen. 

## Sechs zusammengehörige Quellthemen

| Modul | Gemeinsamer mathematischer Anschluss | Rätselkarten / öffentliches Belegstück |
|---|---|---|
| Fünfeck | Zwei-Drei-Kette, Quotienten → φ; bei zusätzlicher regelmäßiger Geometrie 2cos(π/5)=φ | R-02, R-03; [Drehung](ZweiDrei-Drehung.md). Keine erzwungene Form ohne Zusatzannahme. |
| Lernregel | Unterschied, Bezug, Änderung, Ordnung; Zwischenergebnis als neuer Bezug | R-03, R-08, U01; [Hinreichendheit](../../GroModulkette.lean). Allgemeiner Lernnachweis bleibt offen. |
| Achten und Doppelhelix | Zwei Stränge, Kopplung, Spiegelung, Umkehrung | R-06, R-04; [Acht/Ring](Acht-Ring-Drehung.md). Geometrische und physische Schließung offen. |
| Ringverteilung | Unendliche Rekursion, endliche Restbahnen, Kindringindex und Phase | R-06, GroNeunerachse, U03, Schattenketten; [Ringverteilung](../Sunny-Allgemeine-Ringverteilung.md), [Kindringindex](../../GroKindringIndex.lean). |
| Primzahlen | Teilbarkeit, Zerlegung, Restfilter und Primzahlabstände | R-07, Goldbach, Primzahlzwillinge, LAN-01–04; [weitere Anschlüsse](Weitere-Raetselanschluesse.md). Keine Unendlichkeitsaussage aus endlichen Tests. |
| ABC-Vermutung | Summe a+b=c, Teilerfremdheit, unterschiedliche Primfaktoren und rad(abc) | R-07, ABC, U02; [ABC-Originalkarte](../../Millennium/ABC-Vermutung.md). Allgemeine Schranke nicht abgeleitet. |

Der gemeinsame Rechenweg ist eine bedingte Vernetzung, kein pauschaler Lösungsbeweis: Addition/Rekursion → Verhältnis und Restbild → geometrische Darstellung unter Zusatzannahmen → Faser- und Rückwegprüfung → arithmetische Teilbarkeit → spezifische Zielfrage. Für jeden Übergang müssen Voraussetzungen und die gesuchte Information übereinstimmen.

## 27 eigene Arbeits- und Prüfkarten, einschließlich externer Millennium-Originale

### 1 Grundlagen und Addition

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [R-01 / Kardinalität, additive Mengenfunktion](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-01/README.md): Wann ist die Menge nach dem Zusammenfügen gleich der Summe? | F02 F05 F24 | [Disjunkte Addition und Gegenmodell Anzahl²](Weitere-Raetselanschluesse.md), [Lean](../../GroMengenerhaltung.lean); [Zwei Regeln für Addition (Lean)](../../GroAdditionsMinimum.lean) | UP-O-09 und Zusatzannahmen |
| [R-08 / Grundsprache](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-08/README.md): Welche Bedeutung ist jeder benannten Position zugeordnet? | F01 F03 | 2 Unterschied, 3 Bezug, 4 Änderung, 5 Ordnung ([Original](../../GroTeckRaetsel/R-08/README.md)) | Definition, kein Satz; weitere Zuordnung offen |
| [U02 / additives Zählmaß](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U02/README.md): Welche zusätzliche Voraussetzung macht die Erhaltung zur Addition? | F02 F05 F24 | [R-01 Gegenmodell und Zusatzannahme](Weitere-Raetselanschluesse.md); [Zwei-Regel-Charakterisierung (Lean)](../../GroAdditionsMinimum.lean) | nicht doppelt als Entdeckung zählen |

### 2 Kette, Fünfeck und Lernregel

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [R-02 / reguläres Fünfeck](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-02/README.md): Folgt die Fünfeckform ohne geometrische Zusatzvorgabe? | F07 F08 F09 F14 | [Goldener Schnitt und reversible Drehkonstruktion](ZweiDrei-Drehung.md), [Winkelbedingung](Gesucht-Gegeben-Formel.md); [Unendliche Zwei-Drei-Kette (Lean)](../../GroFibonacciZweiDrei.lean) | zusätzliche Darstellung gewählt; keine zwangsläufige Geometrie aus der Kette allein |
| [R-03 / Spiegelung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-03/README.md): Welche Zwischenbezüge bleiben zwischen zwei festgelegten Grenzzahlen? | F04 F05 F07 | [Fixpunkt, Involution, allgemeine Spiegelperiode](Fuenfer-Doppelspiegel-Raetselabgleich.md), [Lean](../../GroRaetselAbnahme.lean); [Stiller Fixpunkt (Lean)](../../GroStillerFixpunkt.lean) | keine allgemeine Lernregel |
| [Collatz-Vermutung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Collatz-Vermutung.md): Führt der wiederholte Unterschied gerade/ungerade für jeden Start zum Anfang? | F05 F10 F17 | [exakte unmittelbare Vorgängerbedingung](Gesucht-Gegeben-Formel.md), [Originalprüfung](../../Millennium/Collatz-Vermutung.md); [Startwerte 1–10 (Lean)](../../GroCollatzKlein.lean) | Konvergenz offen |

### 3 Achten, Doppelhelix und Ringe

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [R-06 / Acht, Helix, dynamisches System](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-06/README.md): Unter welchen Kopplungsbedingungen entsteht eine bestimmte Form? | F08 F09 F17 F19 | [Acht-Kreuzung, Perioden und Helix-Trennung](Acht-Ring-Drehung.md); [Allgemeine Ringverteilung](../Sunny-Allgemeine-Ringverteilung.md), [Kindringindex (Lean)](../../GroKindringIndex.lean) | Modellwahl, reale räumliche Schließung und Lernwirkung offen |
| [GroNeunerachse / Ring- und Spiegelperioden](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroNeunerachse.md): Welche Neunen liegen gegenüber und welche neue Verbindung folgt daraus? | F08 F17 F32 | [Fünfer-Doppelspiegel](Fuenfer-Doppelspiegel-Raetselabgleich.md), [Ringgrößen und Quersumme](Gesucht-Gegeben-Formel.md), [Original](../../Millennium/GroNeunerachse.md); [Allgemeine Ringverteilung](../Sunny-Allgemeine-Ringverteilung.md), [Kindringindex (Lean)](../../GroKindringIndex.lean) | abstrakter Restkreis ≠ physische Achse |
| [Schattenketten-Positionsformel](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Schattenketten-Positionsformel.md): Welche Angaben erhalten die Position der festen Kette? | F06 F10 F14 F25 | [HH innerhalb des 72er-Umlaufs: ein Bit](Blitz-Treffpunkt.md), [formale Positionen](../../GroPositionen.lean), [PR 81](https://github.com/dcgrosi/GroTeckMathe/pull/81); [Positionsdefinition (Lean)](../../GroSchattenSumme.lean) | Anzeige, Bahnperiode und absolute Position trennen |

### 4 Information, Rückweg und Struktur

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [R-04 / Injektivität](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-04/README.md): Kann aus einem Ergebnis das ursprüngliche Gegebene eindeutig bestimmt werden? | F03 F33 | [Goldener Blitz, HH-Einbit, Summe/Produkt](Blitz-Treffpunkt.md), [Ketten-Rückweg](Weitere-Raetselanschluesse.md), [Lean](../../GroEigeneRaetsel.lean); [Kindring-/Phasenrückweg (Lean)](../../GroKindringIndex.lean) | allgemeines Kriterium für beliebige Typen; effektiver neuer Rückweg separat |
| [R-05 / minimaler zulässiger Rückweg](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-05/README.md): Welche zulässige Folge führt im festen Modell mit minimalen Einheitskosten zurück? | F11 F26 F27 F31 | [Lean STS und Eindeutigkeit im Acht-Positionen-Modell](../../GroRaetselAbnahme.lean), [formale Erweiterungen](../../Millennium/GroEigeneRaetsel-Lean.md) | Kostenmodell vorab festlegen |
| [U01 / Hinreichendkeitskriterium](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U01/README.md): Reicht die vorhandene Darstellung aus, um genau die gesuchte Information zu bestimmen? | F01 F03 F22 F23 F33 | [Fasertrennung und minimale Zusatzinformation](Blitz-Treffpunkt.md), [linearer Anschlusssatz](../Millennium-Pruefsatzverbund.md), [Lean](../../GroModulkette.lean); [Kindringindex minimal (Lean)](../../GroKindringIndex.lean) | allgemeines Kriterium für festgelegte Modulketten; keine automatische Formelauswahl |
| [U03 / Urbilder](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U03/README.md): Wann führt eine Zerlegung zu genau einem Urbild, mehreren oder keinem? | F03 F04 F07 F10 | [offene Kette](Weitere-Raetselanschluesse.md), [geschlossene Kette](Ring-Zwischenpaare.md), [lineare Graphen](Millennium-Sieben-Abgleich.md); [Zwei ternäre Ziffern als Rückweg (Lean)](../../GroKindringIndex.lean), [unendliche Paarfolge (Lean)](../../GroFibonacciZweiDrei.lean) | allgemeiner Rückweg-/Verlustsatz im deterministischen Modell; Zielfaser und konkrete Urbildzählung separat |
| [U04 / Isomorphie](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/README.md): Wann bleibt eine Struktur bei Wechsel der Fachsicht wirklich gleich? | F03 F32 F34 | [konkrete Strukturprüfung](../../GroTeckRaetsel/U04/README.md), [Spiegel-Transformation und affine Korrektur](Fuenfer-Doppelspiegel-Raetselabgleich.md); [Fin3-Verschiebungsklassen (Lean)](../../GroKindringIndex.lean) | Fachbedeutung unabhängig prüfen |
| [GroNeunRaetsel / chinesischer Restsatz](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroNeunRaetsel.md): Erhält eine mod-26-Darstellung die Quersumme mod 9? | F03 F04 F33 | [mod26 und mod9 gemeinsam mod234](Weitere-Raetselanschluesse.md) | keine Sicherheitsgarantie |

### 5 Primzahlen und ABC

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [R-07 / Primzahlstruktur](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-07/README.md): Welche Zahlbeziehung gilt über die Beispiele hinaus? | F05 F10 | [notwendiger Fibonacci-Primindexfilter](Weitere-Raetselanschluesse.md); [Fibonacci-Rekursion und Wachstum (Lean)](../../GroFibonacciZweiDrei.lean) | keine Hinrichtung oder ABC-Lösung |
| [ABC-Vermutung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/ABC-Vermutung.md): Wie hängen Summe und unterschiedliche Primfaktoren zusammen? | F05 F10 | [Primzahlbezug als klassischer Teilbarkeitsanschluss](Weitere-Raetselanschluesse.md) | allgemeine ABC-Frage nicht bewiesen |
| [Goldbach-Vermutung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Goldbach-Vermutung.md): Lässt sich jede gerade Zahl ab 4 in zwei zulässige Primbausteine zerlegen? | F05 F10 F11 | [symmetrische Suche und Restfilter](Gesucht-Gegeben-Formel.md), [Originalprüfung](../../Millennium/Goldbach-Vermutung.md) | universelle Existenz offen |
| [Primzahlzwillinge](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Primzahlzwillinge.md): Welche Eigenschaft hat die Mitte eines Primzahlpaars mit Abstand zwei? | F05 F10 | [Mittenteilbarkeit](../../Millennium/Primzahlzwillinge.md) und [Lean](../../GroZwillinge.lean) | kein Unendlichkeitsbeweis; Ausnahme 3/5 |

### 6 Sudoku und Komplexität

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [GroSudoku](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroSudoku.md): Welche vollständige zulässige Belegung erfüllt Reihe, Spalte und Block? | F11 F26 F27 F32 | [81/81 eines 9×9-Gitters](../../Millennium/GroSudoku.md), [weiterer historischer Prüfstand](Sudoku-Nachtrag.md) | kein universeller Sudoku- oder P=NP-Beweis |

### 7 Millennium-Arbeitsmodule

| Karte und Originalfrage | Fachmodule | Teilantwort / öffentlicher Nachweis | Grenze |
|---|---|---|---|
| [M01 / P vs NP](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M01/README.md): Ist Finden unter denselben Bedingungen so effizient wie Prüfen? | F01 F11 F26 F27 | [Nachbarsummen-Graphen](Millennium-Sieben-Abgleich.md), [Graphenrang](../Millennium-Zweite-Pruefsatzrunde.md) | keine allgemeine Komplexitätsklassenlösung |
| [M02 / Riemann](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M02/README.md): Liegt jede nichttriviale Nullstelle auf derselben Bezugslinie? | F01 F10 F28 F29 | [exaktes Gegenmodell zur Symmetrie-Schlussregel](Millennium-Sieben-Abgleich.md) | kein Gegenbeispiel zur Zetafunktion |
| [M03 / Navier–Stokes](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M03/README.md): Erhält der Entwicklungsweg überall die geforderte Glattheit? | F15 F16 F19 F21 F24 F30 | [Scherströmung](Millennium-Sieben-Abgleich.md), [Fourier-Teilklasse](../Millennium-Zweite-Pruefsatzrunde.md) | keine allgemeine Regularitätsaussage |
| [M04 / Hodge](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M04/README.md): Ist eine gegebene Klasse aus den verlangten Bausteinen darstellbar? | F12 F13 F18 F20 | [CP^n](Millennium-Sieben-Abgleich.md), [CP^m×CP^n](../Millennium-Zweite-Pruefsatzrunde.md), [lineare Darstellbarkeit](../Millennium-Pruefsatzverbund.md) | keine allgemeine Hodge-Lösung |
| [M05 / BSD](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M05/README.md): Geben zwei Betrachtungsrichtungen denselben Rang wieder? | F01 F07 F10 F28 F29 | [Primzahl-Frobeniusphase](Millennium-Sieben-Abgleich.md), [normierte Begleitmatrix über Primzahlpotenzen](../Millennium-Zweite-Pruefsatzrunde.md) | lokale Phase ≠ globale Ranggleichheit |
| [M06 / Yang–Mills](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M06/README.md): Gibt es das verlangte Quantensystem mit einem strikt positiven Abstand? | F14 F21 F30 | [skalierte und unskalierte Kreislücke](../Millennium-Zweite-Pruefsatzrunde.md) | kein Quanten-Yang–Mills-Modell |
| [M-K01 / Poincaré](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M-K01/README.md): Welche Gesamtstruktur ist durch die vorgegebenen Eigenschaften bestimmt? | F18 F19 F32 | [Zellkomplex-Gegenmodell](Millennium-Sieben-Abgleich.md), [3D-Topologie und Eulerzahl](../Millennium-Zweite-Pruefsatzrunde.md) | externer Kontrollfall Perelman; kein eigener Beweis |

Weiterer Modelltest: [Mandelbrot-Einzelschritt](Blitz-Treffpunkt.md), Vorzeicheninformation als Rückwegproblem; keine allgemeine Entscheidung der Mandelbrotmenge. [Aktueller Lean-Prüfstand PR #86](https://github.com/dcgrosi/GroTeckMathe/pull/86), 43/43 Dateien beim damaligen Prüflauf, 14 neue Deklarationen; kein neuer Prüflauf durch diese Registerarbeit.

## 48 historische externe Katalogpositionen

Die Originalautoren bleiben Urheber ihrer Fragen. Die Einstiegsstufe beschreibt die nächste begrenzte Prüfung, nicht die Schwierigkeit einer Gesamtlösung oder einen aktuellen Offenstatus. Die Katalogpositionen sind mit den eigenen Karten thematisch verbunden; Überschneidungen werden ausdrücklich nicht als neue Rätsel gezählt. Die Originalquellen sind maßgeblich; kein neuer Fachstatus für alle historischen Fragen behauptet.

| ID | Fachlicher Suchbegriff | Fach / Einstieg | Anschluss |
|---|---|---|---|
| [HIL-10](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Diophantische Entscheidbarkeit | Informatik / Entscheidbarkeit / Leicht | U03 / Entscheidbarkeit |
| [SMA-04](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | τ-Vermutung für ganzzahlige Polynomnullstellen | Informatik / Komplexität / Leicht | R-05 / Aufwand |
| [SMA-17](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Polynomialgleichungen und mittlere Komplexität | Informatik / Komplexität / Leicht | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SCI-MAT-01](https://news.sjtu.edu.cn/mtjj/20210412/145693.html) | Besondere Struktur der Primzahlen | Mathematik / Leicht | R-07, Primzahlen |
| [HIL-17](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Summen von Quadraten | Mathematik / Algebra / Leicht | U04 / Darstellung |
| [SMA-16](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Jacobi-Vermutung | Mathematik / Algebra / Leicht | R-04 / Umkehrung |
| [HIL-03](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Zerlegungsgleichheit von Tetraedern | Mathematik / Geometrie / Leicht | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-18](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Raumfüllung mit Polyedern | Mathematik / Geometrie / Leicht | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-07](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Punkte auf der Sphäre / logarithmische Energie | Mathematik / Geometrie / Leicht | R-02/R-06 / Kugelmodell |
| [SMA-09](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Lineare Programmierung im reellen Rechenmodell | Mathematik / Optimierung / Leicht | R-05 / Kostenmodell |
| [SMA-02](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Poincaré-Vermutung | Mathematik / Topologie / Leicht | M-K01 (extern gelöster Kontrollfall) |
| [HIL-08](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Primzahlprobleme | Mathematik / Zahlentheorie / Leicht | M02, Goldbach, Primzahlzwillinge (Teilfragen) |
| [LAN-01](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1912.1/ICM1912.1.ocr.pdf) | Primzahlen n²+1 | Mathematik / Zahlentheorie / Leicht | R-07: Primwerte n²+1 |
| [LAN-02](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1912.1/ICM1912.1.ocr.pdf) | Starke Goldbach-Vermutung | Mathematik / Zahlentheorie / Leicht | Goldbach-Vermutung |
| [LAN-03](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1912.1/ICM1912.1.ocr.pdf) | Primzahlzwillings-Vermutung | Mathematik / Zahlentheorie / Leicht | Primzahlzwillinge |
| [LAN-04](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1912.1/ICM1912.1.ocr.pdf) | Legendre-Vermutung | Mathematik / Zahlentheorie / Leicht | R-07: Primzahlen zwischen Quadraten |
| [SMA-08](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Preisanpassungsdynamik | Wirtschaft / Modellierung / Leicht | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-18](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Grenzen von Intelligenz | Informatik / KI / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-11](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Quadratische Formen über Zahlkörpern | Mathematik / Algebra / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-19](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Analytische Regularität | Mathematik / Analysis / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-20](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Randwertprobleme | Mathematik / Analysis / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-16](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Algebraische Kurventopologie und Grenzzyklen | Mathematik / Dynamik / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-10](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Schließungslemma | Mathematik / Dynamik / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-11](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Hyperbolizität polynomialer Dynamik | Mathematik / Dynamik / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-14](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Lorenz-Attraktor | Mathematik / Dynamik / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-04](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Geometrien mit geradlinigen Geodäten | Mathematik / Geometrie / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-15](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Schubert-Kalkül | Mathematik / Geometrie / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-07](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Transzendenz algebraischer Potenzen | Mathematik / Zahlentheorie / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-09](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Reziprozitätsgesetze | Mathematik / Zahlentheorie / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-05](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Höhenschranken diophantischer Kurven | Mathematik / Zahlentheorie / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-06](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Relative Gleichgewichte im Mehrkörperproblem | Physik / Dynamik / Mittel | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-03](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | P versus NP / BSS-Nullstellensatz | Informatik / Komplexität / Schwer | M01 (Rechenmodell unterscheiden) |
| [SCI-MAT-02](https://news.sjtu.edu.cn/mtjj/20210412/145693.html) | Navier–Stokes-Problem | Mathematik / Schwer | M03 |
| [SCI-MAT-03](https://news.sjtu.edu.cn/mtjj/20210412/145693.html) | Riemannsche Vermutung | Mathematik / Schwer | M02 |
| [HIL-05](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Hilberts fünftes Problem | Mathematik / Algebra / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-14](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Endliche Erzeugbarkeit | Mathematik / Algebra / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-13](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Hilberts 13. Problem | Mathematik / Analysis / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-21](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Vorgeschriebene Monodromie | Mathematik / Analysis / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-22](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Uniformisierung | Mathematik / Analysis / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-12](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Zentralisatoren von Diffeomorphismen | Mathematik / Dynamik / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-13](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Polynomial beschränkte Zahl von Grenzzyklen | Mathematik / Dynamik / Schwer | HIL-16 (Teilfrage) |
| [HIL-01](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Kontinuumshypothese | Mathematik / Logik / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-02](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Arithmetische Widerspruchsfreiheit | Mathematik / Logik / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-23](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Methoden der Variationsrechnung | Mathematik / Optimierung / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [HIL-12](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Explizite Klassenkörpertheorie | Mathematik / Zahlentheorie / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-01](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Riemann-Vermutung | Mathematik / Zahlentheorie / Schwer | M02 |
| [HIL-06](https://www.gutenberg.org/files/71655/71655-h/71655-h.htm) | Axiomatisierung der Physik | Physik / Grundlagen / Schwer | Fachmodul auswählen, Originalbedingungen einzeln prüfen |
| [SMA-15](https://www.fim.uni-passau.de/fileadmin/dokumente/fakultaeten/fim/lehrstuhl/muller/SmaleProblems1998.pdf) | Navier–Stokes | Physik / Strömung / Schwer | M03 |

Vorhandene Landau-Endlichkeitsproben (historischer Arbeitsstand): n²+1 für n=1…1000; Goldbach bis 100.000; Primzahlzwillinge unter 1.000.000; Legendre-Intervalle n=1…1000. Diese Grenzen sind keine unendlichen Beweise. Die 39 rein mathematisch einsortierten und neun angrenzenden Katalogpositionen sind hier gemeinsam nutzbar. Andere Wissenschaftskataloge bleiben im allgemeinen Rätselbestand.

## 26 mathematische Querfragen

Aus den [351 Fachpaaren](../Fachpaare.csv) alle Zeilen mit MAT in genau einer Spalte extrahiert. Eine Suchfrage ist noch keine nachgewiesene Wechselwirkung. Keine neue Fachpaar-ID erfunden.

| Originalzeile | Paar | Gesucht |
|---|---|---|
| [2](../Fachpaare.csv#L2) | Informatik / Mathematik | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [28](../Fachpaare.csv#L28) | Mathematik / Physik | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [29](../Fachpaare.csv#L29) | Mathematik / Chemie | Messgrößen, Einheiten, Unsicherheit und Vergleichbarkeit klären |
| [30](../Fachpaare.csv#L30) | Mathematik / Biologie | Messgrößen, Einheiten, Unsicherheit und Vergleichbarkeit klären |
| [31](../Fachpaare.csv#L31) | Mathematik / Astronomie | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [32](../Fachpaare.csv#L32) | Mathematik / Geowissenschaften | Messgrößen, Einheiten, Unsicherheit und Vergleichbarkeit klären |
| [33](../Fachpaare.csv#L33) | Mathematik / Informationstheorie | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [34](../Fachpaare.csv#L34) | Mathematik / Ingenieurwissenschaften / Systemtechnik | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [35](../Fachpaare.csv#L35) | Mathematik / Lernpsychologie | Messgrößen, Einheiten, Unsicherheit und Vergleichbarkeit klären |
| [36](../Fachpaare.csv#L36) | Mathematik / Pädagogik | Offene Querfrage: möglicher gemeinsamer Bezug |
| [37](../Fachpaare.csv#L37) | Mathematik / Sprach- und Kommunikationswissenschaft | Elemente, Beziehungen und Ebenen vergleichen |
| [38](../Fachpaare.csv#L38) | Mathematik / Soziologie / Gemeinschaftsforschung | Elemente, Beziehungen und Ebenen vergleichen |
| [39](../Fachpaare.csv#L39) | Mathematik / Wirtschaftswissenschaften | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [40](../Fachpaare.csv#L40) | Mathematik / Geschichtswissenschaft / Quellenkunde | Offene Querfrage: möglicher gemeinsamer Bezug |
| [41](../Fachpaare.csv#L41) | Mathematik / Philosophie / Wissenschaftstheorie | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [42](../Fachpaare.csv#L42) | Mathematik / Informationssicherheit | Offene Querfrage: möglicher gemeinsamer Bezug |
| [43](../Fachpaare.csv#L43) | Mathematik / Religionswissenschaft | Offene Querfrage: möglicher gemeinsamer Bezug |
| [44](../Fachpaare.csv#L44) | Mathematik / Wissenschaftstheorie | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [45](../Fachpaare.csv#L45) | Mathematik / Medizin | Messgrößen, Einheiten, Unsicherheit und Vergleichbarkeit klären |
| [46](../Fachpaare.csv#L46) | Mathematik / Rechtswissenschaft | Offene Querfrage: möglicher gemeinsamer Bezug |
| [47](../Fachpaare.csv#L47) | Mathematik / Kognitionswissenschaft | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [48](../Fachpaare.csv#L48) | Mathematik / Elektrotechnik | Messgrößen, Einheiten, Unsicherheit und Vergleichbarkeit klären |
| [49](../Fachpaare.csv#L49) | Mathematik / Musikwissenschaft | Intervallverhältnisse und Stimmung |
| [50](../Fachpaare.csv#L50) | Mathematik / Geophysik | Annahmen, Größen und Geltungsgrenzen vergleichen |
| [51](../Fachpaare.csv#L51) | Mathematik / Politikwissenschaft | Zustandsänderung, Zeit und Rückkopplung unterscheiden |
| [52](../Fachpaare.csv#L52) | Mathematik / Statistik | Annahmen, Größen und Geltungsgrenzen vergleichen |

## Rückwege

[Öffentliche Teilantworten mit Beweisen](README.md) · [Kanonisches Register](../../Millennium/GroRaetselregister.md) · [Einzelregister](../../GroTeckRaetsel/Raetselregister.md) · [GroRätsel](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md) · [Offene Forschungsfragen](https://github.com/dcgrosi/GroR-tzel/blob/main/Offene-Forschungsfragen.md) · [34 mathematische Fachmodule](../Fachmodule.csv) · [DOI der Universalformel](https://doi.org/10.5281/zenodo.25754389) · [Hausmeisterservice](https://groteck.de/). Private Originaltexte und betriebliche Daten bleiben geschützt. Keine neue allgemeine Millennium-Lösung, keine neue formale Abnahme.

30.12.2026	GT-MAT-RAETSEL-GESAMTMODUL-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	27 Karten + 48 Katalogpositionen + 26 Querfragen verbunden; überlappende Register, keine neue Lösungsbehauptung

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


## GT-PALOMAR-DREIER-3012 · 30.12.2026 · Externer Prüfweg vorbereitet
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial. Für den bereits veröffentlichten Dreier-Phasenrückweg (R-04/U01/U03, R-06) ist ein [isoliertes Palomar-Prüfpaket](https://github.com/dcgrosi/GroTeckMathe/tree/c880e9b1c7a9c06b8e87dc8b3bd9b74eace14660) mit sechs eigenen Challenge-Aussagen und allen 28 ursprünglichen Beweisen erstellt. Erneuter lokaler Lean 4.37.1 Build erfolgreich, keine verbotenen Axiome im Lösungsteil. [Mechanischer Palomar-Preflight](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52773163342) gestartet; Einreichung/Registry-ID und unabhängige Abnahme noch offen. Klassische Fibonacci-Periodizität, keine Neuheitsbehauptung. Originale im Hauptzweig unverändert; der Prüfzweig nicht zum Merge bestimmt.


30.12.2026 · GT-PALOMAR-DREIER-3012-PASS · Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · GT-FORSCHUNG-REDEN-01
Vollständiger mechanischer Palomar-Preflight auf Commit c880e9b1c7a9c06b8e87dc8b3bd9b74eace14660, comparator.json, https://github.com/dcgrosi/GroTeckMathe/actions/runs/52773163342 am 15:49 MEZ bestanden. Original-Artefakt mechanical-report-grodreier001 (ID 18250951791, ZIP SHA256 cf6d5b067d66c499753175f2dcbda04d02d53b304f57191758541bebac812547) heruntergeladen, Hash stimmt, JSON status pass, errors leer; sechs Vergleichsaussagen akzeptiert; Lean-Kernel, con-ron (2.548 exportierte Deklarationen, ausdrücklich keine 2.548 eigenen Sätze) und NanoDa akzeptiert; Challenge trust high, ORCID-Existenz technisch bestätigt. Es ist eine vollständige mechanische Vorprüfung, keine Palomar-Registrierung, keine fachwissenschaftliche Neuheitsbestätigung und kein Peer Review. Nächster menschlicher Schritt: https://submit.palomar-registry.org/ – Repository dcgrosi/GroTeckMathe, exakt dieser Commit, comparator.json, als verantwortlicher Maintainer nach eigener Prüfung anmelden und einreichen; endgültige Veröffentlichung des Reviews separat bestätigen. Keine Register-ID vorhanden.
30.12.2026 · GT-PALOMAR-DREIER-3012-PASS · Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · mechanischer Preflight PASS; persönliche Einreichung und Review offen.


## Nachtrag 01.01.2027 · GT-MILL-BEZIEHUNG-0101
[Forschungsnachtrag mit ORCID und Lean-Nachweisen](Forschungsnachtrag-2027-01-01.md). Zielbezogene Alphabetgrenze im Vorbestand, Bitformel schriftlicher Anschluss; 72er-Prüfung fünf Sätze erfolgreich mit native_decide, Werkstattindex noch offen. Keine neue Mathekarte oder allgemeine Millennium-Lösung gezählt. DOI und ORCID-Werkeintrag offen.


## Dreierprüfung 01.01.2027 · GT-MILL-BEZIEHUNG-0101
1. GitHub Lean-Lauf 53063636539 erfolgreich, durch Dennis persönlich bestätigt.
2. GitLab Lean 4.37.1, Pipeline 3269993060, Job 19451052089 erfolgreich: alle fünf Sätze; Axiomenprotokoll gelesen, old_count native_decide, übrige vier zusätzlich propext und Classical.choice; kein sorryAx im ausgegebenen Protokoll.
3. Rückweg: https://gitlab.com/dcgrosi/groteck-pruefstand/-/jobs/19451052089 . Zwei Compilerläufe derselben Beweisdatei, kein unabhängiger mathematischer Zweitbeweis. Werkstattindex und DOI offen.

## Offener Kartenkandidat – nicht in den 27 bestehenden Karten enthalten

### W-01 · Schatten und Wahrscheinlichkeit (Entwurf, 01.01.2027)

Die offene „Schatten-Lieferregel“ aus dem [Fachgebiete-Nachtrag](../../Millennium/Fachgebiete-Nachtrag.md) wird als eigener prüfbarer Kandidat ausgearbeitet: Eine Schattenabbildung sammelt die Gewichte aller zulässigen Ketten mit demselben Schatten. Nur bei ausdrücklich begründeter Gleichverteilung wird daraus das einfache Verhältnis „Anzahl passender Ketten / Anzahl aller Ketten“. Die Gegenprobe mit identischer Schattenabbildung, aber unterschiedlichen Gewichten zeigt, dass Häufigkeiten allein keine Wahrscheinlichkeit festlegen.

[W-01 – vollständiger Entwurf, Prüfplan und Modulverbindungen](../../GroTeckRaetsel/W-01/README.md). Verbindungen: F22/F23/F24, R-04, U01, U03 und R-05. Status: Entwurf; Auswahlregel und konkrete Schattenabbildung der ursprünglichen Ketten sind offen. Keine neue mathematische Entdeckung oder allgemeine Schatten-Lieferregel behauptet. **W-01 zählt noch nicht zu den 27 bestehenden Karten.**


**Gegencheck 01.01.2027:** W-01 ist ausdrücklich nur ein offener Kandidat. U01 (Hinreichendheit), U03 (Urbilder) und R-04 (Rückführbarkeit) decken bereits die allgemeinen Informations- und Faserfragen ab. Die deterministische Ringumlaufverteilung in `Sunny-Allgemeine-Ringverteilung.md` ist keine Wahrscheinlichkeitsverteilung, solange keine Auswahlregel auf den Startzuständen festgelegt ist. Eigenständige Aufnahme erst nach Benennung der konkreten Schattenabbildung und Gewichtung.

**Begrenzte 72er-Gegenprobe:** Bei gleichverteilten Phasen 51/72 ohne Zusatzbit, P maximal 69/72, Q maximal 72/72; 1.024 Masken unabhängig geprüft. PR #95 ist übernommen, allgemeine W-01-Gewichtung bleibt offen. [Arbeitskarte](../../GroTeckRaetsel/W-01/README.md).
