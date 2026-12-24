# Gegenhalt: GroCode-Module gegen die Lean-Sätze

**Wurzel:** Dennis C. Großer · Gegenhalt vom 24. Dezember 2026 · **Dokumentation der Deckung, kein neuer Beweis.** Dieselben Regeln in zwei Sprachen geprüft: GroCode als Versuchsaufbau, Lean als Zeuge.

## Was gemacht wurde

Am 24.12.2026 wurden die GroCode-Module mit dem eigenen Interpreter ausgeführt und die Ausgaben den bewiesenen Sätzen in `AllesInEinem.lean` (Lean 4.37.1, kompiliert mit Exit-Code 0) direkt gegenübergestellt:

```bash
python3 grocode-interpreter-2026-12-09.py Spiegelung.gro
python3 grocode-interpreter-2026-12-09.py Kette.gro
```

## Gegenhalt 1: `Spiegelung.gro` ↔ Lean-Einheiten `Kugel` und `Wegsaetze`

| Modul-Ausgabe (gelaufen am 24.12.2026) | Lean-Satz (bewiesen) |
|---|---|
| `Spiegel von 1: 9`, `Spiegel von 9: 1` | `GroRaumerhaltung`: die Spiegelung bleibt im Raum 1 bis 9 |
| `Rückweg von 3: 3` | `GroRueckweg`: zweimal spiegeln ergibt den Ausgangspunkt |
| `Die Kugel liegt auf der 5 und bleibt liegen.` | `GroKugelRuht` und `GroNurFixpunkt`: die 5 bleibt stehen und ist die einzige Ruhestelle |
| `spiegel(5)=5` (WENN-Prüfung im Modul) | `GroFixpunkt`: S(5) = 5 |
| `Spiegel von 1: 9` neben `Spiegel von 9: 1` | `GroAktiverhaltung`: S(x) + x = 10 |

## Gegenhalt 2: `Kette.gro` ↔ Lean-Einheiten `Ringpruefung` und `Positionen`

| Modul-Ausgabe (gelaufen am 24.12.2026) | Lean-Satz (bewiesen) |
|---|---|
| Die 24 gedruckten Werte `2, 3, 5, 8, 4, 3, 7, 1, 8, 9, 8, 8, 7, 6, 4, 1, 5, 6, 2, 8, 1, 9, 1, 1` | die Tabelle `ring` in `Ringpruefung` — wörtlich gleich, Platz für Platz |
| `Paare (2,3) getroffen in 48 Schritten: 2` | `GroErhaltungssatz` / `GroRhythmus24`: nach 24 Schritten kehren die Reste bei 9 zurück, also steht (2,3) bei Schritt 24 und 48 wieder |
| Wegnahme von 9 statt Modulo („zwei Reste sind je höchstens 9, ihre Summe höchstens 18") | `GroZsRestNeun`: der Satz gilt für alle Zahlen, ohne diese Schranke — der Beweis deckt mehr als der Testlauf |

## Was das heißt

- **GroCode ist der Versuchsaufbau:** ein Lauf zeigt den Fall. **Lean ist der Zeuge:** der Satz zeigt alle Fälle.
- Weicht ein Modul von einem bewiesenen Satz ab, hat der Modul (oder der Interpreter) einen Fehler — nicht die Mathematik.
- Bewiesen sind Sätze **über** die Strukturen (Spiegelung, Kette, Ring, Schattenkugel, Wege). Keine der offenen Millennium-Fragen ist damit gelöst; Poincaré bleibt der gelöste Kontrollfall.

## Pflegeregel

Ändert eine Modulregel, die zu einem Lean-Satz gehört (Spiegelungsregel, Kettenregel, Ring), muss der zugehörige Satz mitgepflegt werden — sonst zeigen Labor und Zeuge auf verschiedene Dinge.

## Noch ohne Lean-Gegenstück

`GroDenKiLaola09.gro`, `Kugelweg.gro`, `GroDenKiModulwahl08.gro`, `GroDenKiSuchwahl07.gro` — diese Module sind getestet (siehe `werkstatt/` und `Pruefung.txt`), aber nicht formal bewiesen. Offene Todo-Liste, kein Mangel.
