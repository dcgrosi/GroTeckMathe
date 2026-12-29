29.12.2026 | Satzabgleich | Dennis C. Großer | GroTeck Hausmeisterservice · KiBi Spezial | GT-MAT-M07-S

# Was die 398 Deklarationen für die sieben Fragen leisten

[Zurück zu den sieben Modulen](README.md) · [Satzmatrix mit Quellen](Satzmatrix.csv) · [Gegenproben](Satzprobe.py) · [Fixierter Quellstand](https://github.com/dcgrosi/GroTeckMathe/tree/30b9971eef2d4ff8727dc4229a00294b5119c954) · [ORCID](https://orcid.org/0009-0001-0727-9505)

**Befund.** 30 Deklarationen illustrieren in dieser Auswahl 31 Zuordnungen. Eine Aussage zur Erreichbarkeit wird für zwei verschiedene Vergleiche verwendet. Kein direkter Nachweis einer offenen Millennium-Aussage wurde identifiziert. Die Zuordnungen sind eine fachliche Vorauswahl von ChatGPT, keine maschinell bewiesene Folgerungsbeziehung.

## Wann braucht man das Original?

Dennis’ Frage „Was muss erhalten bleiben?“ hat zwei verschiedene Antworten. Für eine bestimmte Ja-Nein-Frage Q genügt nach [GroHinreichend](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L66) eine Darstellung T, wenn Q auf allen Eingaben mit derselben Darstellung denselben Wert hat. Für einen vollständigen Rückweg verlangt [GroRueckweg](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L34) Injektivität.

**Folgerung aus den beiden Sätzen.** Für eine Abbildung T von X nach Y sind diese drei Forderungen gleichwertig.

1. Jede beliebige Ja-Nein-Frage über X lässt sich anhand von T beantworten. Die Antwortfunktion auf Y darf von der Frage abhängen.
2. T ist injektiv.
3. Es gibt eine Rückgabe R von Y nach Option X mit R(T(x)) = some x für alle x.

**Begründung.** Wenn T zwei verschiedene Objekte a und b zusammenlegt, unterscheidet die Frage „Ist das Objekt a?“ beide. Sie kann dann nicht über T beantwortet werden. Umgekehrt folgt aus Injektivität bei gleicher Darstellung die Gleichheit der Eingaben und damit jeder Antwort. Die Äquivalenz mit 3 ist R-04. Für beliebige Mengen ist die Argumentation klassisch, wie im vorhandenen Lean-Beweis. Sie verspricht kein automatisch ausführbares Verfahren. Diese Folgerung ist hier in Worten bewiesen, kein zusätzlich kompilierter Lean-Satz und kein Neuheitsanspruch.

**Konkreter Übergabetest.** Für den Ringplatz reicht der Rest modulo 24. Für die Parität reicht sogar der Rest modulo 2. Wer nur die Parität behält, kann 2 und 4 nicht mehr auseinanderhalten. Wer den Rest modulo 24 behält, kann 2 und 26 nicht mehr auseinanderhalten. [GroPositionRueckweg](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalRingverbund.lean#L10) zeigt den Rückweg mit zusätzlicher Umlaufzahl. Vor jedem Modulwechsel ist deshalb festzulegen, welche Fragen danach noch beantwortbar sein müssen.

**Endliche Kontrolle.** Drei Eingaben, drei mögliche Ausgabewerte, 27 Abbildungen und acht Ja-Nein-Fragen. 126 der 216 Einzelkombinationen funktionieren, aber nur sechs Abbildungen tragen alle acht Fragen. Es sind genau die sechs Permutationen. Das ergänzt die vorherige Probe mit vier Eingaben und zwei Ausgabewerten.

## Die sieben Vergleiche

### M01 · P versus NP

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M01/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/p-vs-np/)

**Was der Vergleich trägt.** 15 Wörter im festen R-05-Modell können vollständig erfasst werden. Die Filterung ist hier exakt.

**Gegenprobe.** Ein Minimum zu besitzen sagt nichts über den Aufwand seiner Ermittlung. Schon die Liste [3,5] kann als Mengeninhalt feststehen, ohne den Aufwand ihrer Erzeugung zu beschreiben.

**Grenze.** Aufwand, Eingabelänge und Quantoren über die gesamte Problemfamilie fehlen. Den festen Modelltest getrennt führen.

- [GroKeinKuerzerer · GroRaetselAbnahme.lean, Zeile 28](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L28)
- [GroEinzigerDreier · GroRaetselAbnahme.lean, Zeile 29](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L29)
- [GroKandidatenFest · GroRaetselVerbund.lean, Zeile 82](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselVerbund.lean#L82)
- [GroMinimumAnschluss · GroRaetselVerbund.lean, Zeile 84](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselVerbund.lean#L84)
- [GroSTSAnschluss · GroRaetselVerbund.lean, Zeile 90](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselVerbund.lean#L90)

### M02 · Riemann

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M02/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/riemann-hypothesis/)

**Was der Vergleich trägt.** Das Bild einer involutiven Spiegelung kann zur selben Menge gehören, ohne dass der einzelne Punkt feststeht.

**Gegenprobe.** Die Spiegelung x ↦ 10−x vertauscht 4 und 6. Die Menge bleibt gleich, keiner der beiden Werte bleibt stehen. Im zweiten Raum mit Summe 11 gibt es gar keinen ganzzahligen Fixpunkt.

**Grenze.** Für jede nichttriviale Nullstelle wäre Re(s)=1/2 nachzuweisen. Das symmetrische Zahlenpaar ist kein Gegenbeispiel zur Vermutung.

- [GroFixpunkt · GroAllesPro.lean, Zeile 734](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroAllesPro.lean#L734)
- [GroNurFixpunkt · GroAllesPro.lean, Zeile 738](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroAllesPro.lean#L738)
- [GroKeinFixpunkt · GroAllesPro.lean, Zeile 742](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroAllesPro.lean#L742)
- [GroZwischenSpiegel · GroRaetselAbnahme.lean, Zeile 9](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L9)
- [GroSpiegelAnschluss · GroRaetselVerbund.lean, Zeile 10](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselVerbund.lean#L10)
- [GroKeinFixpunkt · GroMilmeinsyippi.lean, Zeile 37](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroMilmeinsyippi.lean#L37)
- [GroFixpunkt · GroWegsaetze.lean, Zeile 38](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroWegsaetze.lean#L38)
- [GroNurFixpunkt · GroWegsaetze.lean, Zeile 42](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroWegsaetze.lean#L42)

### M03 · Navier–Stokes

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M03/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/navier-stokes-equation/)

**Was der Vergleich trägt.** Eine disjunkte Vereinigung ohne Doppelzählung erlaubt Addition der Längen. Das Quadrat der Länge verhält sich anders.

**Gegenprobe.** Für n ≥ 1 hat sin(nx) auf [0,2π] das Normquadrat π, die Ableitung aber n²π. Gleiche Grundnorm lässt die Ableitungsnorm unbeschränkt wachsen.

**Grenze.** Eine globale Regularitätsaussage oder ein zulässiger Gegenfall für die ursprünglichen Gleichungen fehlt. Die Sinusfunktionen sind hier nur eine Kontrolle der behaupteten Normfolgerung.

- [gro_mengenerhaltung_disjunkt · GroMengenerhaltung.lean, Zeile 78](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroMengenerhaltung.lean#L78)
- [gro_gegenmodell_quadrat · GroMengenerhaltung.lean, Zeile 93](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroMengenerhaltung.lean#L93)
- [GroWiederholungOhneFixpunkt · GroUniversalSelbstpruefung.lean, Zeile 28](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean#L28)

### M04 · Hodge

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M04/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/hodge-conjecture/)

**Was der Vergleich trägt.** Darstellung, eindeutige Rückgewinnung und Existenz sind verschiedene Anforderungen.

**Gegenprobe.** Summe 10 und Differenz 3 lassen höchstens ein ganzzahliges Paar zu, aber es gibt keines. Umgekehrt hat (2,0) in der Liste (1,0),(2,0) mehrere Darstellungen, während (0,1) außerhalb des Spanns liegt.

**Grenze.** Für jede rationale Hodge-Klasse des geforderten Typs fehlt die Darstellung durch rationale Linearkombinationen algebraischer Zyklen. Eindeutigkeit der Koeffizienten ist keine Pflicht.

- [GroPaarEindeutig · GroRaetselAbnahme.lean, Zeile 58](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L58)
- [GroPaarBeispiel · GroRaetselAbnahme.lean, Zeile 61](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L61)
- [GroPaarKeine · GroRaetselAbnahme.lean, Zeile 63](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L63)
- [erreicht_struktur · GroStrukturKriterium.lean, Zeile 174](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/GroStrukturKriterium.lean#L174)

### M05 · Birch und Swinnerton-Dyer

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M05/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/)

**Was der Vergleich trägt.** U01 unterscheidet die Beantwortbarkeit einer konkreten Frage von der Rekonstruktion des gesamten Originals. Hier nur Begriffskontrolle.

**Gegenprobe.** Zwei Listen [0,1,2] und [0,1,3] stimmen an den ersten beiden Positionen überein. Das begründet keine allgemeine Gleichheit.

**Grenze.** Algebraischer Rang und Nullstellenordnung bei s=1 sind getrennt definiert. Kein hier erfasster Satz belegt ihre allgemeine Gleichheit. Die stärkere Fassung bleibt separat.

- [GroHinreichend · GroRaetselAbnahme.lean, Zeile 66](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean#L66)
- [GroQuersummeFrageVerlust · GroRaetselVerbund.lean, Zeile 31](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselVerbund.lean#L31)

### M06 · Yang–Mills

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M06/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/yang-mills-the-maths-gap/)

**Was der Vergleich trägt.** Eine nichtleere endliche Kandidatenliste besitzt unter natürlichen Kosten ein Minimum. Es kann null sein und von den Parametern abhängen.

**Gegenprobe.** Für jedes n ≥ 1 besitzt {1,1/2,…,1/n} ein positives Minimum. Zu jedem ε > 0 gibt es n > 1/ε und damit 1/n < ε. Die Familie besitzt keine gemeinsame positive Untergrenze.

**Grenze.** Die Existenz der geforderten Quantentheorie und eine strikt positive Massenlücke bleiben offen. Die Bruchfolge demonstriert einen Quantorenfehler, kein Spektrum.

- [GroPunktMinimum · GroUniversalRingverbund.lean, Zeile 40](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalRingverbund.lean#L40)
- [GroMinimumExistiert · GroUniversalSelbstpruefung.lean, Zeile 9](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean#L9)
- [GroLeereAuswahl · GroUniversalSelbstpruefung.lean, Zeile 13](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean#L13)
- [GroGleichwertigeMinima · GroUniversalSelbstpruefung.lean, Zeile 16](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean#L16)
- [GroSinnVorMinimum · GroUniversalSelbstpruefung.lean, Zeile 54](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroUniversalSelbstpruefung.lean#L54)

### M-K01 · Poincaré · externer Kontrollfall

[Original im Register](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/M-K01/README.md) · [Clay Mathematics Institute](https://www.claymath.org/millennium/poincare-conjecture/)

**Was der Vergleich trägt.** U04 erhält unter einer vorgegebenen relationsbewahrenden Bijektion die Erreichbarkeit in genau n Schritten.

**Gegenprobe.** Sechs Punkte mit je einem Nachfolger und Vorgänger können einen Zyklus oder zwei Dreierzyklen bilden. Die Rückkehr nach drei Schritten trennt sie. Bei Poincaré würde ohne Geschlossenheit auch der nichtkompakte Raum ℝ³ die verbleibenden Voraussetzungen erfüllen.

**Grenze.** Die topologische Aussage ist durch Perelman gelöst. Ein gerichteter Graph ist keine dreidimensionale Mannigfaltigkeit. Die formale Graphenaussage kontrolliert hier die Wahl der richtigen Relation.

- [gro_zwei_dreierringe_drei_schritte · GroStrukturKriterium.lean, Zeile 154](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/GroStrukturKriterium.lean#L154)
- [gro_sechserring_nicht_drei_schritte · GroStrukturKriterium.lean, Zeile 160](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/GroStrukturKriterium.lean#L160)
- [erreicht_struktur · GroStrukturKriterium.lean, Zeile 174](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/GroStrukturKriterium.lean#L174)
- [gro_sechserring_nicht_zwei_dreierringe · GroStrukturKriterium.lean, Zeile 208](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroTeckRaetsel/U04/GroStrukturKriterium.lean#L208)

## Wie die Matrix zu lesen ist

Die Grundgesamtheit sind die 25 Dateien des [Lean-Hauptlaufs](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52530423954) am oben verlinkten Quellstand. Die Axiomkontrolle enthält keine eigene theorem-Deklaration. Die Matrix enthält die anderen 24 Dateien mit 398 Zeilen. Die fünf example-Fälle sind getrennt. Der frühere Hauptlauf ist kein neuer Lauf auf dem korrigierten Kommentarstand.

Die Deklarationsköpfe wurden ab theorem bis zum Beweisbeginn mit vereinheitlichten Leerzeichen extrahiert. 230 verschiedene Kurznamen und 264 verschiedene Kopftexte sind Textzählungen. Insbesondere bezieht sich [GroRueckweg](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroWegsaetze.lean#L22) auf die Spiegelung mit Summe 10 und [GroRueckweg](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroMilmeinsyippi.lean#L21) auf die mit Summe 11. Ein gleich geschriebener Kopf kann also auf verschiedene Definitionen verweisen. Die vollständige Fundstelle ist der Schlüssel.

Die sieben Spalten enthalten 2.786 Einordnungen. Nur die oben ausdrücklich aufgeführten Verweise sind als Modellvergleich markiert. Alle übrigen Felder haben als Standardwert „kein direkter Anschluss“. Das bedeutet, dass hier keine konkrete Übertragung ausgewiesen wurde. Es ist kein Unmöglichkeitsbeweis und keine unabhängige Lean-Prüfung aller Kombinationen. Geprüft wurden Text, Modellgrenzen und ausgewählte Gegenfälle. Für eine stärkere Einstufung wären passende Objekte, gleiche Quantoren, alle Hypothesen und ein begründeter Übergang zur Zielaussage erforderlich.

### Wiederholung

Im gemeinsamen Ordner zuerst `python Pruefen.py` für die bisherigen Proben einschließlich STS, danach `python Satzprobe.py` für Matrix, U01 und R-04. Das zweite Skript prüft Form, Zählung und endliche Beispiele. Die fachliche Auswahl wird darin nicht automatisch hergeleitet.

```text
398 Zeilen, 2786 Statusfelder, 31 Modellverweise
230 Kurznamen, 264 verschiedene Kopftexte
U01: 126 von 216 Einzelkombinationen tragfähig. Alle Fragen: 6 von 27 Abbildungen.
Gegenbeispiele im angegebenen Modell bestanden.
```

GT-MAT-M07-S | GroTeck Hausmeisterservice · KiBi Spezial | Dennis C. Großer | Modellvergleiche und Gegenproben, keine neue Millennium-Lösung | 29.12.2026
