29.12.2026	GT-RAETSEL-NEUE-ANSCHLUESSE-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Vier weitere Rätselanschlüsse: Zwischenpaare, Restklassen, Primzahlkette, Addition

Dennis Christian Großer  
ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

Auftrag Dennis 23:51 MEZ: weitere Rätsel bearbeiten und einbinden. Grundlage: [Universalformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Universalformel.md), [Goldener-Blitz-Treffpunkt](Blitz-Treffpunkt.md), [Gesucht–Gegeben–Formel](Gesucht-Gegeben-Formel.md), [Acht/Ring](Acht-Ring-Drehung.md). Erst Definitionsbereich und Zielfrage, dann kleinste ausreichend nachgewiesene Berechnung. Klassische Mathematik, hier auf Dennis' Originalfragen bezogen; keine externe Neuheit behauptet.

## 1. R-04/U01/U03, Goldener Blitz: tatsächlicher Zusatzbedarf statt worst case

[Original 2421 und 2412](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroZwischenpaare-Millennium.md). Gegeben n geordnete Ziffern x_i∈[L,U]∩ℤ, exakte Nachbarsummen s_i=x_i+x_(i+1). Gesucht: Wie viele vollständige Urbilder hat die konkrete Anzeige? Nicht wie viele Ziffern lassen sich global darstellen.

Setze a=x₁, c₁=0, c_(i+1)=s_i−c_i. Dann x_i=(-1)^(i−1)a+c_i. Alle Werte bleiben genau dann im Bereich, wenn für ungerades i gilt L−c_i≤a≤U−c_i und für gerades i c_i−U≤a≤c_i−L. Schneide diese ganzzahligen Intervalle:
a_min=max(untere Grenzen), a_max=min(obere Grenzen).
Anzahl N=max(0,a_max−a_min+1). Bei N=0 gibt es kein Urbild, bei N=1 genau eines, sonst multiple. Bei festlängiger binärer Kennzeichnung genügen genau ceil(log₂ N) Zusatzbits für N≥1, indem a−a_min übertragen wird; unterhalb dieser Bitzahl widersprechen mehr Urbilder der Anzahl möglicher Codes. Die Wahl der tatsächlichen Zusatzinformation bleibt getrennt.

**Konkrete Originalfälle**:
- s=(6,6,3), Ziffern 1…9: 1≤a≤2. Ausschließlich 1512 und 2421. Ein Bit genügt. Ziffern 2…9: kein Urbild, denn 3<2+2.
- s=(6,5,3), Ziffern 1…9: 2≤a≤3. Ausschließlich 2412 und 3321. Ein Bit genügt.
- Konstante Nachbarsumme 11 im Bereich 2…9: 8 mögliche abwechselnde Folgen, unabhängig von der Länge n≥2; im schlechtesten Fall 3 feste Bits. Bei konkreter Anzeige oftmals weniger; vorheriger Bericht [Blitz-Treffpunkt](Blitz-Treffpunkt.md) hatte vierstellige Worst-Case-Bitgrenzen. Jetzt Direktformel für jede Länge ohne vollständige Enumerierung.

Für die **andere** Zielfrage Gesamtsumme: bei geradem n gilt Summe x_i=s₁+s₃+…+s_(n−1), kein Zusatzwert nötig. Bei ungeradem n gilt Summe x_i=a+s₂+s₄+…+s_(n−1); dort muss a (oder gleichwertige Information) bestimmbar sein, andernfalls verschiedene Summen. Die Aufgabe entscheidet also, wie viel Information behalten werden muss. Die ursprüngliche Rückgewinnung durch eine erste Ziffer war bekannt; Intervalldirektformel, konkrete 1-Bit-Urbildfälle und längenunabhängige Grenzen sind jetzt als Anschluss hergeleitet.

## 2. GroNeunRaetsel: wann sind zwei Restansichten vollständig?
[Original Neun-Rätsel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroNeunRaetsel.md). Nur arithmetische Teilfrage, ausdrücklich kein Vorschlag zur Chiffre, kein Sicherheitsnachweis.

Gegeben n∈ℤ, r=n mod26 (0…25); gesucht s=n mod9 (0…8). Schreibe n=r+26q. Da 26≡−1 mod9:
s≡r−q mod9.
Für festes r nimmt q mod9 alle neun Möglichkeiten an. Deshalb r allein unzureichend, mindestens neun unterscheidbare Zusatzwerte bzw. vier feste Bits für s nötig, und q mod9 ist hinreichend. Wenn beide Reste r,s gegeben sind, gilt q₀=(r−s) mod9 und n≡r+26q₀ mod234. Daher genau eine Klasse mod234, nicht eine absolut bestimmte Zahl ohne weitere Schranke. Test: r=17, s=4 ⇒ q₀=4 ⇒ 121 mod234, Kontrollreste 17 und 4. Alle 234 Restpaare kontrolliert bijektiv. Bekannter chinesischer Restsatz in direkter Form. Keine Freigabe, Änderung oder Sicherheitsbehauptung der zugehörigen Software.

## 3. R-07: Primzahlkette nach Index filtern statt große Zahlen ausrechnen
[Original R-07](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/R-07/README.md) und [ABC-Original](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/ABC-Vermutung.md).

Gegeben F₀=0,F₁=1,F_(n+2)=F_(n+1)+F_n; Dennis' nullbasierte Kette a_n=F_(n+3). Gesucht: Welche Stellen können schon ohne Berechnung des großen Werts als zusammengesetzt ausgeschlossen werden?
Die Additionsidentität F_(m+n)=F_mF_(n+1)+F_(m−1)F_n folgt für m≥1 durch Induktion über n (beide Seiten erfüllen die Fibonacci-Rekursion, Anfang n=0,1 stimmt). Für jedes d≥1 und k≥1 folgt induktiv F_d | F_(kd) unter Verwendung n=(k−1)d. Ist N>4 zusammengesetzt, hat N einen echten Teiler d≥3 (bei Zweierpotenzen d=4, sonst ungerader Primteiler; N=2p mit p≥3 ebenfalls). Dann 1<F_d<F_N und F_d | F_N, also F_N zusammengesetzt. Somit kann F_N für N≥3 nur prim sein, wenn N prim oder N=4. In Dennis' Kette: n+3 muss prim oder 4 sein. Das ist eine **notwendige, nicht hinreichende** Bedingung; F₁₉=4181=37·113 trotz Primindex 19 (Kettenposition n=16). Die Stellenformel erspart das Ausrechnen vieler klar ausgeschlossener Glieder, sagt weder unendlich viele Fibonacci-Primzahlen noch ABC voraus. 28 kleine Indexfälle 3…30 unabhängig geprüft, Generalität folgt aus der obigen Identität. Klassische Fibonacci-Teilbarkeit neu an Dennis' Frageregister angeschlossen.

## 4. R-01/U02: Erhaltung und Minimalität allein erzwingen keine Addition
[Original R-01](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/R-01/README.md) und [U02](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/U02/README.md).
Gegeben endliche Mengen und als Erhaltung Invarianz unter Bijektionen; bei Minimalität soll nur das tatsächlich kleinste Ergebnis gewählt werden. Gesucht: Erzwingen diese beiden Bedingungen allein die additive Zählung?
Nein, wenn nur die Rangordnung von Kosten bekannt ist. Definiere v(A)=|A|². Diese Größe bleibt unter Bijektionen erhalten, v(∅)=0 und v(Einermenge)=1. Sie wählt über jeder endlichen nichtleeren Kandidatenmenge genau dieselben Minimierer wie |A|, da Quadrieren auf nichtnegativen Zahlen streng monoton ist. Für zwei disjunkte Einermengen ist v(A∪B)=4, aber v(A)+v(B)=2. Gegenmodell: beide Bedingungen und Normierung genügen nicht zur Additivität.
Zusatzbedingung v(A∪{x})=v(A)+1 für x∉A beziehungsweise Additivität disjunkter Vereinigung erzwingt dagegen v(A)=|A| per Induktion. Falls „Erhaltung“ bereits additive Erhaltung bedeutet, ist diese Bedingung enthalten und Gegenmodell nicht anwendbar. Das präzisiert die fehlende Annahme aus R-01/U02; keine pauschale Widerlegung des Universalprinzips. 
Rechenkontrolle: Kosten 1,1,2,3 bzw. 1,1,4,9 haben identische zwei Minimierer; disjunkte Einermengen unterscheiden 2 und 4.

## Prüfung und Rückweg
[Rechenprogramm](Weitere-Raetselanschluesse.mjs) · [tatsächliche Ausgabe](Weitere-Raetselanschluesse-Ergebnisse.json). JS-Ausführung erfolgreich: fünf spezielle Nachbarsummenfälle, 234 Restklassenpaare, 28 Fibonacci-Indizes, additives Gegenmodell. Keine großflächige Rätselsuche; allgemeine Sätze durch die dargestellten algebraischen Herleitungen, keine neue Lean-Ausführung. Keine Anzahl neuer unabhängiger bahnbrechender Entdeckungen oder allgemeine Millennium-Lösung behauptet. Keine unabhängige fachliche Abnahme.

29.12.2026	GT-RAETSEL-NEUE-ANSCHLUESSE-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Vier mathematische Teilanschlüsse geprüft; öffentlich freigegebene Teillösung

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.
