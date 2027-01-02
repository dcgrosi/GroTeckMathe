# Veröffentlichungen – bewiesene mathematische Ergebnisse

GT-MAT-VEROEFFENTLICHUNGEN-0101 · 01.01.2027 · Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“

Hier stehen die **mathematischen Fachnamen zuerst**, die Gro-Namen und Originalkarten daneben. Nur begrenzte, nachgewiesene Aussagen und konkret gelöste Aufgaben kommen in diese Abteilung. Forschungsimpulse von Dennis, Ausarbeitung und Formalisierung mit KI-Unterstützung; bekannte Mathematik und fremde Quellen bleiben zugerechnet. Ein eigener Beweis eines bekannten Satzes ist nicht automatisch eine neue Entdeckung.

## A · Formal geprüfte Aussagen im angegebenen Modell

| Mathematischer Fachname | Gro-Name / Karte | Ergebnis und Beleg |
|---|---|---|
| Kardinalität disjunkter endlicher Mengen und Inklusions-Exklusions-Prinzip | GroMengenerhaltung / [R-01](../../GroTeckRaetsel/R-01/README.md) | [Lean](../../GroMengenerhaltung.lean); Mengenanzahl unter angegebenen Voraussetzungen |
| Axiomatische Charakterisierung der Addition auf ℕ und Gegenmodell | [R-01/U02](../../GroTeckRaetsel/U02/README.md) | [GroAdditionsMinimum](../../GroAdditionsMinimum.lean), [Gegenmodell](../../GroR01Gegenmodell.lean); Einerschritt und lokale Gruppierung als Zusatzannahmen |
| Intervallspiegelung als Involution und ihr Fixpunkt | [GroZwischenSpiegel/R-03](../../GroTeckRaetsel/R-03/README.md) | [Lean](../../GroRaetselAbnahme.lean); x↦a+b−x, ganzzahliger Mittelpunkt bei gerader Summe |
| Injektivität und linke Inverse auf dem Bild | [GroRueckweg/R-04](../../GroTeckRaetsel/R-04/README.md) | [Lean](../../GroModulkette.lean); Rückweg existiert, nicht zwingend effizient |
| Faserkriterium für Faktorisierung, Urbildunterscheidung und Informationsverlust | GroModulkette / [U01](../../GroTeckRaetsel/U01/README.md), [U03](../../GroTeckRaetsel/U03/README.md) | [Lean](../../GroModulkette.lean); gleiche Darstellungen müssen gleiche Zielantwort besitzen |
| Kürzester Weg im endlichen gewichteten Permutationsmodell | [R-05](../../GroTeckRaetsel/R-05/README.md) | [Lean](../../GroSpiegelungsTeilbeweise.lean); 24 Spiegel, 3 fixpunktfrei, konkretes STS-Minimum |
| Isomorphie relationaler Strukturen und Erreichbarkeit | [GroStrukturKriterium/U04](../../GroTeckRaetsel/U04/README.md) | [Lean-Quelltext](../../GroTeckRaetsel/U04/GroStrukturKriterium.lean); Sechserring ≠ zwei getrennte Dreierringe; fachliche Bedeutung separat |
| Fibonacci-Rekursion, Matrixperiode und Dreierphasenhebung | [Schattenketten-Positionsformel](../../Millennium/Schattenketten-Positionsformel.md) | [24er-Paarmodell](../../GroPaarmodell.lean), [Phasenhebung](../../GroDreierPhasenrueckweg.lean), [Kindringindex](../../GroKindringIndex.lean); endliche Restbahnen |
| Kollisionsfreie Positionskodierung mittels eines Zusatzbits | [GT-MAT-INFO-0101/R-04](../../GroTeckRaetsel/R-04/README.md) | [PR #95](https://github.com/dcgrosi/GroTeckMathe/pull/95), [grüner Prüflauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/53064960095); fünf Aussagen mit native_decide auf Prüfcommit, PR beim Eintrag offen; Position modulo 72 |
| Minimum eines Spannbaums unter drei vorgegebenen Seitenpaaren und Diagonalentnahme | [GT-ATG-01/02/R-05](../../GroTeckRaetsel/R-05/README.md) | [10 Lean-Aussagen am öffentlichen Prüfcommit](https://github.com/dcgrosi/GroTeckMathe/blob/d013fb841751adc899fd0a31eb7cc1d7fa2c43a1/Forschungsverbund/GT-ATG-Abschlussbericht.md); H≤L≤4H/3 und Matrixaussagen, kein allgemeiner ATG-Beweis |
| Restklassenlemma zu Primzahlzwillingen | [GroZwillinge](../../Millennium/Primzahlzwillinge.md) | [Lean](../../GroZwillinge.lean); p>3⇒6 teilt p+1, Unendlichkeit offen |
| Lokaler Abstieg und Anstieg der Collatz-Abbildung | [GroCollatz](../../Millennium/Collatz-Vermutung.md) | [Fach- und Prüfbericht](../Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md); Restklassen 4k+1 und 4k+3, keine allgemeine Konvergenz |
| Binomische Identität und ggT-Invarianz | [R-07](../../GroTeckRaetsel/R-07/README.md) | [Fachbericht](../Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md), [Lean](../../GroWeitereRaetsel.lean); (a+b)²−(b−a)²=4ab, keine ABC-Lösung |
| Zentrierte affine Rekursion, Cassini-artige Identität und Punktspiegelung | [GroSpiegelmitten/R-03](../../GroTeckRaetsel/R-03/README.md), [R-06](../../GroTeckRaetsel/R-06/README.md) | [8 formal geprüfte Deklarationen](../Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md); definierte Folge und ℤ³, keine Lernwirkung |

## B · Schriftlich bewiesen, neue spezielle Lean-Abnahme offen

| Mathematischer Fachname | Gro-Name / Karte | Geltungsbereich |
|---|---|---|
| Chinesischer Restsatz und minimale zusätzliche Binärkodierung | [GroNeunRaetsel](../../Millennium/GroNeunRaetsel.md) | Restpaar mod 26/mod 9 ↔ Klasse mod 234; vier Zusatzbits bei festem mod-26-Rest; keine Kryptografiesicherheit |
| Antipodale Nullrestpositionen in primitiven Fibonacci-Zyklen modulo 3^k | [GroNeunerachse](../../Millennium/GroNeunerachse.md) | Zwei Nullreste je primitiver Bahn, Abstand halbe Periode; 179 Zyklen geprüft, keine räumliche Schließung |
| Primitiver ganzzahliger Nullraumvektor und L1-Minimum für zwei lineare Bilanzbedingungen | [GT-BSD-MINIMUM-0101-A](../../GroTeckRaetsel/M05/README.md) | Drei Werte p<q<r, einzigartige minimale primitive Bilanz; kein Beweis der Birch-und-Swinnerton-Dyer-Vermutung |
| Fibonacci-Mittelelemente und nichtbenachbarte Fibonacci-Zerlegung | [GroMitten-Brücke](../Teilloesungen/Mitten-Bruecke.md) | Festgelegte Teilfolge 4,17,72,305,…, Rekursion vierfacher Nachfolger plus Vorgänger; konkretes Muster und Gegenprobe |

## C · Konkrete gelöste Rechenaufgabe (kein allgemeiner Satz)

**Sudoku – endliches Erfüllbarkeitsproblem:** [GroSudoku](../../Millennium/GroSudoku.md). Die konkrete 9×9-Belegung ist eindeutig und überprüft; dies entscheidet P versus NP nicht.

## Rückweg

Die Gruppen sind keine Anzahl unabhängiger Entdeckungen. Offene Millennium-Aufgaben und andere offene Vermutungen werden **nicht** als eigene Lösungen veröffentlicht. Poincaré ist ein Fremdergebnis (Grigori Perelman) und bleibt Kontrollfall. Modellrechnungen, Entwürfe und offene Suchfragen stehen im [vollständigen Fachnamen-Katalog](../Teilloesungen/Fachnamen/README.md).

[Öffentliches Rätselregister](../../GroTeckRaetsel/Raetselregister.md) · [bereits veröffentlichte Teillösungen](../Teilloesungen/README.md) · [27 Mathekarten – Gesamtzusammenführung](../Universalformel-Gesamtzusammenfuehrung-27-Mathekarten-2027-01-01.md) · [Forschungsregister](../../Forschungsregister.md) · [ORCID](https://orcid.org/0009-0001-0727-9505).

GT-MAT-VEROEFFENTLICHUNGEN-0101 · Verzeichnis freigegebener, abgegrenzter Resultate; keine privaten Originalquellen, kein neuer CI-Lauf, keine Behauptung unabhängiger fachlicher Begutachtung.


## GT-SUDOKU-DREIER-0101 · 01.01.2027
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · Forschungsimpuls Dennis, Prüfkomposition Navi (KI). 100 neue synthetische Testgitter: 60 eindeutig (Original 47/60, erweiterte Testfassung 60/60), 20 mehrdeutig offen, 20 unlösbar erkannt; 4.860/4.860 Lösungswerte unabhängig abgeglichen. Der historische 49/49-Nachtrag bleibt erhalten; Überschneidungsfreiheit nicht belegt. Kein neuer Lean-Beweis, keine allgemeine P=NP-Aussage. [Bericht, Rohdaten und Prüfcode](../Teilloesungen/Sudoku-Dreier-Gegenprobe-0101.md).


## GT-MAT-SATZBESTAND-0101
[883er-Bestand, Gegenprobe und 15 neue Lean-Deklarationen](Satzbestand-0101.md) · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).


## GT-MAT-PUB-0201 · 02.01.2027
[GT-MAT-PUB-0201, Quellen und Prüfprotokolle](Lean-Quellen-0201/README.md) · 84 einzeln geprüfte Deklarationen, darunter 23 Korrekturfassungen; zwei weitere Mathlib-Quellen-Aussagen separat öffentlich. [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Historische Originale erhalten.


## GT-MAT-120-0201 · 02.01.2027
[Zentraler GitHub-Zugriff: 120 weitere geprüfte Deklarationen](Referenzquellen-0201/README.md) – 9 Originalquellen, alle Satznamen und bytegleiche Lesekopien mit Herkunft/Prüfstatus; kein neues Ergebnis oder zweiter Fachbestand. ORCID 0009-0001-0727-9505 · KI-Unterstützung ausgewiesen.
