GroTeck · GroWissen · 29.12.2026 · Prüfung 03

# Eine offene Frage kann unbemerkt das Fach wechseln

Im Versuch tauschen die Zeilen 2 und 4 ihre Fragen. Plötzlich steht die offene Frage bei Informatik und Mathematik statt bei Informatik und Chemie. Die Anzahl offener Fragen bleibt 31. Erst der Abgleich der Zuordnung deckt den Fehler auf.

**Ausgangsbefund** — Alle 351 Registerzeilen stimmen in Nummer, Kennungen, Fachnamen und Frage mit den zugehörigen Arbeitszetteln überein. Der Vergleich der privaten und öffentlichen CSV-Dateien ergab identische Inhalte. Die Fehler wurden ausschließlich in temporären Kopien erzeugt.

| Veränderung | Bisherige Prüfung | Mit Sollabgleich |
|---|---|---|
| Paar doppelt, anderes fehlt | erkannt | erkannt |
| Fach mit sich selbst gepaart | erkannt | erkannt |
| Zeile entfernt | erkannt | erkannt |
| Fachname an einer Stelle geändert | erkannt | erkannt |
| Zeilennummer doppelt vergeben | übersehen | erkannt |
| Frage geleert | übersehen | erkannt |
| Fragen zweier Paare vertauscht | übersehen | erkannt |
| Reihenfolge aller Zeilen umgekehrt | zulässig | zulässig |
| Beide Seiten eines Paares samt Namen getauscht | zulässig | zulässig |

## Nachprüfen

Im Ordner mit [Register](Fachpaare.csv), [Basisprüfung](pruefen.py), [Sollstand](Sollstand.json) und [Selbstprüfung](Selbstpruefung.py) mit Python 3 den Befehl `python3 Selbstpruefung.py` ausführen. Getestet mit Python 3.12.16. True bedeutet angenommen, False bedeutet abgelehnt. Die ersten sieben veränderten Kopien müssen abgelehnt werden, die letzten beiden müssen bestehen.

Der Sollstand hält für jede ursprüngliche Zeilennummer zwei Kennungen und die Position der Frage in der Fragenliste fest. Die Zählung beginnt dort bei null. Alle Angaben stammen aus dem mit dem [veröffentlichten Register](https://github.com/dcgrosi/GroTeckMathe/blob/f4aa2a0b50a0c7732dcfd34b351a26c35970c953/GroWissen/Fachpaare.csv) abgeglichenen Bestand vom 09.12.2026.

Register und Arbeitszettel gehen auf dieselbe Quelle zurück. Gemeinsame Ursprungsfehler können unentdeckt bleiben. Die Prüfung bewertet weder die fachliche Richtigkeit noch die Wirksamkeit der vorgeschlagenen Gegenproben. Bei fachlichen Änderungen zuerst die Quelle prüfen und den Sollstand getrennt dokumentieren.

[Zurück zu GroWissen](README.md) · [Dennis C. Großer](https://orcid.org/0009-0001-0727-9505)

Prüfung 03 · 29.12.2026 · GroWissen · GroTeck
