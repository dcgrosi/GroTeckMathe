# GT-MAT-NACHTRAG-0201-1233 – acht mathematische Rechenanschlüsse

02.01.2027 · Dennis Christian Großer ([ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)) · GroTeck KiBi Spezial. Forschungsimpuls Dennis; mathematische Ausarbeitung und Rechengegenproben mit Navi (ChatGPT). Öffentliche Freigabe durch Dennis am 02.01.2027. Bekannte mathematische Beziehungen, Modellresultate und bislang offene Fragen sind getrennt. Keine neue Lean-Abnahme, keine unabhängige Begutachtung, kein neuer DOI, kein allgemeiner Millennium-Beweis. Keine privaten Quellen oder Betriebsdaten übernommen.

## 1. Vorhandene öffentliche Grundlage

C=F(A,B), Auswahl über zulässige Kandidaten mit fünf Bedingungen. GroAdditionsMinimum.lean (Einerschritt und lokale Gruppierung notwendig und hinreichend), GroFibonacciZweiDrei.lean (Nachfolger/Vorgänger), GroSinn.lean und GroUniversalSelbstpruefung.lean (Sinn vor Minimum, gleichwertige Minima) liegen bereits vor. Die folgenden Resultate setzen diese Modelle voraus; klassische mathematische Methoden sind keine Erstentdeckungen.

## 2. R-01/U02/U03, Mengen

|A∪B|=|A|+|B|−|A∩B|. Bei allein bekannten Größen a,b und hinreichend großem Universum sind min(a,b)+1 verschiedene Schnittgrößen möglich und nötig zur eindeutigen Vereinigungsanzahl. 65.536 Mengenpaare und 81 Größenkombinationen numerisch geprüft. Unterschied zwischen Erhaltung der Originale und Erhaltung im Ergebnis beachten.

## 3. R-02, Spiegel

Im vorhandenen Modell φ²=φ+1, R(x,y)=(y,φy−x), Q=x²−φxy+y²; S(x,y)=(y,x). A=RS=(x,φx−y), B=SR=(φy−x,y). Beide Involutionen, Q-erhaltend. AB=R²; R⁵=−I, R¹⁰=I; in Q-orthonormalen Koordinaten Achsenabstand 36°, Drehung 72°, Ordnung fünf; BA ist invers. 4.802 exakte Q-Prüfungen in Z[φ]. Bekannte Originale und PR #97 erhalten; kein Nachweis modellfreier Eindeutigkeit.

## 4. R-04/R-05/U03

Historische Querkette W=(8,2,8,3,2,2,5,3,5,2,2,3) mit q(a(2n)+a(n)·a(n+1)). Ein Wert ergibt 4 verschiedene Anzeigen, Zweiwertfenster 11 (Doppelung nur 2,2), Dreiwertfenster 12. Auf Hauptring 24 liegen dieselben Tripletts jeweils 12 Schritte auseinander, daher genau ein frei wählbares Zusatzbit für vollständige 24er-Phase. Alle 24 Positionen geprüft.

## 5. U04/Fachpaarregister Nr. 4 (Informatik–Chemie)

Die gemeinsame diskrete Modelloperation T(a,b)=(a−1,b+1), a>0, erhält a+b und ist auf dem Bild durch (a'+1,b'−1) invertierbar. Vier bedingte Lesarten: Teilchentransfer zwischen Behältern, Einteilchen-Formwechsel, Zustandswechsel ohne Zellteilung/Tod, Warteschlangentransfer. 105 Zustände, 91 Übergänge, 0 Abweichungen. Keine empirische Gleichsetzung realer Systeme.

## 6. F12/F26/F33

Für lineare Abbildung in endlichdimensionalen Zielraum ist die minimale Anzahl zusätzlicher frei wählbarer unabhängiger Richtungen dim(Ziel)−Rang; jede erhöht den Rang höchstens um eins, eine Komplementbasis erreicht die Schranke. 512 binäre 3×3-Matrizen, je 128 Ergänzungsmengen, 65.536 Auswahlen, 0 Abweichungen. Hodge: abstraktes Rangdefizit, kein Nachweis einer algebraischen Darstellung; BSD: geeignete Vergleichsstruktur nicht durch abstrakte Gleichheit gegeben. Hodge-Produktmodell: für Dimensionen m_i zählt der Koeffizient [t^k]∏(1+t+…+t^{m_i}) die Monomindizes mit Summe k. Komplement i↦m−i beweist Gradspiegelung. Für (2,3,4) ergibt sich 1,3,6,9,11,11,9,6,3,1. 1.554 Dimensionskombinationen mit 1–4 Faktoren m_i=0…5, 204.204 Indexkombinationen, 16.329 Koeffizienten-/Spiegelprüfungen, 0 Fehler. Geometrische Basis im bekannten Produktmodell vorausgesetzt.

## 7. M-K01 Kontrollfall F13/F18/F33

A₅ hat 60 Elemente; sämtliche 3.600 Kommutatoren berechnet, die Kommutatorgruppe umfasst 60 Elemente; Abelisierung trivial wie bei der trivialen Gruppe. Eine triviale Abelisierung erzwingt nicht die Trivialität der ursprünglichen Gruppe. Gruppenmodell, keine eigene Poincaré-Lösung. Auswahl: Ist ein Ziel-minimum unter Vertauschung zweier ununterscheidbarer Kandidaten symmetrisch, kann ein symmetrieneutraler Selektor nicht genau einen davon wählen. 1.757 Kandidaten in Mehrfachminima gegen ihre Vertauschung geprüft, alle 1.757 scheitern als invariante Einzelwahl. Beide Minima erhalten oder fachlich begründeten Unterschied ergänzen. Korrektur des historischen Beispiels: 3 Elemente zweimal verdoppeln ergibt 12; 2³=8 zählt drei binäre Entscheidungen.

## 8. R-04/U01/U03, Dreierpotenzen – Summe und Produkt

Für geordnete Restpaare modulo m=3^k, k≥1, gegeben s=a+b, p=ab. Aus b=s−a folgt (2a−s)²=D=s²−4p. Da 2 invertierbar ist, entsprechen die Urbilder genau den Wurzeln von D. Für D=0 gibt es 3^floor(k/2) Wurzeln. Für D≠0 muss die 3-adische Bewertung gerade 2r<k sein; die Einheit besitzt entweder keine oder zwei Wurzeln mod 3^(k−2r) (mod 3 zwei, bei jedem Hebungsschritt fortsetzbar eindeutig, da 2x Einheit). Jede dieser Wurzeln hat 3^r Hebungen auf den ursprünglichen Bereich. Maximale Fasergröße daher 3^(k/2) bei geradem k, 2·3^((k−1)/2) bei ungeradem k; erreichbar durch D=0 bzw. D=3^(k−1). Für m=3,9,27,81,243,729: Maxima 2,3,6,9,18,27; alle 597.870 geordneten Paare fehlerfrei enumeriert. Beispielsweise (0,0) und (3,6) geben mod 9 beide (0,0). Das ist das kleinste frei wählbare Zusatzalphabet im schlechtesten Fall; Bits sind ceil(log₂ M), nicht M Bits. Alternative: Summe s und gerichtete Differenz d bestimmen a=(s+d)/2 und b=(s−d)/2 in jedem ungeraden Modul exakt. Auswahl hängt vom Gesuchten ab. Algebraische Herleitung, neue formale Lean-Abnahme offen.

## 9. Unabhängige erneute Gegenprüfung und Prüferkorrektur

Die acht Anschlüsse wurden am 02.01.2027 in einer isolierten JavaScript-V8-Laufzeit erneut berechnet. [Ausführbarer Quelltext](GT-MAT-NACHTRAG-0201-1233.mjs) · [Ergebnis](GT-MAT-NACHTRAG-0201-1233.json). Aufruf: `node Forschungsverbund/Teilloesungen/GT-MAT-NACHTRAG-0201-1233.mjs`.

Beim ersten Wiederholungslauf schlug die zusätzliche Rückwegprüfung „AB“ fehl: Die Prüferformel B(A(B(z)))=A(z) ist keine Inversenbedingung. Die tatsächliche Inversenbedingung BA∘AB=I lautet B(A(A(B(z))))=z. Die falsch gesetzte Prüfbedingung wurde korrigiert; sämtliche Prüfblöcke wurden erneut ausgeführt und bestanden. Die ursprüngliche mathematische Aussage AB=R² wurde nicht verändert. Zusätzlich überprüft das Skript für sämtliche 597.870 Beobachtungspaare die vollständige Urbildgröße gegen unabhängig gezählte Quadratwurzeln sowie für sämtliche 597.870 Eingabepaare den Rückweg aus Summe und Differenz. Diese Zahlen sind Modellrechenprüfungen, keine formalen Satzdeklarationen.

## 10. Öffentliche Originalquellen

- https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Gesamtregister.md
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroZusatzalphabet.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroModulkette.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroPaarmodell.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroAdditionsMinimum.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroFibonacciZweiDrei.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroUniversalSelbstpruefung.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroSinn.lean
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/R-02/README.md
- https://github.com/dcgrosi/GroTeckMathe/blob/main/GroWissen/Fachpaare.csv
- https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/GT-MILL-DREI-3012.md
- https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/GT-MILL-VIER-3012.md

[Gesamtregister](Gesamtregister.md) · [Rätselregister](../../GroTeckRaetsel/Raetselregister.md). Historische Aussagen, Originale, Beleggrenzen und offene fachliche Begutachtung bleiben erhalten.
