# Die Neunerachse und die Ringverbindung

**Wurzel:** Dennis C. Großer · Nachtrag vom 14. Dezember 2026, aufgenommen ins Repository am 26. Dezember 2026 · **Dokumentation, kein Beweis.** Zwischenschritt, noch nicht der Goldene Blitz. Kein Eingriff in die Originale.

## [B] Dennis' Überlegungen

- Fünf versuchsweise als Bezugsmitte der Spiegelung; keine Festlegung einer absoluten Null.
- Die beiden gegenüberliegenden Neunen könnten Drehpunkte zum Ebenenwechsel sein (9 = 3 × 3, 9 + 9 = 18).
- An einer Neun ein gleiches Ringsystem andocken, versuchsweise um 90 Grad drehen, an der jeweils weiteren Neun fortsetzen; Rückkehr zur gegenüberliegenden Neun untersuchen. Andere Drehwinkel bleiben möglich.
- Die Neunen zusätzlich diagonal durch die Mitte verbinden. Dies ist ein Zwischenschritt, noch nicht der Goldene Blitz.

## [P] Rechen- und Geometrieprüfung

Vorhandener 24er-Ring: 2, 3, 5, 8, 4, 3, 7, 1, 8, 9, 8, 8, 7, 6, 4, 1, 5, 6, 2, 8, 1, 9, 1, 1.

Position 10 und 22 sind die beiden Neunen; Abstand in der Positionsfolge 12 von 24. Elf Gegenüberpaare summieren sich zu 9, das Paar 9/9 zu 18.

Bei gleichmäßigem Kreis und gleicher Radiuslänge liegen die Neunen diametral gegenüber; die Gerade zwischen ihnen verläuft durch die Kreismitte. In der bisherigen Versuchsdarstellung ist diese mit 5 bezeichnet. Die Verbindung 9 – 5 – 9 ist eine geometrische Bezugslinie, keine neue Rechenoperation. Die 5 in der Mitte ist eine zusätzliche Bezugsmarkierung und ersetzt nicht die ursprünglichen Ringpositionen.

## [M/OFFEN] Weitere Prüfung

Eine Drehung um jeweils 90 Grad ergibt nach vier gleichgerichteten Drehungen um dieselbe feste Achse eine volle Orientierung (360 Grad). Das allein garantiert keine räumliche Schließung einer Kette an Andockpunkten; dafür sind Drehachse, Lage und Übergangsvorschrift zu bestimmen. Die vorherige Vier-Ring-Zeichnung war eine schematische Anordnung, kein allgemeiner Nachweis. Die Neunerachse ist als möglicher Dreh-/Verbindungsbezug zu untersuchen, nicht als festgelegte Funktion. Keine fertige Blitzstruktur behauptet.

## Rückweg

GroTeck-Ringentfaltung-Lernschleifen-2026-12-11.md; GroTeck_Zahlenbeziehungsnetz_2026-12-14.html; aktuelles Gespräch.


## Öffentlicher Forschungsrückweg · 30.12.2026
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial. [Bereits freigegebene mathematische Teillösungen](../Forschungsverbund/Teilloesungen/README.md), insbesondere [Fünfer-Doppelspiegel](../Forschungsverbund/Teilloesungen/Fuenfer-Doppelspiegel-Raetselabgleich.md), [Acht/Ring](../Forschungsverbund/Teilloesungen/Acht-Ring-Drehung.md) und [Schattenketten](../GroKettenSchatten.lean). [Öffentlicher Basisbericht und zwei Prüfrunden](https://doi.org/10.5281/zenodo.25772695). Die konkrete mathematische Modellprüfung ist von geometrischer Achsenschließung und unendlicher Originalkette zu unterscheiden; kein neuer Achsenbeweis behauptet.


## GT-NEUNERACHSE-HEBUNG-0101 · 01.01.2027 · schriftlicher Beweis
**Gesucht:** Nullrestpositionen in den primitiven Fibonacci-Umläufen modulo 3^k. **Gegeben:** T(a,b)=(b,a+b), m=3^k, k≥1; primitiv heißt nicht beide Koordinaten durch 3 teilbar.

Setze M=((0,1),(1,1)), L=8·3^(k−1), H=L/2. Aus M^4≡−I (mod 3) folgt durch Kubieren von −I+mC induktiv M^H≡−I (mod m). Die Grundperiode und Hebung M^L≡I+mB (mod 3m) mit B≡((1,1),(1,2)) (mod 3) sind in der [allgemeinen Ringverteilung](../Forschungsverbund/Sunny-Allgemeine-Ringverteilung.md) beschrieben. Modulo 3 hat der primitive Achterumlauf zwei Nullreste in der ersten Koordinate. Jeder Eltern-Nullrest a≡0 (mod m), b≠0 (mod 3) besitzt genau eine Nullstelle unter den drei Kindphasen a+d·m·(a+b) (mod 3m), d=0,1,2; denn a+b ist modulo 3 invertierbar. Nichtnullreste des Elternrings können keine Nullstelle ergeben. Somit hat jeder primitive Umlauf genau zwei Nullreste, im Abstand H.

Für Start (2,3) und Position n ab 1 gilt a_n=F_(n+2), daher liegen die Nullreste bei n=H−2 und n=L−2 (klassische Fibonacci-Teilbarkeitsordnung; alternativ induktiv aus der eindeutigen Nullresthebung und M^H=−I modulo m). Beispiele: 24er 10/22; 72er 34/70; 216er 106/214; 648er 322/646. Vorgänger und Nachfolger sind m−1 und 1 in einer der beiden Reihenfolgen.

**Gegenprobe:** 179/179 vollständige nichttriviale Zyklen modulo 3,9,27,81,243 geprüft (66.424 nichtnull Zustände, primitive und reduzierte); 10 feste Startumläufe zusätzlich. Schriftlicher mathematischer Nachweis, neue Lean-Abnahme dieses speziellen Satzes offen. Nullrest ist nur bei m=9 die dargestellte Neun; keine Behauptung über physische Kugeln, Lernwirkung oder die unendliche Originalfolge. Bekannte Fibonacci-/Restklassenarithmetik, keine Neuheitsbehauptung.

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · mathematische Herleitung und Gegenprobe mit Navi (KI). Original oben erhalten. [Phasenrückweg in Lean](../GroDreierPhasenrueckweg.lean) · [Rätselregister](GroRaetselregister.md).
