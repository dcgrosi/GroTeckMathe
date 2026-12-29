29.12.2026	GT-BLITZ-TREFFPUNKT-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Goldener Blitz – Universalformel trifft Rätsel

Dennis Christian Großer  
ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

Originalpräzisierung Dennis um 23:23 MEZ: „die eine Seite zieht die andere an und man trifft sich“; die Universalformel und Rätsel sollen einander entgegenlaufen. Nicht die vorherige feste Zuordnung Aufgaben-ID → Adapter. Der folgende zusätzliche Versuch untersucht die mathematische Treffpunktregel. Der vorhandene produktive Modulbestand wird nicht veröffentlicht oder verändert.

## 1. Zwei Seiten, eine nachprüfbare Begegnung

- Vorwärts: aus dem vorhandenen Wissen H und möglichen Zusatzfunktionen F Kandidaten erzeugen. Grundlage: [Universalformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Universalformel.md) und [fünf Bedingungen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/README.md), insbesondere `GroFaserKriterium` und `GroZusatzcodeKriterium` in [GroEigeneRaetsel](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroEigeneRaetsel.lean).
- Rückwärts: aus der **gesuchten** Größe Q alle Paare x,y ermitteln, für die H(x)=H(y) aber Q(x)≠Q(y). Genau diese ursprünglichen Informationen muss ein Zusatzmerkmal unterscheiden.
- Treffpunkt: ein Kandidat F genügt genau dann, wenn er jedes dieser Paare trennt. Zulässige Kandidaten vollständig enumerieren; Kosten K = feste Zusatzbitzahl, alle Gleichstände erhalten. Keine Auswahl bei fehlender Voraussetzung. H, Q und verfügbare Merkmale müssen fachlich definiert werden; das Programm leitet sie nicht aus freiem Text ab.
- Prüffolge: Gegenprobe mit allen Originalzuständen, Rückweg auf dem Bild; Kostenuntergrenze `ceil(log2(maximale Zahl unterschiedlicher Q-Werte in einer H-Faser))` per Schubfachprinzip. Keine Aussage über minimale Rechenzeit, physikalische Anziehung oder allgemeine Beweissuche.

[Rechenprogramm](blitz-treffpunkt.mjs) · [tatsächliche JSON-Ausgabe](Blitz-Treffpunkt-Ergebnisse.json). Ausführung in einer JS-Laufzeit mit Assertions bestanden. Lokal begrenzte, exakt ganzzahlige Rechnungen; keine neue Lean-Kompilierung. Das Programm ist reproduzierbar mit `node blitz-treffpunkt.mjs`.

## 2. Neu konkret ermittelter Anschluss HH – ein Bit reicht

[72er-Umlauf HH](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/72er-Umlauf-HH.md): n ab 1, k=ceil(n/2), b=1 für ungerade, 2 für gerade. D(x)=1+((x−1) mod 9) mit nichtnegativem Rest. H(n)=(D(k+b),D(b−k),D(a_n−1)), a_1=2, a_2=3, a_{n+2}=a_{n+1}+a_n. Gesucht Q(n)=n für n=1…72. Vorhandene Anzeige: 63 verschiedene Werte, 9 zweielementige Fasern. Genau neun Trennverpflichtungen: 1/19, 7/61, 10/46, 13/31, 22/58, 25/43, 34/70, 37/55, 49/67.

Vorwärts zunächst normale Zusatzmerkmale (Parität, mod3, Nachbarschatten, rechter Schatten). Dann sämtliche 512 binären Funktionen auf {1,…,9} des vorherigen bzw. des folgenden reduzierten linken Schattens geprüft. Pro Richtung ergeben sich 64 zulässige Funktionen. Ihr gemeinsamer Trennungsgraph enthält die Kanten 5–9, 9–7, 7–2; die übrigen fünf Ziffern sind für die neun Kollisionspaare ohne Zwang. Daher genau zwei Seitenbelegungen dieses zusammenhängenden Pfads und 2^5 freie Zuweisungen = 64. Kleinste Eins-Mengen: {5,7} und {2,9}. Ein konkreter Weg:

```
Zusatzbit = 1, wenn der vorherige ODER (als getrennte Alternative) der folgende
linke reduzierte Schatten zu {5,7} gehört; sonst 0.
```

Wichtig: vorheriger und folgender Schatten sind getrennte gleichwertige Optionen, **kein logisches Oder beider Werte**. Je Option ergeben H und Bit 72/72 unterscheidbare Anzeigen. Null zusätzliche Bits reichen nicht, da neun Kollisionen vorliegen. Ein Bit ist deshalb informationsminimal für relative Position innerhalb des festgelegten Umlaufs. Der Schattenwert muss verfügbar sein; kein Nachweis minimaler Beschaffungskosten oder einer absoluten Position ohne Umlaufangabe.
Bei n=1 ist der vorherige Schatten zyklisch n=72. Der folgende Schatten bei n=72 ist n=73; die 24er-Restperiode macht diese zyklische Darstellung korrekt.

Zusätzliche Modellprobe: dieselbe 72er-Anzeige periodisch wiederholt, bevor die Lage des 72er-Umlaufs zusätzlich angegeben wird: bei 216 Positionen maximale Faser 6, 3 Bit notwendig und ausreichend; bei 648 maximale Faser 18, 5 Bit. Konstruktion (ein HH-Bit, Umlaufindex); 216/216 bzw. 648/648. Das ist nicht die Behauptung, dieselbe Anzeige sei eine neue minimale Fibonacci-Bahnperiode.

## 3. Weitere Treffpunkte derselben Regel, nicht unabhängige Entdeckungen

- **[Goldener Blitz Zwischenpaare](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroZwischenpaare-Millennium.md), R-04/U01/U03:** H=(a+b,b+c,c+d), Q=(a,b,c,d). Gegenprobe für Ziffern 2…9: 4096 Eingaben, 1695 Anzeigen, maximale Faser 8; mindestens 3 Bit, erste oder letzte Ziffer genügt. Ziffern 1…9: 6561 Eingaben, 2465 Anzeigen, maximale Faser 9; mindestens 4 feste Bits. Die erste Ziffer als Rückweg war bereits bekannt; die minimale Bitzahl folgt aus der Alternativfaser (x,11−x,x,11−x) bzw. (x,10−x,x,10−x). Neue Zielfragen: Gesamtsumme a+b+c+d=s1+s3 und äußere Summe a+d=s1+s3−s2 benötigen **kein Zusatzbit**. Für beide Formeln reicht algebraische Substitution; alle Fälle gegengeprüft.
- **R-04/U01/U03 – Summe und Produkt:** H=(a+b,ab), Q=(a,b) für a,b∈0…20. 441 Paare, 231 Anzeigen, 210 Kollisionspaare. Eine Orientierung a≥b genügt; die Gleichungswurzeln sind (s±√(s²−4p))/2, das Vorzeichen der gerichteten Differenz entscheidet die Reihenfolge. Dieser bekannte algebraische Zusammenhang gilt für reelle Paare bei nichtnegativer Diskriminante; ganzzahliger Ursprung benötigt eine quadratische Diskriminante und passende Parität. Die Probe belegt nur den angegebenen endlichen Bereich.
- **Mandelbrot, Rückweg eines Schrittes:** H(x)=x²+1, Q=x; 201 ganzzahlige x von −100 bis 100, 101 Anzeigen, 100 Kollisionspaare. Ein Vorzeichenbit genügt, Parität nicht. Die Rückrechnung allgemeiner y=x²+c (reelle x, c bekannt) braucht Wurzelwahl, wenn y−c>0. Das ist ausschließlich ein Schritt, keine allgemeine Entscheidung zur Mandelbrotmenge. 
- Die gemeinsamen Treffer sind Varianten des vorhandenen Hinreichendkeits-/Faserkriteriums, keine neuen fundamentalen Entdeckungen.

## 4. Originalkarten von der anderen Seite gelesen

Alle 27 Einträge aus [Aufgaben.csv](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Aufgaben.csv) gelesen, fachlich eingeordnet. Die Auswahl im Rechenprogramm erfolgt nach H/Q und nicht nach Karten-ID. Folgende Übersicht ist redaktionelle Gegenüberstellung von Nachweis und Bedarf, keine automatische Beweisbewertung.

| Karten | Was zieht zur Universalformel | Grenze |
|---|---|---|
| R-04, U01, U03 | Erhaltung, eindeutige Rückgewinnung; HH-Einbit und Zusatzalphabet konkret neu geprüft | weitere Anwendungsformen gesondert untersuchen |
| Schattenketten-Positionsformel, GroNeunRaetsel | Zielabhängige Informationserhaltung und Kollisionen | HH ist eigener Anschluss, keine Gleichsetzung aller Schattenmodelle |
| R-01, U02 | endliche disjunkte Addition, Schnittkorrektur | Erhaltung allein erzwingt Addition nicht |
| R-03 | ganzzahlige Spiegelmitte | allgemeine Lernregel nicht gefolgert |
| R-05 | endlicher zulässiger Weg und Minimum | bekannte exakte Kostenlösung im Acht-Positionen-Modell; weitere Modelle separat |
| U04 | Relationserhaltung/Isomorphie | Gleichheit fachlicher Bedeutung nicht bewiesen |
| R-07, ABC, Primzahlzwillinge | ggT-Invarianz, bekannte Mittenteilbarkeit | kein ABC-Beweis oder Unendlichkeitsnachweis |
| GroSudoku, M01 | Kandidaten-Schnitt und endliche Eindeutigkeit | ein konkretes Sudoku gelöst; P vs NP bleibt offen |
| GroNeunerachse, R-06 | Ringphase und Spiegelung | einzelne Koordinaten-/Lagebedingungen für räumliche Form und Lernwirkung fehlen |
| R-02 | Fibonacci- und Quotientenbezug | regelmäßige geometrische Anordnung und Winkelannahmen unabhängig erforderlich |
| R-08 | eindeutige Definitionen | keine fehlenden Positionen erfinden |
| Collatz-Vermutung, Goldbach-Vermutung | endliche Such- und Wiederholungswege | kein allgemeiner Satz daraus |
| M02, M03, M04, M05, M06 | mögliche Formübersetzungen und Teilmodelle | konkrete fachliche Beweisbrücke fehlt |
| M-K01 | extern gelöster Kontrollfall | kein eigener Poincaré-Beweis |

Die übrigen 351 Fachpaarfragen bleiben getrennte fachliche Aufgaben. Keine Behauptung, dass irgendeines der sechs offenen Millennium-Probleme gelöst wurde.

29.12.2026	GT-BLITZ-TREFFPUNKT-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Endliche Gegenprobe bestanden, HH-Einbit nachgewiesen; öffentlich freigegebene Teillösung

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.
