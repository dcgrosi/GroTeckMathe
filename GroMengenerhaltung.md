28.12.2026	GroMengenerhaltung: begrenzte Teilantwort zu R-01 und U02	Sunny, Übernahme Vibe	GroTeckMathe	GT-MAT-RAETSEL-OFFEN-01

# GroMengenerhaltung: bedingter Sonderfall, offene Kernfrage

**Forschungsimpuls:** Dennis C. Großer. **Entwurf:** Sunny, 28.12.2026. **Freigabe:** Dennis hat am 28.12.2026 Option 1 und die begrenzte Teilantwort zur Repo-Übernahme freigegeben. **Übernahme:** Vibe legt den Stand als eigenen PR-Entwurf an. R-01, U02 und UP-O-09 werden nicht als gelöst bezeichnet.

## Originalfragen

- **R-01:** „Lässt sich Addition aus U-B-U und Erhaltung ableiten?“
- **U02:** „Welche Erhaltungsbedingungen der Addition lassen sich tatsächlich aus dem Minimalprinzip ableiten?“

## Begrenzte Teilantwort

Von Sunny formulierter und von Dennis freigegebener Text:

> Unter den Zusatzbedingungen „endlich“, „ohne gemeinsame Elemente“ und „jedes Element nur einmal gezählt“ ist die Anzahl der zusammengelegten Stücke die Summe der beiden Anzahlen. Das ist der disjunkte Sonderfall von UP-P-005 und als Modellstück formal geprüft. Dieselbe Voraussetzung trägt aber auch eine andere Bewertung, „Anzahl zum Quadrat“, und die addiert sich nicht. Deshalb folgt aus der bloßen Erhaltung der Elemente noch nicht, dass die passende Bewertung die Addition sein muss. R-01 und U02 sind damit als begrenzte Teilantwort beschreibbar, nicht als Lösung.

## Was die neue Lean-Datei zeigt

[GroMengenerhaltung.lean](GroMengenerhaltung.lean) arbeitet ohne Import und nur mit dem Lean-4-Kern. Eine endliche Menge wird hier als Liste ohne Doppelten dargestellt. GroDisjunkt verlangt, dass kein Element der ersten Liste in der zweiten vorkommt. Das ist nicht die Mathlib-Fassung über Finset.

Enthalten sind fünf theorem-Deklarationen:

- **gro_mengenerhaltung_laenge:** Die Länge der Aneinanderreihung zweier Listen ist immer die Summe ihrer Längen.
- **gro_ohne_doppel_append:** Unter den genannten Bedingungen bleibt die Aneinanderreihung ohne Doppelten. Das ist der Hilfssatz.
- **gro_mengenerhaltung_disjunkt:** Der disjunkte Sonderfall verbindet Ohne-Doppel und Längengleichung.
- **gro_mengenerhaltung_symm:** Die Gesamtlänge bleibt beim Vertauschen der Listen gleich.
- **gro_gegenmodell_quadrat:** Für [1] und [2] gilt die Nichtadditivität der Größe „Länge zum Quadrat“ als konkretes Rechenbeispiel.

Die allgemeine Vereinigungsformel mit Schnitt ist in dieser Datei nicht bewiesen. Ebenfalls nicht bewiesen sind die Ableitung der Addition aus U-B-U und dem Minimalprinzip sowie UP-O-09.

**Präzisierung durch Vibe:** Das Quadrat-Gegenmodell ist ein konkretes Rechenbeispiel. Es ist kein allgemeiner formaler Unabhängigkeitssatz gegenüber jeder möglichen Fassung von U-B-U.

## Herkunft und Prüfung

Die frühere Lean-Web-Fassung benutzt Mathlib und Finset.card_union_of_disjoint. Ihre Belege bleiben getrennt in Dennis' Drive-Bestand. Die neue Datei ist die freigegebene Alternative im Listenmodell und ersetzt diese Belege nicht.

Sunny dokumentiert für die schlanke Fassung einen lokalen Lauf mit Lean 4.37.1, Exit 0 und fünf Axiomabfragen ohne sorryAx. Vibe übernimmt die Textfassung aus dem Drive-Zettel. Eine Byte-Gleichheit mit Sunnys lokaler Datei wird nicht behauptet, weil die SHA-256 der extrahierten Textfassung von Sunnys dokumentierter Prüfsumme abweicht. Der aktuelle maschinelle Prüfstand wird im zugehörigen Pull Request geführt.

Im übernommenen Quelltext stehen fünf theorem-Deklarationen und fünf #print-axioms-Abfragen. Es gibt keinen Import, kein admit und keine eigene axiom-Deklaration. Das Wort „sorry“ kommt nur im Kommentar „Kein sorry.“ vor.

## Ausdrücklich offen

- **R-01 und U02 als Ganzes:** Die abgeleitete Addition aus U-B-U und Minimalprinzip ist nicht bewiesen.
- **UP-O-09:** Die Ableitung der Erhaltungsbedingung selbst bleibt offen.
- **Allgemeine Vereinigungsformel:** Der Schnittterm ist in der neuen Lean-Datei nicht formalisiert.

Rückwege: [Rätselregister](Millennium/GroRaetselregister.md) · [GroRaetselVerbund](GroRaetselVerbund.md) · [Universalformel](GroUniversalformel.lean) · [Modulbauplan](GroModulbauplan.lean) · [Nachprüfen](Nachpruefen.md) · [Haupteingang](README.md).

28.12.2026	Begrenzte Teilantwort dokumentiert; R-01/U02 als Ganzes und UP-O-09 offen	Vibe	GroTeckMathe	GT-MAT-RAETSEL-OFFEN-01


## Übernahmenachtrag 28.12.2026

Die frühere Formulierung, Vibe lege einen PR-Entwurf an, ist jetzt historischer Originaltext. [PR #64](https://github.com/dcgrosi/GroTeckMathe/pull/64) wurde am 28.12.2026 gemergt. Der Merge-Commit ist [`497fc9b`](https://github.com/dcgrosi/GroTeckMathe/commit/497fc9b0a5382824ae50cd23377c6db5ee162e46).

Freigegeben und übernommen sind die Mathlib-freie Listenfassung und die begrenzte Teilantwort zu R-01/U02. Nicht freigegeben als gelöst sind R-01 und U02 als Ganzes sowie UP-O-09. Die allgemeine Vereinigungsformel mit Schnittterm bleibt ebenfalls offen.

Die vorbereitete Rätselablage verweist auf diesen kanonischen Stand: [R-01](GroTeckRaetsel/R-01/README.md) und [U02](GroTeckRaetsel/U02/README.md).

28.12.2026	PR #64 gemergt; begrenzte Teilantwort, Kernfragen offen	Vibe	GroTeckMathe	GT-MAT-RAETSEL-OFFEN-01
