GroTeck Hausmeisterservice · GroWissen · 29.12.2026 · Prüfung 05

# Betrifft der Fehler nur einen Arbeitsweg?

Der [GroTeck Hausmeisterservice](https://groteck.de/) ist betrieblicher Ursprung und Auftraggeber der eigenen GroTeck-Projekte.

Für den Hausflur sind zwei Arbeitswege vorgesehen. A ist bestätigt, B hat einen offenen Fehler. Die bisherige Erfahrungswahl schlägt A vor, die Laufzeitwahl legt den Fall zur Prüfung vor.

## Das Modulprinzip im Hausmeisterservice

[Festpreise und Bedingungen](https://groteck.de/#preise) · [Pakete für Hausverwaltungen](https://groteck.de/#objektbetreuung)

Für Einzelaufträge zeigt die Homepage Richtwerte. Der konkrete Preis wird vor Arbeitsbeginn schriftlich vereinbart. Bei der Objektbetreuung bis zehn Wohneinheiten wird der Aufbau in Stufen sichtbar.

| Paket | Enthaltene Grundlage | Beispiele für die Leistung |
|---|---|---|
| Basis | Grundpflege | Treppenhaus, Kellergang und Kontrollgang |
| Komfort | Alle Basisleistungen | Zusätzlich Außenflächen und kleine Reparaturen |
| Komplett | Alle Komfortleistungen | Zusätzlich Objektbegehung und Fotoprotokoll |

**Übertragung auf Fall 7.** Fehlt der Zugang zum Treppenhaus, betrifft das die dortige Grundpflege in allen drei Paketen. Fehlt nur die Möglichkeit, das Fotoprotokoll anzufertigen, betrifft das in dieser Übersicht eine Zusatzleistung von Komplett. Das ist ein Beispiel für Abhängigkeiten. Über Ersatzleistungen, Preisänderungen oder die Abnahme entscheidet der Betrieb im konkreten Auftrag. Die aktuellen Konditionen stehen auf der Homepage.

## Drei Varianten von Fall 7

| Beobachtung | Reichweite | Vorschlag |
|---|---|---|
| Nur das für B benötigte Gerät fehlt. A kommt nachweislich ohne dieses Gerät aus. | Nur B | A vorschlagen |
| Beide Wege benötigen denselben Zugang. Dieser ist gesperrt. | Beide | Auftrag zurückstellen |
| Im Zettel steht nur „Zugang fehlt“. Welcher Zugang gemeint ist, bleibt offen. | Ungeklärt | Zugang klären |

**Arbeitsregel im Entwurf.** Das Prüfmodul soll zuerst den betroffenen Weg, gemeinsame Voraussetzungen und den Beleg erfassen. Nur wenn die Unabhängigkeit belegt ist, darf die Auswahl den Fehler auf B begrenzen. Ein Vorschlag erteilt keine Freigabe. Die Zuordnung der Reichweite erfolgt im Test von Hand.

## Ergebnis

Die acht Fälle aus [Prüfung 04](Modulprobe.md) enthalten vier Fälle mit Fehler. Für jeden davon wurden drei Reichweiten angenommen. Mit den vier unveränderten Fällen ergeben sich 16 Varianten.

| Verfahren | Auswahl entgegen der Entwurfsregel | Zusätzliche Vorlage |
|---|---:|---:|
| Erfahrungswahl | 8 | 0 |
| Laufzeitwahl | 0 | 1 |
| Neuer Entwurf | 0 | 0 |

Die bisherigen Entscheidungen stammen aus Prüfung 04 und wurden je Variante wiederverwendet. Beide bisherigen Verfahren erhielten keine Angabe zur Reichweite. Der Entwurf erhält diese Zusatzinformation und erfüllt die eigens dafür formulierten Erwartungen. Das ist ein Funktionstest. Die 16 Varianten erlauben keine Aussage über Fehlerhäufigkeiten oder Einsparungen im Betrieb.

## Drei verbundene Fachfragen

- **14 · Informatik und Wirtschaftswissenschaften.** Welche fehlende Information löst zusätzliche Rückfragen aus?
- **27 · Informatik und Statistik.** Wie oft weichen Auswahl und Vorlage jeweils von der Regel ab?
- **274 · Wirtschaftswissenschaften und Statistik.** Wie viel Arbeitszeit kosten Klärung und Nacharbeit tatsächlich? Dafür fehlen Messwerte.

[Register](Fachpaare.csv) · [Prüfprogramm](Fehlerumfang.py) · [Zurück zu GroWissen](README.md)

Mit Python 3.12.16 im Ordner der drei Dateien Fehlerumfang.py, Modulprobe.py und Fachpaare.csv den Befehl `python3 Fehlerumfang.py` ausführen. Die letzten drei Spalten zeigen Erfahrungswahl, Laufzeitwahl und Entwurf. Ein Strich bedeutet Vorlage.

Prüfung 05 · 29.12.2026 · GroWissen · GroTeck Hausmeisterservice
