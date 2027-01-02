29.12.2026 | Universalformel und Rätselverbund | Dennis C. Großer | GroTeck Hausmeisterservice · KiBi Spezial | GT-MAT-M07

# GroUniversalformel – Ein modularer Forschungsrahmen für Informationserhaltung, Beziehungen und dezentrale Systeme

**Freigegebener Forschungsrahmen (29.12.2026).** Forschungsimpuls Dennis C. Großer, modulare Zuordnung und Gegenproben mit ChatGPT. [ORCID](https://orcid.org/0009-0001-0727-9505) · [Originalformel](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Universalformel.md) · [Grundsprache](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/Grundsprache-und-Loesungswege.md) · [Forschungsbericht](https://doi.org/10.5281/zenodo.25754389) · [Clay Mathematics Institute](https://www.claymath.org/millennium-problems/)

**Das Beispiel 2 und 26.** Auf dem 24er-Ring landen beide am selben Platz. Für die Frage „Welcher Platz?“ reicht der Rest. Für „Welcher ursprüngliche Schritt?“ fehlt die Umlaufzahl. Für „Ist die Schrittzahl gerade?“ genügt sogar ein einziges Bit. Genau deshalb kommt die Frage vor der Wahl der Darstellung.

[Nachtrag zum Abgleich der 398 Lean-Deklarationen](Satzabgleich.md) · [Satzmatrix](Satzmatrix.csv)

[Informationserhaltung in Modulketten](Modulketten.md) · [34 Fachmodule](Fachmodule.csv) · [27 Aufgabenkarten](Aufgaben.csv) · [Kettenprobe](Kettenprobe.py)

[Aktueller Haltepunkt mit Lean-Nachweis, Zwei-Knoten-Probe und Literaturvergleich](Haltepunkt.md)

## 1 · Gesamtformel als Arbeitsablauf

1. **Gesucht → gegeben → Formel.** Die Originalschreibweise ist C = F(A,B) für zwei Eingaben. Im erweiterten Rahmen bezeichnet A den Bestand, B die Aufgabe, R die Betrachtungsrichtung und E die Ebene. Im Folgenden heißt der Arbeitsweg w, damit Ergebnis und Weg unterscheidbar bleiben.
2. **Unterschied und Bezug.** U–B–U beschreibt, welche unterscheidbaren Einträge wie verbunden sind. Die interne Benennung lautet 2 Unterschied, 3 Bezug, 4 Änderung, 5 Ordnung. 1 steht am Anfang und 10 für den Neuanfang. Weitere Bedeutungen werden hier nicht ergänzt.
3. **Kompass und Ebene.** Vom Ziel rückwärts die notwendigen Voraussetzungen bestimmen, dann vorwärts vom Original zum Ergebnis prüfen. Betrachtungsrichtung und Wirkungsrichtung getrennt halten. Jeder Teil kann als eigener Verbindungspunkt wieder dieselben Fragen stellen. Auf jeder Ebene gelten eigene Definitionen und Übergabebedingungen.
4. **Zulässigkeit.** Für jeden Kandidaten einzeln belegen, ob er die benötigte Information erhält, alle Voraussetzungen erfüllt, für den vorgesehenen Einsatz freigegeben ist, die geforderte Eindeutigkeit erfüllt und für die konkrete Frage sinnvoll ist. „Unbekannt“ sperrt die Freigabe und lässt die mathematische Wahrheit offen. Eindeutigkeit betrifft die geforderte Aussage, nicht automatisch den Weg oder die Darstellung.
5. **Minimalität.** Nur zulässige Wege anhand vorab gewählter Kosten vergleichen. Alle Gleichstände erhalten. Ist die Auswahl leer, die fehlende Voraussetzung benennen. Für unendliche Mengen ist die Existenz eines Minimums gesondert nachzuweisen. Ein boolescher Sinnfilter liefert keine Rangordnung der Sinnhaftigkeit.
6. **Wiederholung und Stopp.** Nach jeder Änderung Original, Zwischenwerte, Gegenprobe und Rückweg erhalten. Bei Wiederholung ohne neuen Beleg, fehlender Voraussetzung oder ausgeschöpftem Budget stoppen. Ein Stopp entscheidet die offene Frage nicht.

$$
Z(A,B;R,E)=\{w\in W:\ H(w)\land V(w)\land G(w)\land D(w)\land S(w)\}
$$

$$
W^*=\{w\in Z:\ \forall v\in Z,\ K(w)\le K(v)\},\qquad C_w=F_w(A,B\mid R,E).
$$

H, V, G, D und S stehen für die fünf Kriterien in Punkt 4. Diese Zusammenführung ist eine Arbeitsnotation. Der [Modulbauplan](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroModulbauplan.lean) enthält vier Bedingungen. Die [Selbstprüfung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean) behandelt den Sinnfilter. Die gemeinsame [Fünferfassung](../GroSinn.lean) ist in zwei lokalen Lean-Läufen geprüft; die Reproduktion und Axiome sind im [Prüfstand](Haltepunkt.md) dokumentiert.

### Hinreichend oder vollständig rückführbar?

Für Darstellung T und Ja-Nein-Frage Q gilt nach [GroHinreichend](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean) genau dann Q = g ∘ T für ein g, wenn T(x) = T(y) stets Q(x) = Q(y) nach sich zieht. Eine konkrete Kollision mit verschiedenen Antworten verwirft die Darstellung für diese Frage. Eine Kollision allein reicht dazu nicht.

**Zusammensetzen.** Wenn ein erster Schritt Q = g ∘ T erhält und der zweite g = h ∘ U, dann gilt durch Einsetzen Q = h ∘ U ∘ T. Dazu muss der zweite Schritt genau die vom ersten benötigte Zwischenfrage erhalten. Gegenprobe am Ring: Nach T(n) = n mod 24 bewahrt U(r) = r mod 2 die Parität. Für den genauen Platz gehen 2 und 4 ineinander über. Das liefert eine konkrete Prüfung zwischen zwei Modulen.

### Modulprinzip

Jeder Satz, jedes Fachgebiet und jede Rätselkarte kann ein Baustein sein. Box in Box; „Endlich gebaut, unendlich drehbar“: endlich beschriebene Komponenten, bedarfsgerecht kombinierbar und aus unterschiedlichen Richtungen betrachtbar. Jede reale Kombination benötigt eigene Voraussetzungen und Prüfung. Keine produktive Netzwerkimplementierung wird hier veröffentlicht.

[Übersetzungstabelle der Grundsprache](Uebersetzungstabelle.md) · [Öffentliche Rätselecke](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md).

## 2 · Sieben getrennte Arbeitsmodule

### M01 · P versus NP

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M01/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/p-vs-np/) · Offen

**Prüfweg** — Definition einer Entscheidungssprache → Länge der Eingabe → Zeuge und Prüfer → Aufwand für die ganze Familie.

**Anschluss** — GroSudoku · R-05 · U01. Das veröffentlichte 9×9-Gitter liefert einen überprüfbaren Einzelfall. R-05 trennt eine zulässige Folge vom Nachweis ihrer Minimalität.

**Gegenprobe** — Ein fester Spielplan hat beschränkte Größe. Selbst eine vollständige Suche auf diesem Brett macht keine asymptotische Aussage.

**Haltepunkt** — Für die allgemeine Klassenfrage fehlt ein Beweis von Gleichheit oder Trennung. Kosten für eine begrenzte Kandidatenliste reichen nicht.

### M02 · Riemannsche Vermutung

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M02/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/riemann-hypothesis/) · Offen

**Prüfweg** — Nichttriviale Nullstellen von ζ → Symmetrie zur Geraden Re(s)=1/2 → Lage jeder einzelnen Nullstelle.

**Anschluss** — R-03 · R-04 · U01. R-03 liefert das Spiegelmotiv. U01 fragt, ob die bekannte Symmetrie die Lage festlegt.

**Gegenprobe** — Die reellen Koordinaten {1/4,3/4} bilden eine spiegelsymmetrische Menge ohne Mittelpunkt als Element. Das sind Testzahlen, keine behaupteten Nullstellen.

**Haltepunkt** — Das gesuchte Resultat betrifft jede nichttriviale Nullstelle. Der Übergang von der Symmetrie der Menge zur Fixierung jedes Elements fehlt.

### M03 · Navier–Stokes

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M03/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/navier-stokes-equation/) · Offen

**Prüfweg** — Eine zugelassene Fassung wählen → glatte divergenzfreie Anfangsdaten in drei Dimensionen → Zeitentwicklung → globale Existenz und Glattheit beziehungsweise zulässiger Gegenfall.

**Anschluss** — R-01 · U02 · U01. R-01 und U02 helfen, die exakt kontrollierte Größe zu benennen. Eine Mengenzählung ist keine Energieabschätzung.

**Gegenprobe** — Auf [0,2π] hat sin(nx) für positive ganze n stets dasselbe Integral des Quadrats, π. Das Integral des Quadrats der Ableitung ist n²π. Das Beispiel ist keine Strömungslösung.

**Haltepunkt** — Eine Schranke für eine Größe kontrolliert nicht automatisch Ableitungen. Für das Original fehlen die erforderliche globale Regularitätsaussage oder ein Gegenfall nach den Originalbedingungen.

### M04 · Hodge-Vermutung

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M04/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/hodge-conjecture/) · Offen

**Prüfweg** — Glatte projektive komplexe Varietät → rationale Hodge-Klasse vom Typ (p,p) → rationale Linearkombination von Klassen algebraischer Zyklen der Kodimension p.

**Anschluss** — U04 · R-04 · U01. U04 fordert den Erhalt der relevanten Beziehungen. R-04 trennt Existenz einer Darstellung von ihrer Eindeutigkeit.

**Gegenprobe** — In einem zweidimensionalen rationalen Vektorraum erzeugen (1,0) und (2,0) nur eine Gerade. Zwei Kandidaten belegen keine vollständige Erzeugung.

**Haltepunkt** — Für jede geforderte Klasse ist die Zugehörigkeit zum entsprechenden Spann zu zeigen. Eine eindeutige Darstellung wird dafür nicht verlangt.

### M05 · Birch und Swinnerton-Dyer

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M05/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/) · Offen

**Prüfweg** — Dieselbe elliptische Kurve über Q festhalten → algebraischen Rang und Nullstellenordnung ihrer L-Funktion bei s=1 als unterschiedliche Begriffe kennzeichnen → Aussageumfang festlegen.

**Anschluss** — U01 · U04 · M05-Wörterbuch. Das vorhandene Wörterbuch trennt die beiden Begriffe. Hier geht es um die Einordnung der Rangfassung.

**Gegenprobe** — Gleiche Einträge in einer endlichen Vergleichstabelle rechtfertigen keine Gleichsetzung der Definitionen.

**Haltepunkt** — Die allgemeine Gleichheit ist offen. Die stärkere Aussage zum führenden Koeffizienten ist eine gesonderte Beweisaufgabe.

### M06 · Yang–Mills und Massenlücke

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M06/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/yang-mills-the-maths-gap/) · Offen

**Prüfweg** — Jede kompakte einfache Eichgruppe → nichttriviale Quantenfeldtheorie auf dem vierdimensionalen euklidischen Raum mit den verlangten Eigenschaften → positive Massenlücke.

**Anschluss** — R-05 · U01 · U03. R-05 zeigt im endlichen Beispiel, wie ein Minimum nachgewiesen wird. Der Grenzübergang braucht eine eigene Begründung.

**Gegenprobe** — Die Mengen {1,1/2,…,1/n} haben je ein positives Minimum. Über alle n ist die größte gemeinsame untere Schranke null. Das Beispiel ist kein Spektralmodell.

**Haltepunkt** — Existenz der Theorie und ein strikt positiver Abstand über dem Vakuum sind getrennt nachzuweisen. Positive Werte in endlichen Näherungen genügen nicht.

### M-K01 · Poincaré-Vermutung

[GroTeck-Original](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M-K01/README.md) · [Fachfrage beim CMI](https://www.claymath.org/millennium/poincare-conjecture/) · Externer Kontrollfall

**Prüfweg** — Geschlossene, einfach zusammenhängende dreidimensionale Mannigfaltigkeit → Homöomorphie zur 3-Sphäre.

**Anschluss** — U04 · R-04 · R-06. Der extern bewiesene Satz dient als Kontrollfall. Beim erneuten Übersetzen müssen Dimension, Geschlossenheit, einfacher Zusammenhang und die Zielrelation erhalten bleiben.

**Gegenprobe** — Ohne Geschlossenheit erfüllt der dreidimensionale euklidische Raum die übrigen Voraussetzungen, ist aber nicht kompakt und daher nicht homöomorph zur 3-Sphäre.

**Haltepunkt** — Gelöst durch Grigori Perelman. Die eigene Aufgabe ist die korrekte Rückübersetzung. Der Graphentest aus U04 ersetzt den Beweis nicht.

## 3 · Zwölf eigene Fragen und acht weitere Prüfdokumente

Die Verknüpfungen dienen dem Vergleich. Ein gemeinsamer Baustein überträgt keinen Beweis zwischen Fachgebieten.

| Original | Gesucht | Prüfaufgabe | Ergebnis und Grenze |
|---|---|---|---|
| [R-01](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-01/README.md) | Wann ist die Menge nach dem Zusammenfügen gleich der Summe? | Addition der Anzahlen; Gegenbeispiel Anzahl² bei bloßer Erhaltung | Formal begrenzte Teilantwort, UP-O-09 offen |
| [R-02](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-02/README.md) | Folgt die Fünfeckform ohne geometrische Zusatzvorgabe? | Regelmäßigkeit und reelle Kosinus-/Grenzwertbedingung unabhängig nachweisen | Öffentlicher Entwurf; keine Freigabe von Modell B |
| [R-03](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-03/README.md) | Welche Zwischenbezüge bleiben zwischen zwei festgelegten Grenzzahlen? | Abstand/Summe im abgegrenzten Modell prüfen | Begrenzte formale Antwort, keine allgemeine Lernregel |
| [R-04](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-04/README.md) | Kann aus einem Ergebnis das ursprüngliche Gegebene eindeutig bestimmt werden? | Injektivität und Rückweg; Kollision als Gegenfall | Begrenzte formale Antwort; Quersumme kein allgemeiner Rückweg |
| [R-05](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-05/README.md) | Welche zulässige Folge führt im festen Modell mit minimalen Einheitskosten zurück? | Alle Kandidaten prüfen, Einheitskosten | STS im definierten Modell eindeutig; allgemeine Übertragbarkeit offen |
| [R-06](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-06/README.md) | Unter welchen Kopplungsbedingungen entsteht eine bestimmte Form? | Lage, Drehung, tatsächliche Berührung und Lernwirkung getrennt prüfen | Dokumentierter Modellbericht; keine fachliche Abnahme |
| [R-07](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-07/README.md) | Welche Zahlbeziehung gilt über die Beispiele hinaus? | Allgemeine Größenabschätzung mit Originalbedingungen | Beispiele und Übersetzung; ABC-Beweis nicht beansprucht |
| [R-08](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/R-08/README.md) | Welche Bedeutung ist jeder benannten Position zugeordnet? | Definition prüfen, weitere Positionen nicht erraten | 2 Unterschied, 3 Bezug, 4 Änderung, 5 Ordnung intern abgenommene Definition; kein allgemeiner Satz |
| [U01](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U01/README.md) | Reicht die vorhandene Darstellung aus, um genau die gesuchte Information zu bestimmen? | H(x)=H(y) ⇒ Q(x)=Q(y); Kollision gegenprüfen | Begrenzte Abnahme, mathematisches Hinreichendkeitskriterium; keine automatische Auswahl |
| [U02](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U02/README.md) | Welche zusätzliche Voraussetzung macht die Erhaltung zur Addition? | R-01 Gegenmodell Anzahl² und disjunkter Sonderfall | Teilantwort über R-01, nicht doppelt als Entdeckung zählen |
| [U03](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U03/README.md) | Wann führt eine Zerlegung zu genau einem Urbild, mehreren oder keinem? | Existenz und Eindeutigkeit getrennt; Summe allein kann mehrdeutig sein | Begrenzte Teilantwort; r+24q mit 0≤r<24 eindeutig rückführbar |
| [U04](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/README.md) | Wann bleibt eine Struktur bei Wechsel der Fachsicht wirklich gleich? | Isomorphie prüfen; Sechserring ≠ zwei getrennte Dreierringe | Endlicher Modellbeweis, fachübergreifende Eignung offen |
| [ABC-Vermutung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/ABC-Vermutung.md) | Wie hängen Summe und unterschiedliche Primfaktoren zusammen? | (2,3,5) liefert rad=30, keine ungewöhnlich große c | Beispiel, allgemeiner Beweis nicht beansprucht |
| [Collatz-Vermutung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Collatz-Vermutung.md) | Führt der wiederholte Unterschied gerade/ungerade für jeden Start zum Anfang? | Lean: erste acht Werte; dokumentierte endliche Million-Probe | Endliche Probe, allgemeine Frage offen |
| [Goldbach-Vermutung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Goldbach-Vermutung.md) | Lässt sich jede gerade Zahl ab 4 in zwei zulässige Primbausteine zerlegen? | Dokumentierte Probe bis 1.000.000 | Endliche Probe, allgemeine Frage offen |
| [GroNeunRaetsel](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroNeunRaetsel.md) | Erhält eine mod-26-Darstellung die Quersumme mod 9? | Quersumme reihenfolgeblind; mod 26 bestimmt mod 9 nicht | Begrenzte mathematische Negativantwort, keine Sicherheitsgarantie |
| [GroNeunerachse](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroNeunerachse.md) | Welche Neunen liegen gegenüber und welche neue Verbindung folgt daraus? | Position 10/22, Abstand 12; geometrische Annahme separat | Begrenzte Positionserklärung, räumliche Schließung offen |
| [Primzahlzwillinge](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Primzahlzwillinge.md) | Welche Eigenschaft hat die Mitte eines Primzahlpaars mit Abstand zwei? | p+1 durch 6 teilbar; GroZwillingMitteSechs | Formaler Lückensatz, kein Unendlichkeitsbeweis |
| [Schattenketten-Positionsformel](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Schattenketten-Positionsformel.md) | Welche Angaben erhalten die Position der festen Kette? | Anzahl k, kleinster Teil b: n=2k−1 oder 2k; Verlust ohne eine Angabe | Abgegrenzte Herleitung, keine allgemeine Komplexitätsaussage |
| [GroSudoku](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroSudoku.md) | Welche vollständige zulässige Belegung erfüllt Reihe, Spalte und Block? | Schnittmenge und Gruppenprüfung; Vergleichssuche 81/81 | Ein Rätsel vollständig gelöst, eindeutige Lösung; P vs NP bleibt offen |

## 4 · Fachregister und Grenzen der Erfassung

[34 Fachgebiete](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Fachgebiete-34.md) und [27 Fachknoten](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroWissen/Fachregister.md) sind getrennte Betrachtungsebenen. [Fachpaare.csv](Fachpaare.csv) enthält die Originalzeilen. [Fachfragen.csv](Fachfragen.csv) ist die lokale Kopie der [Grundsprache](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroWissen/Raetsel-Grundsprache.csv). 351 unterschiedliche Paare, 31 ausdrücklich offene Querfragen, 320 weitere Suchbezüge ohne Fachlösung. Alle 351 bleiben als Fragen erhalten.

Das [historische Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/GroRaetselregister.md) nennt zusätzlich Hilbert, Smale, Landau, Physik, Ökologie und weitere Kataloge. Hier sind nur die einzeln zugänglichen 19 Kennungen und acht Prüfdokumente des Grundsprachenregisters einzeln zugeordnet. U02 und R-01 überlappen. Das Sudoku ist auch Beispiel für M01. Keine Addition zu einer Zahl unabhängiger Lösungen.

<details><summary>Die 31 ausdrücklich offenen Querfragen nach Fachpaar</summary>

- [Zeile 4](Fachpaare.csv#L4) · Informatik und Chemie
- [Zeile 36](Fachpaare.csv#L36) · Mathematik und Pädagogik
- [Zeile 40](Fachpaare.csv#L40) · Mathematik und Geschichtswissenschaft / Quellenkunde
- [Zeile 42](Fachpaare.csv#L42) · Mathematik und Informationssicherheit
- [Zeile 43](Fachpaare.csv#L43) · Mathematik und Religionswissenschaft
- [Zeile 46](Fachpaare.csv#L46) · Mathematik und Rechtswissenschaft
- [Zeile 60](Fachpaare.csv#L60) · Physik und Pädagogik
- [Zeile 64](Fachpaare.csv#L64) · Physik und Geschichtswissenschaft / Quellenkunde
- [Zeile 66](Fachpaare.csv#L66) · Physik und Informationssicherheit
- [Zeile 70](Fachpaare.csv#L70) · Physik und Rechtswissenschaft
- [Zeile 83](Fachpaare.csv#L83) · Chemie und Pädagogik
- [Zeile 87](Fachpaare.csv#L87) · Chemie und Geschichtswissenschaft / Quellenkunde
- [Zeile 89](Fachpaare.csv#L89) · Chemie und Informationssicherheit
- [Zeile 90](Fachpaare.csv#L90) · Chemie und Religionswissenschaft
- [Zeile 93](Fachpaare.csv#L93) · Chemie und Rechtswissenschaft
- [Zeile 94](Fachpaare.csv#L94) · Chemie und Kognitionswissenschaft
- [Zeile 126](Fachpaare.csv#L126) · Astronomie und Pädagogik
- [Zeile 132](Fachpaare.csv#L132) · Astronomie und Informationssicherheit
- [Zeile 136](Fachpaare.csv#L136) · Astronomie und Rechtswissenschaft
- [Zeile 156](Fachpaare.csv#L156) · Geowissenschaften und Rechtswissenschaft
- [Zeile 167](Fachpaare.csv#L167) · Informationstheorie und Soziologie / Gemeinschaftsforschung
- [Zeile 180](Fachpaare.csv#L180) · Informationstheorie und Politikwissenschaft
- [Zeile 187](Fachpaare.csv#L187) · Ingenieurwissenschaften / Systemtechnik und Geschichtswissenschaft / Quellenkunde
- [Zeile 190](Fachpaare.csv#L190) · Ingenieurwissenschaften / Systemtechnik und Religionswissenschaft
- [Zeile 224](Fachpaare.csv#L224) · Pädagogik und Wissenschaftstheorie
- [Zeile 230](Fachpaare.csv#L230) · Pädagogik und Geophysik
- [Zeile 261](Fachpaare.csv#L261) · Soziologie / Gemeinschaftsforschung und Statistik
- [Zeile 293](Fachpaare.csv#L293) · Philosophie / Wissenschaftstheorie und Elektrotechnik
- [Zeile 305](Fachpaare.csv#L305) · Informationssicherheit und Geophysik
- [Zeile 335](Fachpaare.csv#L335) · Rechtswissenschaft und Geophysik
- [Zeile 352](Fachpaare.csv#L352) · Politikwissenschaft und Statistik

</details>

## 5 · Gegenprüfung und Rückweg

Im gemeinsamen Verzeichnis mit Python 3 ausführen: `python Pruefen.py`. Der Test vergleicht bei U01 alle 16 binären Darstellungen auf vier Objekten mit allen 16 binären Fragen und prüft unabhängig alle vier möglichen Funktionen g. Keine Darstellung von vier Objekten durch zwei Werte ist injektiv. Trotzdem lassen sich 60 der 256 Kombinationen beantworten.

```text
Filter 32/32, Gleichstand, Lücke und Typgrenze bestanden
U01: 256 Vergleiche, davon hinreichend 60
R-05: alle 15 Wörter bis Länge 3 geprüft, nur STS
U04: keine der 720 Zuordnungen erhält alle Ringkanten
U03: 8736 Rückwege mit Umlauf, Kollision ohne Umlauf
M02 und M06: Gegenproben zu Schlussregeln bestanden
8168 von 8169 Mitten durch 6 teilbar
351 Paare, 27 Fachnamen, 31 markierte Querfragen
```

[Änderung zu den Primzahlzwillingen](https://github.com/dcgrosi/GroTeckMathe/commit/30b9971eef2d4ff8727dc4229a00294b5119c954) · [Lean-Verbund](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselVerbund.md) · [Ring](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalRingverbund.lean) · [Selbstprüfung](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean). Die Python-Proben prüfen endliche Beispiele, nicht die offenen Millennium-Aussagen. Die neun zusätzlichen Sätze wurden separat lokal kompiliert; [Lean-Quelltext](../GroModulkette.lean), [Fünferfassung](../GroSinn.lean), [Prüfprotokoll](Lean-Protokoll.txt).

GT-MAT-M07 | GroTeck Hausmeisterservice · KiBi Spezial | Dennis C. Großer | Gegenproben lokal bestanden, sechs offene Fachfragen | 29.12.2026


## Herkunft und Stand

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial. Die 398 Deklarationen sind ein fixierter öffentlicher Ausgangsbestand, die neun zusätzlichen Deklarationen sind gesondert. Bekannte mathematische Grundlagen, eigene Modellierung, geprüfte Formulierungen und offene Fragen bleiben unterschieden. Keine Behauptung neuer allgemeiner Sätze oder einer Lösung offener Millennium-Probleme; keine private Modulwerkstatt, Betriebsdaten oder produktive KI-/Netzimplementierung enthalten.


## Ergänzung 30.12.2026 · GT-MILL-PRUEFSATZ-3012
[Sieben Übersetzungen, fünf Bedingungen und Original-Prüfsätze](Millennium-Pruefsatzverbund.md): genaue lineare Darstellbarkeitsbrücke mit mathematischem Beweis und 20.195/20.195 endlichen Gegenproben; keine eigene allgemeine Millennium-Lösung. Freigegeben durch Dennis Christian Großer, ORCID 0009-0001-0727-9505.


## Zweite geprüfte Runde · GT-MILL-PRUEFRUNDE-02-3012
[Sieben weitere Fachanschlüsse mit Prüfcode](Millennium-Zweite-Pruefsatzrunde.md), öffentlich freigegeben am 30.12.2026: exakter Graphenrang, vollständige Klassifikation normierter Begleitmatrix-Drehphasen, uniforme skalierte Kreislücke und vier weitere Fachmodelle. 4.508 endliche Gegenproben; keine eigene allgemeine Millennium-Lösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## Dauerhafte Archivierung · 30.12.2026
Die zwei öffentlichen Millennium-Prüfrunden mit Beweisen und Gegenproben sowie Prüfsummen sind auf Zenodo archiviert: [DOI 10.5281/zenodo.25772695](https://doi.org/10.5281/zenodo.25772695), Forschungsbericht (CC BY 4.0), Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Der Datensatz ist als Ergänzung zum [Basisbericht](https://doi.org/10.5281/zenodo.25754389) verknüpft. Keine eigene allgemeine Millennium-Lösung oder externe Begutachtung.


## Öffentliche mathematische Teillösungen – 30.12.2026
[Teillösungsregister: Beweise, Prüfcode und Originalfragen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/README.md). Dennis Christian Großer · ORCID 0009-0001-0727-9505. Alle 27 erfassten mathematischen Karten mit bisher belegten Teilantworten/Fachanschlüssen und offenen Restfragen verknüpft; 24 neue öffentliche Dateien, keine 27 vollständig gelösten Rätsel behauptet. Öffentlich freigegeben, private Betriebs- und Produktdaten unverändert.


## Sunny-Lean-Nachtrag 30.12.2026
[Stiller Fixpunkt und Kette kennt sich selbst](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Sunny-Fixpunkt-Kette.md): PR #84 übernommen; Lean-Prüflauf 52646163673 grün. Endlicher Schatten auf Fin 9; Originalkette unendlich. Dennis Christian Großer · ORCID 0009-0001-0727-9505; Lean-Originale Sunny/Grok.

## Allgemeine Ringverteilung · 30.12.2026
[Allgemeiner Umlauf- und Box-in-Box-Satz](Sunny-Allgemeine-Ringverteilung.md): Für alle k≥1 modulo 3^k exakt 3^(s−1) Umläufe der Länge 8·3^(s−1) in Schicht s, plus ein Fixpunkt. Jede nichttriviale Bahn hat genau drei Kindbahnen. Algebraischer Induktionsbeweis, 66.429 endliche Zustände vollständig gegengeprüft; allgemeiner Satz noch nicht in Lean formalisiert. Öffentliche Freigabe Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).

## Vier Lean-Module · 30.12.2026
[Collatz-Kleinprobe, Schattensumme, Zwei-Drei-Kette und R-01-Gegenmodell](Sunny-Vier-Lean-Module.md). [PR #85](https://github.com/dcgrosi/GroTeckMathe/pull/85) erfolgreich geprüft und übernommen. 41 Lean-Dateien im PR grün; 43 neue theorem-Deklarationen inklusive Hilfssätze, nicht 43 unabhängige Rätsellösungen. R-01: Addition eindeutig mit ausdrücklich zusätzlicher Einerschritt-Kopplung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## Zwei Teilantworten · 30.12.2026
[Minimale Additionsregeln und Kindringindex](Addition-Kindring-Teilantworten.md): R-01/U02, Einerschritt plus lokale Gruppierung äquivalent zur Addition auf Nat; R-06/U01/U03/R-04, eine ternäre Ziffer identifiziert den Kindring bei fester Nichtnull-Elternbahn und gewähltem Elternzustand. Allgemeine schriftliche Beweise und 1.611 endliche Hebungen gegengeprüft, keine neue Lean-Abnahme. Freigabe Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## Lean-Abnahme PR #86 · 30.12.2026
[R-01/U02 und R-06/U01/U03/R-04](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Addition-Kindring-Teilantworten.md): 14 neue Lean-Sätze in zwei Dateien, 43/43 Lean-Dateien im [PR-Prüflauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52650518726) grün, kein sorryAx in den neuen 14 Axiomabfragen. Addition auf Nat aus Einerschritt und lokaler Gruppierung exakt charakterisiert, beide Regeln im Bündel notwendig. Kindringindex: Fin3-Verschiebungsklassen vollständig getrennt, ein ternärer Wert für Kindring, zweiter für Phase; allgemeine arithmetische Hebung für beliebige 3^k bleibt schriftlich bewiesen, nicht in diesem Lean-Modul formalisiert. Keine neue allgemeine Millennium-Lösung. [PR #86](https://github.com/dcgrosi/GroTeckMathe/pull/86) übernommen. Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## GT-MAT-RAETSEL-GESAMTMODUL-3012 · 30.12.2026
[Öffentliches Matherätsel-Gesamtregister](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Gesamtregister.md) mit [maschinenlesbarem Index](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Gesamtregister.csv): 27 bestehende Mathekarten, 48 historische mathematische und angrenzende Katalogpositionen (Hilbert, Smale, Landau, SJTU/Science) und 26 MAT-Fachpaarfragen, sechs Quellthemen als Verbindungsmodule. 101 Registerpositionen mit Überschneidungen, keine 101 unabhängigen Lösungen. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial. Öffentlich freigegeben; Originale und Prüfgrenzen erhalten.


## Offener Forschungsauftrag GT-UF-SELBSTPRAXIS-3012 · 30.12.2026
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“
[Universalformel im eigenen Werdegang: neun konkrete Fallbeispiele, Quellcode, Gegenproben und Einladung zur unabhängigen Prüfung](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Universalformel-Praxisauftrag.md). Neue isolierte JavaScript-Modellprobe: 10.884/10.884 Assertions erfolgreich; positive und negative Fälle. Externe Projektbeiträge und vorhandene Lean-Nachweise separat ausgewiesen. Ziel: selbstbestimmter Handlungsspielraum; universelle Gültigkeit, allgemeine Millennium-Lösung und unabhängige Replikation ausdrücklich offen. Bezugsbericht [Zenodo 10.5281/zenodo.25793452](https://doi.org/10.5281/zenodo.25793452). Keine neue DOI.
30.12.2026 · GT-UF-SELBSTPRAXIS-3012 · Navi, im Auftrag Dennis Christian Großer · öffentliche Modellprobe und Forschungsauftrag


## GT-MAT-UNIVERSAL-SELBST-0201 · 02.01.2027
[Selbstprüfung am vorhandenen mathematischen Bestand](Teilloesungen/GT-MAT-UNIVERSAL-SELBST-0201.md): minimale Zusatzinformation im endlichen Ringphasenmodell mit schriftlicher Herleitung und JavaScript-Reproduktion (2.100 Kombinationen, 4.812.000 Auswertungen), Wiederbestätigung 72er und R-05, bereits vorhandener Neunerreduktionssatz als Rückweg aus der beschränkten qZ-Implementierung. Keine neue Lean-Formalabnahme oder Neuheitsbehauptung; Originale und Nullkonvention bleiben erhalten.
