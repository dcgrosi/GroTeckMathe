26.12.2026	Nachprüfen	Dennis C. Großer	GroTeckMathe	Nachpruefen

# Nachprüfen — so prüfst du alles in fünf Minuten nach

**Prinzip:** Nicht glauben, nachrechnen. Alles in diesem Repository ist so abgelegt, dass jeder es selbst laufen lassen kann — ohne Mathlib, ohne Sonderabhängigkeiten.

## 1. Lean installieren (einmalig, ca. zwei Minuten)

```bash
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y
```

Die Version ist fest genagelt in der Datei `lean-toolchain` (leanprover/lean4:v4.37.1) — Lean liest sie im Ordner automatisch.

## 2. Das Repository holen

```bash
git clone https://github.com/dcgrosi/GroTeckMathe.git
cd GroTeckMathe
```

## 3. Die Lean-Dateien und Proben laufen lassen (je ein Befehl, je Sekunden)

```bash
lean GroWegsaetze.lean
lean GroKugel.lean
lean GroRingpruefung.lean
lean GroSchattenkugel.lean
lean GroGoldenerBlitz.lean
lean GroLuopan.lean
lean GroPositionen.lean
lean GroPaarmodell.lean
lean GroModulbauplan.lean
lean GroCollatz.lean
lean GroZwillinge.lean
```

**Bestanden = stille Ausgabe.** Kein Text, kein Fehler: Lean hat jeden Satz geprüft und nichts zu beanstanden. Ein einziger `sorry` oder ein Fehler würde ausgegeben. (In `GroCollatz.lean` steht bewusst keine Vermutung als bewiesener Satz — nur die Probe: die ersten acht Startwerte. Die Vermutung selbst bleibt offen, wie es die Datei selbst sagt.)

## 3a. Gemeinsamer GroRaetselVerbund (27.12.2026)

Die 172 Sätze aus vier Modulen zusammen prüfen: genaue Befehle und Axiomabfragen siehe [GroRaetselVerbund](GroRaetselVerbund.md). Die Einzeldateien bleiben unverändert.

## 4. Die Axiome ansehen

Am Ende jeder Datei steht `#print axioms <Satz>`. Das zeigt ehrlich, was jeder Beweis benutzt:

- `does not depend on any axioms` — ganz ohne Axiome (so stehen z. B. die 6 Ringprüfungs-Sätze da, und `GroProbeRundreise`).
- `[propext]`, `[propext, Classical.choice, Quot.sound]` — nur die drei Grundaxiome von Lean, dieselben, die jeder übliche Beweis benutzt. propext: gleiche Wahrheitswerte = gleiche Menge. Classical.choice: das Auswahlaxiom. Quot.sound: Gleichheit bleibt über Quotienten.

Erwartet wird genau das. Taucht `sorryAx` auf, ist etwas unbewiesen — das darf nicht passieren, und es passiert in diesen Dateien nicht.

## 5. GroCode laufen lassen (Python 3, kein Paket nötig)

```bash
python3 GroCode/grocode-interpreter-2026-12-09.py GroCode/Spiegelung.gro   # Spiegelung, Rückweg, Kugel
python3 GroCode/grocode-interpreter-2026-12-09.py GroCode/Kette.gro        # 48 Schritte der Kette bei 9, der 24er-Rhythmus
python3 GroCode/probe.py                                                   # 2500 Wegvergleiche gegen die Nachbildung
```

Erwartet: bei `Kette.gro` kehrt das Paar (2, 3) genau bei Schritt 24 und 48 zurück (Trefferzählung 2); bei `probe.py` „2500 Wegvergleiche identisch; 3 Sperr-/Lueckenproben bestanden".

## 6. Das Schloss (der Zweig-Schutz für main)

Der wichtigste Schalter des Hauses. Stand: **offen** (main ist am 26. Dezember 2026 weiterhin nicht geschützt; aktueller Branch-Check über die GitHub-API).

**Warum:** Wenn das Schloss gesetzt ist, kommt nichts direkt auf `main` — jede Änderung muss über einen Vorschlag und die Freigabe. Versehen, kaputte Skripte und fremde Hände können den Hauptbestand nicht mehr überschreiben. Es ist kein Misstrauen — es ist die Regel des Hauses: nichts glauben, alles prüfen können.

**So setzt du das Schloss (am Computer, ca. zwei Minuten):**

1. Öffne github.com/dcgrosi/GroTeckMathe
2. Oben rechts: **Settings** (das Zahnrad — nur der Besitzer sieht es)
3. Links: **Branches**
4. **Add branch protection rule** (bzw. "Add classic branch protection rule")
5. Branch name pattern: `main`
6. Häkchen bei **Require a pull request before merging**
7. Ganz nach unten: **Create** / **Save changes** — ohne diesen letzten Knopf ist nichts gespeichert

**So löst du das Schloss wieder:** Gleicher Weg — Settings → Branches → bei der Regel auf den Stift (Bearbeiten) → **Delete rule**. Ausgeschlossen ist niemand: Als Besitzer kannst du die Regel jederzeit ändern oder löschen; sie sperrt nur den *direkten* Weg auf `main`, nie den Zugriff auf das Haus.

**Hinweis:** Die Hausmeister-KI darf Haus-Einstellungen nicht ändern (nur Lesen) — das Schloss setzt und löst daher immer der Besitzer. Und weil man so einen Knopf vergisst: Diese Anleitung steht hier, man muss sich nichts merken, nur wissen, wo es steht.

## 7. Was das bedeutet

Diese Befehle sind die unabhängige Instanz: Sie brauchen kein Vertrauen in einen Text — der Beweis trägt sich selbst vor. Genau das ist der Unterschied zwischen „ich habe es nachgerechnet" und „jeder kann es nachrechnen".

## 8. Dokumentstandard

Bei neuen oder aktiv bearbeiteten Zetteln: oben eine tabgetrennte 5-Felder-Kopfzeile ohne Feldbezeichnungen; unten eine tabgetrennte 5-Felder-Fußzeile als Spiegel des aktuellen Standes. Die Fußzeile lautet in dieser Reihenfolge: Änderungsdatum, Prüf-/Statusstand, Bearbeiter, übergeordnetes Modul, bearbeitetes Modul. Lesen allein ändert sie nicht. Historische Originale bleiben unverändert; Abweichungen werden als Befund dokumentiert.

27.12.2026	Prüfstatus: Verbundlauf ergänzt; main-Schutz offen	Navi (ChatGPT)	GroTeckMathe	Nachpruefen


## Nachtrag 28.12.2026: Hauptstand und neuer Gesamt-PR

Vor diesem PR steht `main` bei [`497fc9b`](https://github.com/dcgrosi/GroTeckMathe/commit/497fc9b0a5382824ae50cd23377c6db5ee162e46) mit 19 Lean-Dateien im Hauptordner. Die [Actions-Übersicht](https://github.com/dcgrosi/GroTeckMathe/actions) zeigt den Lean-Lauf #55 als erfolgreich. Der [Commit-Check](https://github.com/dcgrosi/GroTeckMathe/commit/497fc9b0a5382824ae50cd23377c6db5ee162e46/checks) zeigt zusätzlich einen Hinweis zu `actions/checkout@v4` und Node.js 20. Das vollständige Detailprotokoll war ohne GitHub-Anmeldung nicht lesbar.

Dieser Gesamt-PR ergänzt zwei ausdrücklich gekennzeichnete Entwurfsdateien im Unterordner `GroTeckRaetsel/`. Die bisherigen Angaben mit 18 oder 19 Lean-Dateien beziehen sich auf den Hauptordner und sind keine rekursive Gesamtzahl nach diesem PR.

Die 172 Axiomabfragen bleiben die zentrale Verbundkontrolle. Weitere dateieigene `#print axioms`-Aufrufe werden nicht still in eine neue Gesamtsumme gerechnet. Der Zählrahmen bleibt ein offener Punkt.

Das Ergebnis des Lean-Laufs für diesen PR wird nach der Ausführung datiert in [GroTeckRaetsel/Pruefung.md](GroTeckRaetsel/Pruefung.md) und hier ergänzt.

28.12.2026	Hauptstand dokumentiert; PR-Lauf und Gesamtzahl offen	Vibe	GroTeckMathe	Nachpruefen

## Ergebnisnachtrag 28.12.2026, 12:34 UTC

[P] Der Lean-Lauf für PR #65 ist erfolgreich abgeschlossen. [PR-Job](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52295695515/job/161729821353) und [Push-Job](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52295504062/job/161729187917) melden beide `success`.

[P] GitHub meldete den PR danach als `clean` mergebar. Er bleibt ungemerge ein offener Entwurf. Die einzelnen Axiomausgaben und vollständigen Detailprotokolle wurden nicht gelesen.

[O] Dieser Nachtrag ändert nur Markdown. Das erneute Auslösen des pfadgefilterten Workflows wird nach dem Push gesondert geprüft.

28.12.2026	PR-Lauf erfolgreich; Markdown-Folgelauf und Detailprotokolle offen	Vibe	GroTeckMathe	Nachpruefen
