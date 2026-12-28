28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# Prüfung und Grenzen

## Quelltextextraktion

- `U04/GroStrukturKriterium.lean`: 12 Theoreme und 12 `#print axioms`-Aufrufe.
- `R-02/GroFuenfeckModellB.lean`: 7 Theoreme und 7 `#print axioms`-Aufrufe.
- Beide veröffentlichten Dateien beginnen exakt mit dem extrahierten Originaltext. Der datierte Status-Nachtrag steht dahinter.
- Die Sicherheitssuche fand keine privaten Links, lokalen Pfade, Schlüssel oder Google-Docs-Codezeichen in den veröffentlichten Lean-Dateien.

## Fremdberichte

Sunny meldet für beide Ausgangsdateien Lean 4.37.1, Exit 0 und kein `sorryAx`. Vibe hat das nicht als eigene lokale Ausführung übernommen.

## Eigener Workflow

`lean-toolchain` legt Lean 4.37.1 fest. Der Workflow `.github/workflows/lean-gegenpruefung.yml` lässt jede vorhandene Lean-Datei einzeln laufen und bricht bei Fehlern oder erkanntem `sorryAx` ab.

In `GroTeckMathe` prüft der vorhandene Workflow im Root diese beiden Dateien im neuen Gesamt-PR mit. Der hier verschachtelt abgelegte Workflow ist dort nicht aktiv. Er wird erst aktiv, wenn dieser Bestand der Inhalt des eigenen Repositories `GroTeckRaetsel` wird.

Ergebnis des neuen Gesamt-PR-Laufs: noch offen.

## Zählgrenze

Dieser vorbereitete Bestand hat statisch 19 Theoreme und 19 `#print axioms`-Aufrufe in seinen zwei Entwurfsdateien.

Die in `GroTeckMathe` häufig genannten 172 Abfragen betreffen die dortige zentrale Verbundkontrolle. Sie sind nicht ohne weitere Prüfung als Summe aller dateieigenen Axiomabfragen auszugeben.
