28.12.2026	Lean-Bestand und Zählweise	Vibe	GroTeckMathe	Lean-Bestand-2026-12-28

# Lean-Bestand am 28.12.2026

## Zweck und Prüfgrenze

Dieser Zettel gleicht die Dokumentation mit dem Stand von `main` bei Commit [`f60534c`](https://github.com/dcgrosi/GroTeckMathe/commit/f60534c5bfd46e7e172d8a6bea736d3f5516112e) ab. Geändert werden nur Dokumentationsdateien.

Gezählt werden statisch Zeilen, die mit optionalem Leerraum und `theorem` beginnen. Das ist keine neue Lean-Ausführung durch Vibe und keine fachliche Abnahme. Hilfssätze werden mitgezählt. Die Zahl zählt daher keine unabhängigen Entdeckungen.

Als vorhandene technische Gegenprobe sind die beiden erfolgreichen Lean-Jobs zu [PR #62](https://github.com/dcgrosi/GroTeckMathe/pull/62) verlinkt: [Job 1](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52179028623/job/161351802495), [Job 2](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52179024606/job/161351789725). Der [Workflow](https://github.com/dcgrosi/GroTeckMathe/blob/f60534c5bfd46e7e172d8a6bea736d3f5516112e/.github/workflows/lean-gegenpruefung.yml) prüft alle `*.lean`-Dateien und bricht bei Fehlern oder bei erkanntem `sorry` in der Ausgabe ab. Diese reine Dokumentationsänderung löst keinen neuen Lean-Lauf aus.

## Aktueller Dateibestand

| Datei | theorem-Deklarationen | Einordnung |
|---|---:|---|
| `GroAllesPro.lean` | 146 | Sammeldatei mit elf Namespaces; Überschneidungen mit Einzeldateien, nicht zusätzlich addieren. |
| `GroAxiomenKontrolle.lean` | 0 | keine theorem-Deklarationen; 172 #print-axioms-Abfragen. |
| `GroCollatz.lean` | 3 | drei endliche Proben; kein Beweis der Collatz-Vermutung. |
| `GroGoldenerBlitz.lean` | 8 | Speicher- und Wegmodell. |
| `GroKugel.lean` | 8 | Kugel- und Spiegelmodell auf 1 bis 9. |
| `GroLuopan.lean` | 7 | Wege, Rückweg und Zwischenhalt. |
| `GroMilmeinsyippi.lean` | 14 | eigene Variante S(x) = 11 − x auf 1 bis 10; kein eigener Namespace in der Sammeldatei. |
| `GroModulbauplan.lean` | 3 | drei Sätze und 5 examples; Bool-Prüfer und Minimum im abgegrenzten Modell. |
| `GroPaarmodell.lean` | 11 | endliches Paar-Modell und Spiegelgrenze. |
| `GroPositionen.lean` | 23 | Zerlegung, Positionsformel, Umlauftakt und Proben. |
| `GroRaetselAbnahme.lean` | 12 | zwölf abgegrenzte Abnahmesätze. |
| `GroRaetselVerbund.lean` | 11 | elf Anschlusssätze an vorhandene Module. |
| `GroRingentfaltung.lean` | 15 | allgemeine Übergänge plus endliche Tabellen-, Perioden- und Rückwegproben. |
| `GroRingpruefung.lean` | 25 | Ringmodell, Hilfssätze und Rhythmussätze. |
| `GroSchattenkugel.lean` | 14 | Licht- und Schattenmodell mit Naht. |
| `GroUniversalformel.lean` | 17 | konkrete Instanzen, endliches Minimum, begrenzte Zerlegung und Verlustbehaftetheit. |
| `GroWegsaetze.lean` | 15 | Spiegelung S(x) = 10 − x auf 1 bis 9. |
| `GroZwillinge.lean` | 2 | ein allgemeiner Lückensatz und eine endliche Probe; die Unendlichkeit bleibt offen. |

**Keine Gesamtsumme über diese Tabelle:** Die Sammeldatei und die Einzeldateien überschneiden sich. Hauptsätze und Hilfssätze haben nicht dasselbe fachliche Gewicht.

## Sammeldatei GroAllesPro

Die 146 Deklarationen in `GroAllesPro.lean` verteilen sich so auf ihre Namespaces:

| Namespace | theorem-Deklarationen |
|---|---:|
| `GroGoldenerBlitz` | 8 |
| `GroKugel` | 8 |
| `GroLuopan` | 7 |
| `GroPositionen` | 23 |
| `GroRingpruefung` | 25 |
| `GroSchattenkugel` | 14 |
| `GroWegsaetze` | 16 |
| `GroZwillinge` | 2 |
| `GroUniversalformel` | 17 |
| `GroRingentfaltung` | 15 |
| `GroPaarmodell` | 11 |
| **Gemeinsam** | **146** |

`GroWegsaetze` hat in der Sammeldatei 16 Deklarationen, die Einzeldatei `GroWegsaetze.lean` dagegen 15. Die Sammeldatei verwendet eine verallgemeinerte Fassung mit Parameter `k`. Das ist ein Unterschied der Fassung, keine zusätzliche Entdeckungszahl.

Der dokumentierte Verbund vom 27.12.2026 bleibt gerechnet als 146 + 3 + 12 + 11 = **172**. Das ist der Bestand aus [GroRaetselVerbund.md](GroRaetselVerbund.md), nicht der gesamte Repository-Bestand.

**Gesamtzahl:** Roh gezählt enthält das Repository **339** theorem/lemma-Deklarationen (inkl. Sammeldatei `GroAllesPro.lean` mit 146, die Einzelsätze spiegeln). Die 172 sind der geprüfte zentrale Verbund ohne Doppelzählung.

## Geltungsgrenzen bei Ringentfaltung und Universalformel

- **Ringentfaltung:** `GroEUebergang` und `GroOUebergang` sind für beliebiges `i` formuliert. `GroHauptkette24`, `GroProduktkette12`, `GroTabelle12`, `GroQSechs`, `GroQiP`, `GroPeriode12` und `GroRueckweg12` prüfen dagegen ausdrücklich endliche Listen. Bei `GroPeriode12` und `GroRueckweg12` ist das `List.range 12`. Aus diesen Sätzen allein folgen weder eine allgemeine Periode noch ein allgemeiner Rückweg für alle `i`.
- **Universalformel:** Formalisiert sind konkrete Instanzen, die Existenz eines Minimums über einer endlichen nichtleeren Liste, die Verlustbehaftetheit und eine Zerlegungsaussage mit der Schranke `a + b < 100000000000`. Eine automatische Formelauswahl, universelle Regeln für Z und K und eine Lösung offener Millennium-Probleme werden nicht beansprucht.

## Rückwege

[Forschungsregister](Forschungsregister.md) · [Haupteingang](README.md) · [Millennium](Millennium/README.md) · [Ringentfaltung](Millennium/GroRingentfaltung.md) · [Universalformel](Millennium/Universalformel.md) · [Nachprüfen](Nachpruefen.md)

28.12.2026	Statische Zählung; keine Lean-Änderung	Vibe	GroTeckMathe	Lean-Bestand-2026-12-28

## Nachtrag 28.12.2026: PR #64 und späterer main-Stand

28.12.2026	Nachtrag zu PR #64	Vibe	GroTeckMathe	Lean-Bestand-2026-12-28

Die Tabelle oben bleibt die datierte Momentaufnahme von `main` bei [`f60534c`](https://github.com/dcgrosi/GroTeckMathe/commit/f60534c5bfd46e7e172d8a6bea736d3f5516112e) mit 18 Lean-Dateien im Hauptordner. Nach dem Merge von [PR #64](https://github.com/dcgrosi/GroTeckMathe/pull/64) steht `main` bei [`497fc9b`](https://github.com/dcgrosi/GroTeckMathe/commit/497fc9b0a5382824ae50cd23377c6db5ee162e46). Neu sind [`GroMengenerhaltung.lean`](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroMengenerhaltung.lean) mit fünf statisch gezählten `theorem`-Deklarationen und `GroMengenerhaltung.md`. Der Hauptordner enthält damit 19 Lean-Dateien.

Für den späteren Stand nach PR #64 ist die Überschrift „Aktueller Dateibestand“ oben als historischer Snapshot zu lesen, nicht als vollständige Liste des heutigen `main`. Dieser Nachtrag ist eine statische Bestandsangabe, keine neue Lean-Ausführung und keine fachliche Abnahme. R-01 und U02 bleiben als Ganzes offen, ebenso UP-O-09.

28.12.2026	PR #64 nachgetragen; Snapshot oben unverändert	Vibe	GroTeckMathe	Lean-Bestand-2026-12-28


## Nachtrag 28.12.2026: Neuer Gesamt-PR und rekursive Zählung

Dieser neue Gesamt-PR übernimmt die Dokumentänderungen aus [PR #63](https://github.com/dcgrosi/GroTeckMathe/pull/63) und ergänzt die vorbereitete Ablage `GroTeckRaetsel/`. PR #63 selbst bleibt offen und wird durch diesen PR nicht gemergt oder geschlossen.

Der Ausgangs-`main` bei `497fc9b` hat weiterhin 19 Lean-Dateien im Hauptordner. Neu in diesem PR sind zwei Entwurfsdateien im Unterordner `GroTeckRaetsel/`: `U04/GroStrukturKriterium.lean` mit zwölf Theoremen und `R-02/GroFuenfeckModellB.lean` mit sieben Theoremen. Eine rekursive Gesamtzahl wird deshalb von der bisherigen Hauptordnerzahl getrennt.

Die 172 Axiomabfragen bezeichnen die zentrale Verbundkontrolle. Weitere dateieigene Abfragen und die fünf separaten Abfragen aus `GroMengenerhaltung.lean` werden nicht ohne geklärten Zählrahmen zu einer neuen Repository-Gesamtsumme addiert.

Details stehen in [GroTeckRaetsel/Pruefung.md](GroTeckRaetsel/Pruefung.md) und im [Gesamtabgleich](Abgleich-2026-12-28.md).

28.12.2026	Gesamt-PR ergänzt; Hauptordner und rekursiver Bestand getrennt	Vibe	GroTeckMathe	Lean-Bestand-2026-12-28
