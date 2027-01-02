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

## 3. Alle nachverfolgten Lean-Dateien prüfen

Stand 31.12.2026: Der Hauptordner enthält 51 Lean-Dateien; zwei weitere liegen unter `GroTeckRaetsel/`. Der folgende Lauf prüft rekursiv **alle von Git nachverfolgten `.lean`-Dateien** – wie der GitHub-Workflow. Die jetzt 18 Basisdateien (Stand 02.01.2027) werden zuerst als Module gebaut, damit abhängige Dateien sie importieren können.

Im Repository-Hauptordner mit Bash ausführen:

```bash
set -e
modulpfad=$(mktemp -d)
trap 'rm -rf "$modulpfad"' EXIT
export LEAN_PATH="$modulpfad${LEAN_PATH:+:$LEAN_PATH}"

basis_module=(
  GroKugelVerbund.lean
  GroUebergang.lean
  GroDoppelspiegel.lean
  GroUniversalformel.lean
  GroAllesPro.lean
  GroModulbauplan.lean
  GroRaetselAbnahme.lean
  GroRaetselVerbund.lean
  GroPaarmodell.lean
  GroRingentfaltung.lean
  GroZusatzalphabet.lean
  GroMengenerhaltung.lean
  GroEigeneRaetsel.lean
  GroKugelbuendel.lean
  GroZwischenketten.lean
  GroSpiegelachsen.lean
  GroUniversalRingverbund.lean
  GroUniversalSelbstpruefung.lean
)

for m in "${basis_module[@]}"; do
  [ -f "$m" ] || continue
  echo "Prüfe Basis: $m"
  ausgabe=$(lean -o "$modulpfad/${m%.lean}.olean" "$m" 2>&1) || {
    printf '%s\n' "$ausgabe"
    exit 1
  }
  printf '%s\n' "$ausgabe"
  if grep -Fq "declaration uses 'sorry'" <<< "$ausgabe" ||
     grep -Fq 'declaration uses `sorry`' <<< "$ausgabe" ||
     grep -Fq 'sorryAx' <<< "$ausgabe"; then
    echo "FEHLER: Unbewiesener Beweis in $m"
    exit 1
  fi
done

while IFS= read -r -d '' datei; do
  case "$datei" in
    GroKugelVerbund.lean|GroUebergang.lean|GroDoppelspiegel.lean|GroUniversalformel.lean|GroAllesPro.lean|GroModulbauplan.lean|GroRaetselAbnahme.lean|GroRaetselVerbund.lean|GroPaarmodell.lean|GroRingentfaltung.lean|GroMengenerhaltung.lean|GroEigeneRaetsel.lean|GroKugelbuendel.lean|GroZwischenketten.lean|GroSpiegelachsen.lean|GroUniversalRingverbund.lean|GroUniversalSelbstpruefung.lean|GroZusatzalphabet.lean)
      continue ;;
  esac
  echo "Prüfe: $datei"
  ausgabe=$(lean "$datei" 2>&1) || {
    printf '%s\n' "$ausgabe"
    exit 1
  }
  printf '%s\n' "$ausgabe"
  if grep -Fq "declaration uses 'sorry'" <<< "$ausgabe" ||
     grep -Fq 'declaration uses `sorry`' <<< "$ausgabe" ||
     grep -Fq 'sorryAx' <<< "$ausgabe"; then
    echo "FEHLER: Unbewiesener Beweis in $datei"
    exit 1
  fi
done < <(git ls-files -z '*.lean')

echo "Alle nachverfolgten Lean-Dateien geprüft."
```

Der Lauf kann Hinweise ausgeben, obwohl alle Dateien erfolgreich kompilieren. Ein erfolgreicher Exit-Code und kein `sorryAx` sind die technischen Prüfkriterien; Hinweise müssen getrennt bewertet werden.

## 3a. Gemeinsamer GroRaetselVerbund (27.12.2026)

Die 172 Sätze aus vier Modulen zusammen prüfen: genaue Befehle und Axiomabfragen siehe [GroRaetselVerbund](GroRaetselVerbund.md). Die Einzeldateien bleiben unverändert.

## 4. Die Axiome ansehen

Die zentrale Datei `GroAxiomenKontrolle.lean` enthält 172 gezielte `#print axioms <Satz>`-Abfragen. Sie zeigen, welche Axiome die dort aufgeführten Sätze tatsächlich verwenden:

- `does not depend on any axioms` — ganz ohne Axiome (so stehen z. B. die 6 Ringprüfungs-Sätze da, und `GroProbeRundreise`).
- `[propext]`, `[propext, Classical.choice, Quot.sound]` — die von Lean gemeldeten Standardaxiome. `propext`: propositionale Extensionalität (äquivalente Aussagen sind gleich). `Classical.choice`: klassisches Auswahlaxiom. `Quot.sound`: Gleichheit im Quotientenkonstrukt.

Erwartet wird genau das. Taucht `sorryAx` auf, ist etwas unbewiesen — das darf nicht passieren, und es passiert in diesen Dateien nicht.

## 5. GroCode laufen lassen (Python 3, kein Paket nötig)

```bash
python3 GroCode/grocode-interpreter-2026-12-09.py GroCode/Spiegelung.gro   # Spiegelung, Rückweg, Kugel
python3 GroCode/grocode-interpreter-2026-12-09.py GroCode/Kette.gro        # 48 Schritte der Kette bei 9, der 24er-Rhythmus
python3 GroCode/probe.py                                                   # 2500 Wegvergleiche gegen die Nachbildung
```

Erwartet: bei `Kette.gro` kehrt das Paar (2, 3) genau bei Schritt 24 und 48 zurück (Trefferzählung 2); bei `probe.py` „2500 Wegvergleiche identisch; 3 Sperr-/Lueckenproben bestanden".

Die Modulwerkstatt mit dem gemeinsamen Register und ihrem Abgleich ist in [GroCode/werkstatt/README.md](GroCode/werkstatt/README.md) beschrieben.

## 6. Das Schloss (der Zweig-Schutz für main)

Der wichtigste Schalter des Hauses. Historischer Stand: **am 26.12.2026 als offen dokumentiert**. Am 29.12.2026 ließ sich der aktuelle Schutzstatus über die verwendete GitHub-Schnittstelle nicht auslesen; der heutige Zustand ist daher **nicht verifiziert**.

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

Lean prüft die formalisierten Beweise im festgelegten Modell. Es prüft nicht automatisch, ob die Modellannahmen die Wirklichkeit vollständig beschreiben oder ob eine offene Forschungsfrage damit gelöst ist. Genau deshalb bleiben Modellgrenzen und offene Fragen ausdrücklich dokumentiert.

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


## Nachtrag 29.12.2026: aktueller Hauptstand und Gegenprüfung #74

[P] PR #65 wurde inzwischen gemergt. Der aktuelle Hauptstand enthält 23 nachverfolgte Lean-Dateien: 21 im Hauptordner und zwei unter `GroTeckRaetsel/`.

[P] Der [Lean-Lauf #74](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52408045780) war erfolgreich. Alle 23 Dateien wurden mit Lean 4.37.1 kompiliert; kein Fehler und kein `sorryAx`. Die zentrale Axiomenkontrolle meldete weiterhin 172 Ergebnisse: 66 ohne Axiome und 106 mit `propext`, `Classical.choice` und/oder `Quot.sound`.

[P] Im Lauf erschienen 33 Warnmeldungen. Davon stammen 26 aus veralteten `if_neg`-Namen in drei Quelldateien; sieben weitere Ausgaben entstehen dadurch, dass `GroUniversalformel.lean` im bisherigen Workflow nach dem Basisbau ein zweites Mal kompiliert wird. Die Workflow-Korrektur nimmt diese Basisdatei aus dem zweiten Durchlauf heraus.

[O] Die 339 theorem-/lemma-Deklarationen beziehen sich auf den dokumentierten Stichtag 28.12.2026. Für den erweiterten Bestand vom 29.12.2026 ist die Gesamtzahl noch nicht neu gezählt.

29.12.2026	Prüfanleitung auf 23 Dateien und Lauf #74 aktualisiert; historische Stichtage erhalten	ChatGPT	GroTeckMathe	Nachpruefen

## Nachtrag 31.12.2026: Modulregister

Die manuelle Prüfanleitung enthält jetzt 17 Basisdateien, einschließlich GroUniversalSelbstpruefung.lean und der zusätzlich benötigten Kugel-, Zwischenketten-, Spiegelachsen- und Ringverbund-Module. Das neue [Modulregister](GroCode/werkstatt/README.md) gleicht diese Anleitung, den GitHub-Workflow und die Projektseiten miteinander ab.

31.12.2026	Prüfanleitung ergänzt; Altstände erhalten	Sunny (KI-Unterstützung)	GroTeckMathe	Nachpruefen
