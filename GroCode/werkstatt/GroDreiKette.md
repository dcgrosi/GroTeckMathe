# GroDrei über mehrere Ebenen

GT-DREI-KETTE · Dennis Christian Großer · [ORCID](https://orcid.org/0009-0001-0727-9505)

Im Verzeichnis GroCode/werkstatt mit Python 3.10+ ohne -O starten. Die vorhandene [Einzelregel](GroDrei.md) bleibt unverändert. Gemeinsamer Start (2,3) zum Zeitpunkt 0. Jede Grenze verwendet dieselbe Schrittnummer, aber ihre eigene Blocklänge.

```sh
python3 GroDreiKette.py
```

Der erste Lauf prüft 52.488 Zeitpunkte über 243 → 81 → 27 → 9. Der zweite prüft 472.392 Zeitpunkte über 729 → 243 → 81 → 27 → 9. Das sind zusammen 2.047.032 korrekte Einzelübergaben. Zusätzlich ersetzt der erste Lauf an jeweils genau einer Grenze die Phase durch jeden der beiden anderen gültigen Werte. 314.928 Fälle. Die 209.952 Fehler an den ersten beiden Grenzen sind im letzten Zahlenpaar unsichtbar. Diese Quote folgt aus der gewählten Anordnung, sie schätzt keine reale Fehlerrate.

Beispiel bei Schritt 0. Der korrekte Weg liefert dreimal (2,3). Eine falsche Phase 1 an der ersten Grenze ergibt (8,12), (20,3) und wieder (2,3). Die Überprüfung braucht einen unabhängig fortgeschalteten Sollzustand pro Grenze. Ohne Vergleich liefert die Funktion UNGEPRUEFT, bei fehlendem Sollwert OFFEN und bei Abweichung STOPP. Das Argument fehler ist ausschließlich zur Testeinspeisung vorgesehen. Fehlerhafte Eingabeformate können ValueError auslösen.

## Isolierte Anschlussprobe

Die Originaldatei modul_ubu_lernen.py muss im Python-Suchpfad liegen. Verwendet wurde der Baustein LUNA/M9/UBU_LERNVORSCHLAG aus GroTest, Stand 074a58f898340a18220747b670243908057b877d. Keine Kopie dieses Moduls im Prüfzweig.

```sh
PYTHONPATH=/pfad/zu/GroTest/Module/Einzelmodule python3 GroDreiVerbund.py
```

Erwartet werden 20 Lesepunkte und zwei synthetische Sätze. Der gemeinsame Winzling führt nur Vorwärtsrechnungen aus. Der unabhängige Zahlenvergleich entscheidet über die Weitergabe. Der Test verwendet den lokalen DenKi-Suchkern, ModulModul, Laola und einen temporären Lernpuffer. Die Freigabe wird im Test simuliert. Keine dauerhaften Gewichte, kein produktives Lernen. Die drei Textfelder von U-B-U sind ein anderes Konzept als die drei möglichen Phasen.
