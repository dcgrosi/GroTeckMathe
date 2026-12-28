27.12.2026	GroRaetselVerbund – alte und neue Lean-Sätze	Navi (ChatGPT)	GroTeckMathe	GroRaetselVerbund

# GroRaetselVerbund – alte und neue Beweise verbinden

**Forschungsimpuls:** Dennis C. Großer. Formulierung, Prüfkopie und Ausführung der neuen Anschlussbeweise: Navi (ChatGPT). Ergebnis vom 27.12.2026, unabhängig von der fachlichen Abnahme. Keine Lösung eines Millennium-Problems.

## Bestand und Anschluss

Die vorhandenen Dateien bleiben unverändert. `GroRaetselAbnahme.lean` enthält zwölf formale Sätze zu fünf abgegrenzten Arbeitsfragen R-03, R-05, R-04, U03 und U01. R-08 ist eine dokumentierte Positionsdefinition, kein formaler Satz.

| Baustein | Theoreme |
| --- | ---: |
| `GroAllesPro.lean` (vorhanden) | 146 |
| `GroModulbauplan.lean` (vorhanden) | 3 |
| [GroRaetselAbnahme.lean](GroRaetselAbnahme.lean) (neu) | 12 |
| [GroRaetselVerbund.lean](GroRaetselVerbund.lean) (neu) | 11 |
| Gemeinsam | 172 |

Die Zahlen zählen theorem-Deklarationen im angegebenen Verbund, nicht unabhängig voneinander neue mathematische Entdeckungen oder den gesamten Repository-Bestand.

## Die elf geprüften Verbindungen

- `GroSpiegelAnschluss`: alte Wegspiegelung und neue innere Ganzzahl-Spiegelung stimmen im ausdrücklich definierten Bereich überein.
- `GroQuersummeKeinRueckweg`, `GroQuersummeFrageVerlust`: der alte Verlustsatz liefert einen mathematischen Grund, warum die neue Rückweg- und Hinreichendkeitsbedingung für die Quersumme nicht allgemein erfüllt werden kann.
- `GroSchattenRueckweg`, `GroSchattenHinreichend`: die alte Injektivität der Schattenpositionen auf positiven Positionen liefert die Existenz eines abstrakten Rückwegs und die Bestimmbarkeit jeder booleschen Zielfrage aus dem vollständigen Schattenwert. Keine Aussage über effiziente Berechnung.
- `GroKettenpaarAnschluss`: gleiche exakte Summe und gerichtete Differenz identifizieren die Eingabepaarwerte des ungekürzten alten Kettenschritts.
- `GroAchtTAnschluss`, `GroAchtSAnschluss`: alte Neunerreduktion mit dokumentiertem Überspringen der Eins und alter Spiegel-Sockel 11 entsprechen den acht aktiven Positionen. Acht- und Neunermodell bleiben unterschieden.
- `GroKandidatenFest`, `GroMinimumAnschluss`, `GroSTSAnschluss`: für die ausdrücklich definierte endliche Menge der Schrittfolgen bis Länge 3 wird der vorhandene Modulbauplan als Minimumssatz angeschlossen. STS ist die einzige gültige Folge bis Länge 3; Einheitskosten.

## Nachrechnen (Lean 4.37.1, ohne Mathlib)

Im Hauptordner des Repositorys:

```bash
lean -o GroAllesPro.olean GroAllesPro.lean
lean -o GroModulbauplan.olean GroModulbauplan.lean
lean -o GroRaetselAbnahme.olean GroRaetselAbnahme.lean
LEAN_PATH=. lean -o GroRaetselVerbund.olean GroRaetselVerbund.lean
LEAN_PATH=. lean GroAxiomenKontrolle.lean
```

Der ursprüngliche lokale Prüflauf aller vier Module endete mit Exit 0. Die gesonderte [AxiomenKontrolle](GroAxiomenKontrolle.lean) gibt 172 Zeilen aus: 66 Sätze ohne Axiome, 106 mit Teilmengen der drei Lean-Grundaxiome; kein `sorryAx`. Die alte Datei GroAllesPro meldete 13 Hinweise zu veraltetem `if_neg`, aber keine Fehler. Neue Anschlussdatei ohne Warnungen. Axiomabfragen betreffen die oben genannten Theoreme, nicht alle Dateien im Repository.

Quellstand der alten Dateien: GroAllesPro Blob 5046cd0df6f63bf7449dd908de76cc70b2966b58, GroModulbauplan Blob dcfa171007f584f46d032efa09d6ae323d5ab205. Die alten Dateien sind nicht überschrieben.

Rückwege: [Rätselregister](Millennium/GroRaetselregister.md) · [Forschungsregister](Forschungsregister.md) · [Universalformel](Millennium/Universalformel.md) · [Haupteingang](README.md).

27.12.2026	172 Sätze im gemeinsamen Prüflauf; Gegenprüfung offen	Navi (ChatGPT)	GroTeckMathe	GroRaetselVerbund


## Nachtrag 28.12.2026: Zählrahmen nach Paket A

Die dokumentierten 172 Theorem-Deklarationen und 172 Axiomabfragen dieses Verbunds bleiben unverändert. Sie bezeichnen die zentrale Kontrolle aus `GroAllesPro`, `GroModulbauplan`, `GroRaetselAbnahme` und `GroRaetselVerbund`.

`GroMengenerhaltung.lean` enthält separat fünf Theoreme und fünf `#print axioms`-Aufrufe. Die Datei ist nicht in diese zentrale Verbundkontrolle aufgenommen. Deshalb wird aus 172 plus fünf nicht ohne neuen Prüfrahmen eine neue Verbundsumme 177 behauptet.

Weitere vorhandene Dateien besitzen eigene `#print axioms`-Aufrufe. Eine gesamtrepositoryweite Summe erfordert daher einen ausdrücklich benannten Zählrahmen und eine Logprüfung. Bis dahin bleibt die Gesamtzahl offen.

28.12.2026	Zählrahmen präzisiert; keine neue Gesamtsumme behauptet	Vibe	GroTeckMathe	GroRaetselVerbund
