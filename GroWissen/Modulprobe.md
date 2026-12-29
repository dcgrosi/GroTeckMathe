GroTeck Hausmeisterservice · GroWissen · 29.12.2026 · Prüfung 04

# Wann sollte ein Arbeitsweg zur Prüfung vorgelegt werden?

Der [GroTeck Hausmeisterservice](https://groteck.de/) ist betrieblicher Ursprung und Auftraggeber der eigenen GroTeck-Projekte. Aus dem Bedarf an einer passenden Bürosoftware entstand der Entwicklungsauftrag an KiBi Spezial. GroWissen dokumentiert die daraus entstandenen Forschungsfragen.

Ein Hausflur soll gereinigt werden. Für den einzigen verfügbaren Arbeitsweg A ist ein Fehler dokumentiert. Darf die Software A trotzdem vorschlagen? Im isolierten Versuch wählt die Erfahrungswahl A, die Laufzeitwahl legt den Fall zur Prüfung vor. Kein Auftrag wurde ausgeführt.

## Acht künstliche Fälle

A und B bezeichnen Arbeitswege. Ein Strich in den beiden Ergebnisspalten bedeutet, dass das Modul keinen Weg auswählt. Wo Bestätigung und Fehler zusammentreffen, wurde zuerst die Bestätigung eingetragen.

| Fall | Verfügbar | Bestätigt | Fehler | Erfahrungswahl | Laufzeitwahl |
|---|---|---|---|---|---|
| 1 | A | – | – | A | A |
| 2 | A | – | A | A | – |
| 3 | A | A | A | A | – |
| 4 | A und B | – | – | – | – |
| 5 | A und B | A | – | A | A |
| 6 | A und B | A und B | – | – | – |
| 7 | A und B | A | B | A | – |
| 8 | A und B | A | A | – | – |

## Was die Fachfragen an den Modulen sichtbar machen

**Zeile 14 · Informatik und Wirtschaftswissenschaften.** Als betriebliche Prüfannahme gilt hier, dass ein Arbeitsweg mit ungeklärtem Fehler zurückgestellt werden soll. Die Erfahrungswahl verletzt diese Annahme in Fall 2 und 3. Fall 7 zeigt die Gegenrichtung. Die Laufzeitwahl hält auch den bestätigten Weg A zurück, wenn nur B einen Fehler hat. Ob dieser zusätzliche Prüfaufwand sinnvoll ist, hängt davon ab, ob der Fehler beide Wege betrifft. Zeiten und Kosten wurden nicht erhoben.

**Zeile 27 · Informatik und Statistik.** Wer nur die Zahl der Auswahlen betrachtet, zählt fünf gegenüber zwei. Wer zusätzlich nach Fehlern beim ausgewählten Weg fragt, findet zwei Konflikte gegenüber null. Die drei Unterschiede haben also zwei verschiedene Ursachen. Die acht Fälle sind gezielt gewählt. Daraus lässt sich keine Fehlerquote für Kundenaufträge ableiten.

## Nachprüfen

[Modulprobe.py](Modulprobe.py) liest die Fachkennungen aus [Fachpaare.csv](Fachpaare.csv). Im selben Ordner wertet `python3 Modulprobe.py` die gespeicherten Beobachtungen aus. Für eine neue Messung mit den beiden internen Quelldateien dient `python3 Modulprobe.py PFAD_ZUM_LAUFZEITVERBUND`. Getestet mit Python 3.12.16.

Die Messung verwendet die Originalfunktionen für Erfahrungsspeicher und Modulauswahl. Ein Testersatz stellt die verfügbaren Wege, die bestandene Eingangsprüfung und die abschließende Weitergabe bereit. Damit bleiben Netzwerk, produktive Freigaben und Kundendaten außerhalb des Versuchs. Die Module blieben unverändert.

[Zurück zu GroWissen](README.md) · [Dennis C. Großer](https://orcid.org/0009-0001-0727-9505)

Prüfung 04 · 29.12.2026 · GroWissen · GroTeck Hausmeisterservice
