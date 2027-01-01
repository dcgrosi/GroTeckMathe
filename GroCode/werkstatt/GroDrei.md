# GroDrei – Übergabe auf die benachbarte Dreierpotenz

GroTeck · Dennis Christian Großer · [ORCID](https://orcid.org/0009-0001-0727-9505)

Beide Bahnen starten bei Schritt 0 mit (2,3). Die obere Ebene hat Modul 3m, die untere m = 9, 27, 81, … . Der Absender kennt Schritt und oberen Zustand. Der Empfänger erhält das auf m reduzierte Paar und genau eine Phase aus 0, 1, 2. Die Ebenen sind vereinbart.

Im Verzeichnis GroCode/werkstatt mit Python 3.10 oder neuer ausführen.

```sh
python3 GroDrei.py 9 2 3 1
python3 GroDreiProbe.py
```

Der erste Aufruf liefert (8, 3). Die Probe benötigt die benachbarten Werkstattdateien und arbeitet mit einer temporären Datenbank. Die eigenständige Berechnung braucht nur die Standardbibliothek.

```python
from GroDrei import senden, empfangen
paket = senden(9, (20, 21), 24)
assert empfangen(**paket) == (8, 3)
```

Die Phase ist der ganzzahlige Quotient aus Schritt und Blocklänge 8m/3, reduziert modulo 3. Für das empfangene Paar (x,y) bilde D = x²+xy−y². Wähle das Vorzeichen so, dass D modulo 3 den Rest 1 hat. Multipliziere beide Komponenten mit diesem Wert und mit 4 hoch Phase, dann reduziere modulo m. Das Verfahren braucht weder Ringliste noch Positionssuche.

Warum das klappt, zeigt [GroAlleRinge.lean](../../GroAlleRinge.lean) im Satz formula. Die Abbildung T wechselt das Vorzeichen von D. Ein vollendeter oberer Block multipliziert beide Komponenten mit 4 und damit D mit 16. Die Vorzeichenwahl entfernt die Wirkung der gewöhnlichen Schritte.

Die Schnittstelle prüft Wertebereiche, aber nicht die Synchronität zwischen Zustand und Schritt. Eine gültige, aber falsche Phase kann ein anderes gültiges Ziel liefern. Kein Verfahren für beliebige Textdaten. Für die Einbindung in ModulModul siehe GroDreiProbe.py.
