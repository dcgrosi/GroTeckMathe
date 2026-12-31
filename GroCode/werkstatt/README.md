31.12.2026	Modulwerkstatt	Sunny (KI-Unterstützung)	GroTeckMathe	GT-MODULREGISTER-3112

# Modulwerkstatt

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial.

**Sichtbarkeit:** öffentlich · **Prüfstatus:** Dokumentationsentwurf; ein bestandener technischer Lauf ist keine Freigabe.

Neue Module gehen ab 31.12.2026 über die Modulwerkstatt. Das [Modulregister](Modulregister.json) beschreibt jedes Lean-Modul mit Kennung, Herkunft, Zweck, Voraussetzungen, Ergebnis, Freigabe und Rückweg. Es verweist nur auf die Originale; diese bleiben an ihren Pfaden.

Der bisherige Bestand ist mit aufgenommen und verweist für Einzelheiten auf die Originaldateien. Die drei am 31.12.2026 herausgelösten Millennium-Module sind ausführlich beschrieben.

## Prüfen

Im Hauptordner des Repos, nur mit Python 3:

```bash
python3 -B GroCode/werkstatt/modulregister.py
python3 -B GroCode/werkstatt/modulregister.py --modul GroMillM02Auswahl
python3 -B GroCode/werkstatt/test_modulregister.py
```

Der Abgleich prüft in beide Richtungen, ob jede Lean-Datei registriert ist, ob die Voraussetzungen den Lean-Importen entsprechen, ob die Projektseiten dieselben Module und Zahlen nennen und in welcher Reihenfolge die Basisdateien gebaut werden müssen. Verglichen werden der [GitHub-Workflow](../../.github/workflows/lean-gegenpruefung.yml) und die [manuelle Anleitung](../../Nachpruefen.md). Bekannte Verweise auf private Bereiche erscheinen als Hinweis; Hinweise brechen die Prüfung nicht ab. Die [automatische Registerprüfung](../../.github/workflows/modulwerkstatt-pruefung.yml) führt diese Prüfungen und die bisherigen Werkstattprüfungen auf GitHub aus.

## Neues Modul aufnehmen

1. Originaldatei wie gewohnt im Repo anlegen und in Git erfassen (git add).
2. In [Modulregister.json](Modulregister.json) einen Eintrag nach dem Muster eines vorhandenen Eintrags ergänzen. Ergebnis und Freigabe getrennt halten; eine fehlende Freigabe als offen eintragen.
3. Lean-Modul in die zugehörige Projektseite und die Zählung in [Projekte/README.md](../../Projekte/README.md) eintragen.
4. Den Abgleich starten und gemeldete Abweichungen beheben. Für Python-, GroCode- und JavaScript-Module sind die Arten Python, GroCode und JavaScript vorgesehen; eine vollständige Erfassung wird bisher nur für Lean verlangt.

## Bisherige Prüfstände

Die bisherigen Kerne sind isolierte Prüfstände mit künstlichen Testdaten. Im Ordner GroCode/werkstatt ausführen:

```bash
python3 -B werkstatt.py       # 23 Prüfpunkte
python3 -B pruefe09.py        # 25 Prüfpunkte für La-Ola 0.9
python3 -B LaOla_Anschlussprobe_2026-12-16.py
python3 -B GroDenKiBeziehungsSuchkern.py --test
```

Ein Suchergebnis FUND bedeutet nur, dass ein Modul einen Wert geliefert hat. Ob dieser Wert fachlich richtig ist, bleibt gesondert zu prüfen.

**Rückwege:** [Projektübersicht](../../Projekte/README.md) · [Prüfwerkstatt](../../Projekte/07-Pruefwerkstatt/README.md) · [GroCode](../README.md) · [GroCode-Bestand](../BESTAND.md) · [Forschungsregister](../../Forschungsregister.md).

31.12.2026	Modulregister ergänzt; bisherige Kerne erhalten	Sunny (KI-Unterstützung)	GroTeckMathe	Modulwerkstatt
