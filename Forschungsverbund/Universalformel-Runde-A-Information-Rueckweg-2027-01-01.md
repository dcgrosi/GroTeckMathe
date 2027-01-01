# Universalformel – Runde A: Information und Rückweg

**Stand:** 01.01.2027  
**Prüfumfang:** R-04, U01, U03; GroModulkette; generischer Rückweg; konkrete Paarrekonstruktion; Dreier-Phasenrückweg; Spiegelungs-Ringmodell.  
**Arbeitsweise:** lesender Quellenabgleich. Keine Originaldatei geändert und keine neue Lean-Kompilierung ausgeführt.

## 1. Drei unterschiedliche Fragen – drei getrennte Ebenen

### A. Reicht eine Darstellung für eine festgelegte Antwort?
Quelle: `GroModulkette.lean`, Blob-SHA `a57e77cb6c02381fdf9fbe5694177dfd367c42e4`.

`AntwortKriterium` beweist für beliebige Eingabe- und Antworttypen:
Eine Antwortfunktion auf den erreichbaren dargestellten Zuständen existiert genau dann, wenn gleiche Darstellungen dieselbe verlangte Antwort haben.

`Kettensatz` erweitert das auf jede endliche Kette festgelegter deterministischer Module. `VerlustBleibt` zeigt: Sind zwei Eingaben mit unterschiedlichen verlangten Antworten einmal im selben Zustand gelandet, kann ein späterer deterministischer Schritt allein diesen Unterschied nicht wiederherstellen.

**Grenze:** Das ist ein Existenz-/Struktursatz im definierten Abbildungsmodell. Die Konstruktion benutzt klassische Wahl auf erreichbaren Urbildern; sie liefert nicht automatisch einen ausführbaren oder effizienten Decoder. Zufall, externe Nachschlagequellen und Gedächtnis müssten als zusätzliche Eingaben modelliert werden. Grenzübergänge unendlicher Länge sind nicht abgedeckt.

### B. Ist die gesamte Eingabe eindeutig rückführbar?
Quellen: `GroModulkette.lean`; `GroRaetselAbnahme.lean`, SHA `cd5eaa346d5719049bc18e48f468acb0e71c34d9`.

`AlleFragen` zeigt: Eine Darstellung beantwortet jede Bool-Frage über die Eingabe genau dann, wenn die Darstellung injektiv ist. `GroRueckweg` zeigt für eine beliebige Abbildung T: Eine Linksinverse auf dem Bild (außerhalb als `none`) existiert genau dann, wenn T injektiv ist.

Das ist die vollständige Rückführbarkeit – stärker als die Hinreichendheit für nur eine bestimmte Frage.

Ein separater konkreter Paarbeweis `GroPaarRueck`/`GroPaarEindeutig` zeigt: Summe und gerichteter Unterschied bestimmen zwei ganze Zahlen eindeutig (mit den jeweiligen Konsistenz-/Paritätsbedingungen). Das ist ein eigener, elementarer Rekonstruktionsfall, keine allgemeine Lösung für beliebige verlustbehaftete Darstellungen.

### C. Reicht eine bestimmte Zusatzinformation für einen speziellen Ring-/Kettenzustand?
Quellen:
- `GroDreierPhasenrueckweg.lean`, SHA `9901b0201f13a62008503ae07de16aba6ce52865`.
- `Forschungsverbund/Teilloesungen/Dreier-Phasenrueckweg.md`, SHA `6969c2bdc53cca741e800a43f3d5c96288039e23`.
- `Forschungsverbund/Teilloesungen/Sechs-Mathemodul-Pruefung.md`, SHA `62b40b3688c5fe1d0241ae5f67f54f1b769b299b`.
- `Forschungsverbund/Sunny-Allgemeine-Ringverteilung.md`, SHA `893d6c9f28439bbd94f2ea1cb2aa8f288b4ba8b3`.

Hier liegen zwei verschiedene konkrete Rückwege vor:

1. **Vollständiges Restpaar:** Auf der festen Bahn mit Start (2,3) bestimmt das vollständige Paar modulo (3^k) die Phase eindeutig. Die formale Lean-Datei belegt die Matrixhebung, die endliche Phasenwahl und den Decoder für diese festgelegte Bahn. Die absolute Position in der unendlichen Kette bleibt offen, weil die Umlaufzahl nicht enthalten ist.
2. **Komprimierte Beobachtung:** Die schriftliche Teilprüfung betrachtet ((a mod 3^k,; e,; b mod 3)), mit Cassini-Vorzeichen (e). Auf drei Vierteln der primitiven Bahnphasen ist diese Information hinreichend; im singulären Viertel ist sie ab (kge2) nicht hinreichend und es gibt mehrere Kandidaten. Für (k=1) ist (bmod3) bereits der vollständige b-Rest. Diese Aussage steht in der schriftlichen Sechs-Modul-Prüfung; sie ist dort nicht als neuer Lean-Lauf ausgewiesen.

Die beiden Aussagen widersprechen sich nicht: Die erste speichert das vollständige Restpaar; die zweite untersucht eine verlustbehaftet komprimierte Beobachtung. Unterschiedliche Eingabeinformationen, unterschiedliche Decoderfrage.

### D. Spiegelpaar im Ring
Quelle: `GroSpiegelungsTeilbeweise.lean`, SHA `9a07cab2e97455ad19de4de690d1482049be71e0`.

`ZweiBeobachtungenGenauDann` zeigt für (nge3): Im konkret definierten Spiegelpaar-Modell bestimmen zwei Beobachtungen mit bekanntem Schritt h die Ringposition genau dann eindeutig, wenn (n) nicht (2h) teilt.

Das ist ein weiterer spezieller Beobachtungs-/Injektivitätssatz. Er ist nicht derselbe Decoder wie der ternäre Phasenrückweg.

## 2. Zuordnung zu den Karten

| Karte/Modul | Kernfrage | Verhältnis |
|---|---|---|
| R-04 | Ist die gesamte Eingabe eindeutig rückführbar? | Injektivität / Linksinverse |
| U01 | Reicht die Darstellung für eine bestimmte Zielfrage? | Antwortkonstanz auf Fasern; schwächer als volle Injektivität |
| U03 | Wie viele Urbilder hat eine konkrete Ausgabe? | Benötigt konkrete Abbildung und Zielwert; null/eins/mehrere |
| Dreier-Phasenrückweg | Welche Phase auf der festen (2,3)-Bahn gehört zum vollständigen Restpaar? | Konkreter Decoder, formalisiert für endliche Ebenen |
| Sechs-Modul-Rückweg | Reicht eine komprimierte Beobachtung aus? | 3/4 hinreichend, singuläres Viertel ab k≥2 mehrdeutig |
| Spiegelungs-Ringmodell | Reicht ein zweites Spiegelbild mit bekanntem Schritt? | Eigenständige Bedingung (n
mid2h) |

**Wichtige Korrektur der Cluster-Hypothese:** R-04, U01 und U03 sind keine drei unabhängigen Entdeckungen, aber auch keine austauschbaren Namen für exakt dieselbe Frage. Sie sind drei Blickrichtungen auf einen gemeinsamen Kern: Antwortkonstanz, vollständige Injektivität und konkrete Urbildzahl. Die späteren Ring-/Spiegelbeispiele sind Anwendungen mit zusätzlichen Modellannahmen.

## 3. Universalformel-Anwendung

- **GESUCHT:** Jeweils die verlangte Antwort, vollständige Eingabe oder konkrete Phase/Position.
- **GEGEBEN:** Darstellung, Modulfolge, Zusatzbits/Restklassen und bekannte Startbahn.
- **FORMEL:** Antwortfaktorisation (Q=gcirc P); für volle Rückführung Injektivität; für konkrete Modelle zusätzlicher Decoder.
- **Zulässigkeit:** Definitionsbereich, erreichbare Zustände, feste Bahn, Modulus und vorhandene Zusatzinformation müssen ausdrücklich genannt werden.
- **Erhaltung:** Es muss feststehen, welche Antwort bzw. Information erhalten werden soll.
- **Vollständigkeit:** Die verlangten Fragen müssen vollständig benannt sein.
- **Eindeutigkeit:** Für eine feste Frage genügt Antwortkonstanz; für alle Fragen ist Injektivität nötig.
- **Sinnhaftigkeit/Kosten:** Noch kein allgemeines Kostenminimum für die Auswahl der Zusatzinformation bewiesen.

## 4. Gegenprüfung und offene Punkte

1. Nicht aus `AntwortKriterium` auf einen algorithmisch konstruierbaren effizienten Decoder schließen.
2. Nicht aus vollständigem Restpaar auf Eindeutigkeit bei komprimierter Beobachtung schließen.
3. Nicht die feste endliche Ringbahn mit absoluter Position der unendlichen Folge gleichsetzen.
4. Nicht die Spiegelpaar-Bedingung (n
mid2h) auf andere Ringmodelle übertragen, ohne die Beobachtungsdefinition zu prüfen.
5. Die schriftliche 3/4-Aussage getrennt von Lean-formalisierten Sätzen führen.
6. Unabhängige fachliche Neuheitsprüfung wurde nicht durchgeführt.

## 5. Runde-A-Ergebnis

**Befund:** Ein gemeinsamer abstrakter Kern ist formal vorhanden: Eine Darstellung bewahrt genau die Antworten, die auf ihren Fasern konstant sind. Volle Rückführung verlangt Injektivität. Konkrete Decoder hängen von den zusätzlich gespeicherten Informationen und dem jeweiligen Modell ab.

**KI-Einordnung:** R-04/U01/U03 sollten als zusammenhängender Satzverbund geführt werden, mit drei getrennten Aussagen statt drei unabhängigen Grundentdeckungen. Die Ring-/Spiegelresultate sind spezialisierte Anwendungen und zusätzliche Teilresultate.

**Offen:** Ob sich die jeweiligen konkreten Decoder unter einem gemeinsamen, expliziten Daten-/Kostenmodell minimal zusammenführen lassen. Das ist Runde A nicht gelungen und bleibt eine Folgefrage.

## 6. Status

- Runde A quellenbasiert abgeschlossen.
- Keine neue Mathekarte angelegt.
- Keine Originaldatei überschrieben.
- Keine neue Lean-Kompilierung behauptet.
- Nächste Runde B: Erhaltung und Addition (R-01/U02 und Mengenerhaltung).
