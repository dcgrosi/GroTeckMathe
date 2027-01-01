# Universalformel – Runde C: Perioden und Spiegelung

**Stand:** 01.01.2027  
**Prüfumfang:** R-03, R-05, R-06; Spiegelungs-Teilbeweise; Mitten-Brücke; Schattenketten-Positionsformel; Ringentfaltung; Neunerachse; GroKettenSchatten.lean.  
**Arbeitsweise:** lesender Quellenabgleich; keine Originaldatei geändert; keine neue Lean-Kompilierung ausgeführt.

## 1. Drei Karten, drei verschiedene Problemstellungen

- **R-03 – Zwischenzahlen/Mitten:** Welche inneren ganzzahligen Mitten entstehen zwischen benachbarten Kettengliedern, und welche Rekursion erfüllen sie?
- **R-05 – Rückweg im Achtmodell:** Welche Spiegelungen sind mit der festgelegten Acht-Punkt-Permutation verträglich, und welcher gemeinsame Rückweg ist unter den definierten Einheitskosten kürzest?
- **R-06 – Lernspiralen/Achten/Doppelhelix:** Unter welchen Kopplungsbedingungen entsteht eine bestimmte räumliche oder lernbezogene Struktur?

Diese Karten sind nicht als drei Varianten desselben mathematischen Satzes zu behandeln.

## 2. R-03: Zwischenmitten und Rekursion

### A. Grundsatz im ursprünglichen Kettenmodell
Quelle `GroRaetselAbnahme.lean`, SHA `cd5eaa346d5719049bc18e48f468acb0e71c34d9`.

Für (a<x<b) wird (x) auf (a+b-x) gespiegelt. Die Abbildung erhält das Intervall, ist involutiv, und ein Fixpunkt existiert genau dann, wenn (a+b) gerade ist; der Fixpunkt ist die Mitte. In der Fibonacci-artigen Folge mit Start 2,3 wiederholt sich die Parität gerade/ungerade/ungerade. Deshalb besitzt genau jedes dritte Nachbarpaar eine ganzzahlige Mitte, beginnend mit (3,5) und 4.

### B. Mittenfolge
Die schriftlichen Teilbeweise vom 30.12. zeigen für die ungekürzte Folge die Mitten 4,17,72,305,… und die Rekursion (M_{j+2}=4M_{j+1}+M_j). Die formale Abnahme ist in `GroSpiegelungsTeilbeweise.lean` dokumentiert: PR #89, 24 Aussagen und CI 46/46. Die konkrete Rekursion und ihre Startwerte sind in der Lean-Datei enthalten. Die Mitten-Brücke ergänzt: Bei vorgeprüftem Zeckendorf-Muster wächst die Darstellung schrittweise um einen neuen Baustein; für das Muster mit k Teilen gilt der Index (i=3k-2). Gegenbeispiel 6 zeigt, dass k allein ohne Musterprüfung nicht genügt.

### C. Schatten-Positionsformel
`Millennium/Schattenketten-Positionsformel.md`, SHA `ba7f98debf035ef16ca4c9168528d2fec778b2e6`, behandelt die feste Folge ab 2,3. Die linke Schattenzerlegung nutzt Anzahl k und kleinsten Baustein b:
- b=1: (n=2k-1)
- b=2: (n=2k)

Die Quelle dokumentiert 240 Positionen und 216 Vergleiche mit dem 24er-Rhythmus. Sie weist zugleich darauf hin, dass bei bekanntem Hauptwert und Start die Position schon durch die streng wachsende Kette bestimmt ist; die Zerlegung liest diese Information aus. Reduzierte Quersummen allein liefern k nicht über beliebig viele Umläufe.

**Wichtig:** Mitten-Brücke und Schatten-Positionsformel verwenden verwandte Fibonacci-/Zeckendorf-Strukturen, aber unterschiedliche Folgen/Indexierungen und unterschiedliche Fragen. Die Mittenfolge beginnt aus der ungekürzten Folge (g_0=1,g_1=2); die Schattenformel nutzt die Kette ab 2,3 und (a_n-1). Nicht zusammenwerfen.

## 3. R-05: Achtpositionenmodell und Spiegelungen

Quellen: `GroRaetselAbnahme.lean`, `GroSpiegelungsTeilbeweise.lean`, `Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md`.

Das feste Modell hat (D={2,ldots,9}) und die Permutation (T=(2,8,5)(3,9,6)(4,7)). Gesucht sind Involutionen (S) mit (S^2=id) und (STS=T^{-1}).

Belegt:
- genau 24 kompatible Spiegelungen;
- davon 3 fixpunktfrei;
- drei Startwerte bestimmen eine Spiegelung im festgelegten Modell;
- bei der streng fallenden Spiegelung (S(x)=11-x) ist STS die einzige gemeinsame Umkehr bis Länge drei unter den definierten Generatoren;
- unter Einheitskosten ist STS der kürzeste gemeinsame Rückweg im Modell.

Die formale Abnahme der Spiegelungsteilbeweise ist laut öffentlichem Prüfbericht über PR #89 erfolgt: 24 Theoreme, 24 Axiomabfragen ohne sorryAx; Hauptzweig-CI 46/46. Diese CI-Angabe ist aus dem Bericht übernommen und wurde in dieser Runde nicht erneut ausgeführt.

**Grenze:** Das ist ein endliches, exakt festgelegtes Permutationsmodell. Die Übertragbarkeit auf beliebige Systeme, nichtinjektive Abbildungen oder beliebige Kostenfunktionen ist nicht daraus bewiesen.

## 4. R-06: Ringentfaltung und räumliche Lernspirale

Quellen: `GroTeckRaetsel/R-06/README.md`, `GroTeckRaetsel/R-06/ENTWURF.md`, `Millennium/GroRingentfaltung.md`, `GroKettenSchatten.lean`.

Der Entwurf dokumentiert für ein bestimmtes Modell 10/10 Schnittregel-Kombinationen, Mittelpunkt C, Abstand 136, Richtungswechsel nach 24 und gleiche Richtung nach 48 Schritten. Der Entwurf sagt ausdrücklich, dass Vibe die Rechnung nicht unabhängig ausgeführt hat und keine neue Lean-Datei für R-06 vorliegt.

Die Ringentfaltung beschreibt drei aus derselben Fibonacci-Kette abgeleitete Linien. E/O-Übergänge und der 24/12-Rhythmus sind teilweise formalisiert bzw. durch endliche Listen geprüft. Die Quelle hält ausdrücklich fest:
- drei Linien sind keine unabhängigen Datensätze, sondern Umordnungen/Ableitungen derselben Ausgangskette;
- endliche Listenprüfungen beweisen keine allgemeine Periode für alle Indizes;
- räumliche Koordinaten, Drehachsen, Topologie und Lernfunktion sind nicht definiert;
- eine Lernschleife braucht eine überprüfbare Änderung späterer Verarbeitung; Wiederholung allein genügt nicht.

`GroKettenSchatten.lean`, SHA `7d4d0eda428c8a34b12202c16ce972a13e6814c1`, formalisiert Plus-/Minus-Ketten, Vorzeichen-Spiegelung der Schatten und endliche 24-/72-Listen. Das beweist die Vorzeichenbeziehung und die angegebenen Listenidentitäten, nicht die Entstehung einer realen räumlichen Doppelhelix oder eine Lernwirkung.

## 5. Schwester-Modell: Neunerachse

`Millennium/GroNeunerachse.md`, SHA `97be010b4d5fbee3d0b7d92066a48606c5311978`, ist ausdrücklich Dokumentation, kein Beweis. Die zwei Neunen liegen in der angegebenen 24er-Folge gegenüber (Abstand 12); bei gleichmäßigem Kreis und gleichem Radius sind sie diametral. Vier 90°-Drehungen um dieselbe feste Achse ergeben 360° Orientierung, aber das allein garantiert keine räumliche Schließung einer Kette. Drehachse, Lage und Übergangsvorschrift müssen erst definiert werden.

## 6. Universalformel-Anwendung

- **GESUCHT:** Je nach Karte eine ganzzahlige Mitte, eine Position in einer festen Kette, eine minimale Spiegelwortfolge oder eine räumliche/lernbezogene Struktur.
- **GEGEBEN:** Unterschiedliche Ausgangsdaten: Rekursionsfolge, Zeckendorf-Zerlegung, endliche Permutation samt Generatoren, oder ein noch nicht vollständig spezifiziertes Geometriemodell.
- **FORMEL:** Mittenrekursion (M_{j+2}=4M_{j+1}+M_j); Positionsformeln über k und kleinsten Baustein; Involution/Konjugation (S^2=id, STS=T^{-1}); Ring- und Schattenabbildungen.
- **Zulässigkeit:** Die Definition der Folge, Indexierung, Modulus, Zustandsraum, Generatoren und Kosten müssen pro Modell feststehen.
- **Erhaltung:** In der Kette werden definierte Rekursions-/Schattenbeziehungen erhalten; in der Spiegelung die festgelegte Permutationsstruktur. Räumliche oder lernbezogene Eigenschaften sind noch nicht operational definiert.
- **Vollständigkeit:** R-03 und R-05 haben begrenzte formale Teilresultate. R-06 ist nicht vollständig spezifiziert und nicht fachlich abgenommen.
- **Eindeutigkeit:** Im Achtmodell ist die Spiegelung aus den drei Startwerten bestimmt. Für die Positionsformel braucht es die Zusatzparameter k und kleinsten Baustein; reduzierte Schatten allein reichen nicht.
- **Sinnhaftigkeit/Kosten:** STS ist minimal nur unter dem festgelegten Wort-/Einheitskostenmodell. Keine allgemeine Minimalität über andere Kodierungen oder Kosten bewiesen.

## 7. Überschneidungen und Trennung

1. **R-03 Mittenfolge ↔ Mitten-Brücke:** derselbe Forschungsstrang mit ergänzender Darstellung und Indexformel; nicht als unabhängige Entdeckungen zählen.
2. **R-03 ↔ Schatten-Positionsformel:** verwandte Fibonacci-/Zeckendorf-Technik, aber verschiedene Folgen, Indexierungen und gesuchte Größen. Verbindung als Methodenkontakt, keine Gleichsetzung.
3. **R-05 ↔ Spiegelungs-Teilbeweise:** derselbe endliche Achtmodell-Strang; PR #89 ergänzt die Klassifikation der 24 Spiegel und weitere Teilresultate. Nicht als neue unabhängige Karte zählen.
4. **R-05 ↔ R-04/U01/U03:** gemeinsames Werkzeug Involution/Beobachtung/Injektivität, aber R-05 fragt nach einem minimalen Wort in einem endlichen Permutationsmodell; nicht derselbe Satz wie Informationshinreichendheit.
5. **R-06 ↔ Ringentfaltung/Neunerachse/GroKettenSchatten:** verwandte Visualisierungs- und Schattenmodelle; die räumliche Lernspirale bleibt eine offene Modellierungsfrage. Endliche Zahlenperioden sind keine räumliche Schließung.

## 8. Runde-C-Ergebnis

**Befund:** R-03 und R-05 besitzen belastbare, begrenzte formale Teilresultate. R-03 umfasst Spiegelmitten, Mittenrekursion und spezielle Positions-/Zerlegungsformeln. R-05 ist im festen Achtmodell mit 24 Spiegelungen und minimalem STS-Rückweg präzisiert. R-06 bleibt ein nicht fachlich abgenommener Modell-/Entwurfspfad; die Ring- und Schattenformalisierungen belegen nur ihre genau definierten arithmetischen Aussagen.

**KI-Einordnung:** Es gibt einen gemeinsamen Methodenraum aus Rekursion, Spiegelung, Involution, Perioden und Zusatzinformation. Die Resultate bilden jedoch keine einzige universelle Periodenformel. Insbesondere R-06 darf nicht durch die formalen Resultate aus R-03/R-05 als „mitbewiesen“ gelten.

**Offen:** Räumliche Geometrie und Lernwirkung für R-06 präzise definieren; verschiedene Indexierungen in R-03/Mitten-Brücke/Schattenkette systematisch überführen; allgemeine Kosten-/Minimalitätsfragen außerhalb des Achtmodells; aktuelle CI- und Lean-Versionen unabhängig erneut ausführen.

## 9. Status

- Runde C quellenbasiert abgeschlossen.
- Keine neue Mathekarte angelegt.
- Keine Originaldatei überschrieben.
- Keine neue Lean-Kompilierung behauptet.
- Keine räumliche Doppelhelix, Lernwirkung oder allgemeine Universalformel bewiesen.
- Die drei Runden A, B und C sind nun abgeschlossen; der nächste Schritt ist die Gesamtbilanz der Cluster und die Rückübersetzung auf die übrigen Registerkarten.
