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

## 3. Die sieben Beweise laufen lassen (je ein Befehl, je Sekunden)

```bash
lean Wegsaetze.lean
lean Kugel.lean
lean Ringpruefung.lean
lean Schattenkugel.lean
lean GoldenerBlitz.lean
lean Luopan.lean
lean Positionen.lean
```

**Bestanden = stille Ausgabe.** Kein Text, kein Fehler: Lean hat jeden Satz geprüft und nichts zu beanstanden. Ein einziger `sorry` oder ein Fehler würde ausgegeben.

## 4. Die Axiome ansehen

Am Ende jeder Datei steht `#print axioms <Satz>`. Das zeigt ehrlich, was jeder Beweis benutzt:

- `does not depend on any axioms` — ganz ohne Axiome (so stehen z. B. die 6 Ringprüfungs-Sätze da, und `probe_rundreise`).
- `[propext]`, `[propext, Classical.choice, Quot.sound]` — nur die drei Grundaxiome von Lean, dieselben, die jeder übliche Beweis benutzt. propext: gleiche Wahrheitswerte = gleiche Menge. Classical.choice: das Auswahlaxiom. Quot.sound: Gleichheit bleibt über Quotienten.

Erwartet wird genau das. Taucht `sorryAx` auf, ist etwas unbewiesen — das darf nicht passieren, und es passiert in diesen Dateien nicht.

## 5. GroCode laufen lassen (Python 3, kein Paket nötig)

```bash
python3 GroCode/grocode-interpreter-2026-12-09.py GroCode/Spiegelung.gro   # Spiegelung, Rückweg, Kugel
python3 GroCode/grocode-interpreter-2026-12-09.py GroCode/Kette.gro        # 48 Schritte der Kette bei 9, der 24er-Rhythmus
python3 GroCode/probe.py                                                   # 2500 Wegvergleiche gegen die Nachbildung
```

Erwartet: bei `Kette.gro` kehrt das Paar (2, 3) genau bei Schritt 24 und 48 zurück (Trefferzählung 2); bei `probe.py` „2500 Wegvergleiche identisch; 3 Sperr-/Lueckenproben bestanden".

## 6. Was das bedeutet

Diese Befehle sind die unabhängige Instanz: Sie brauchen kein Vertrauen in einen Text — der Beweis trägt sich selbst vor. Genau das ist der Unterschied zwischen „ich habe es nachgerechnet" und „jeder kann es nachrechnen".
