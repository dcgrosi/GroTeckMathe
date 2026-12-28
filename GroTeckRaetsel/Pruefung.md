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

## Ergebnisnachtrag 28.12.2026, 12:34 UTC

[P] Der Lean-Job für PR #65 ist erfolgreich durchgelaufen. Start war 12:32:40 UTC, Ende 12:33:10 UTC. [Job 161729821353](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52295695515/job/161729821353)

[P] Auch der zugehörige Push-Lauf ist erfolgreich. Start war 12:31:29 UTC, Ende 12:32:01 UTC. [Job 161729187917](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52295504062/job/161729187917)

[P] GitHub meldete PR #65 um 12:33:45 UTC mit `mergeable_state: clean`. Der PR bleibt ein offener Entwurf. Es wurde nicht gemergt.

[O] Die vollständigen Detailprotokolle und die einzelnen Axiomausgaben wurden nicht gelesen. Aus dem grünen Job wird keine selbst gelesene Einzelaxiomliste abgeleitet.

[O] Dieser Nachtrag ändert nur Markdown. Ob der pfadgefilterte Workflow dafür erneut startet, wird nach dem Push gesondert festgehalten.

28.12.2026	PR- und Push-Lauf erfolgreich; Detailprotokolle und erneuter Markdown-Lauf offen	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01
