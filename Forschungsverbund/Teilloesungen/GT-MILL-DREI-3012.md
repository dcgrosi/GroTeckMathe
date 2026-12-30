# Drei offene Millennium-Probleme im GroTeck-Prüfverbund
30.12.2026 · GT-MILL-DREI-3012 · Dennis Christian Großer · GroTeck KiBi Spezial · öffentlich

Forschungsauftrag Dennis, Ausarbeitung und lokale Gegenprobe ChatGPT. Die sieben Lean-Aussagen betreffen Auswahlregeln, Indexrechnung und ein rationales Modell. Keine Lösung eines Millennium-Problems und kein Neuheitsanspruch.

Auswahl nach [Clay Mathematics Institute](https://www.claymath.org/millennium-problems/) am 30.12.2026. Hodge, P versus NP und Yang–Mills stehen unter „Unsolved problems“. BSD, Navier–Stokes und Riemann stehen unter „Active problems“, Poincaré unter „Solved problems“. Siehe [CMI-Mitteilung](https://www.claymath.org/news/millennium-prize-problems-update-2/) und [frühere M02-Prüfung](GT-M02-LEAN-3012.md).

Grundlage sind die [zweite Prüfrunde](../Millennium-Zweite-Pruefsatzrunde.md) und die [Universalformel](../../Millennium/Universalformel.md). Für jede Prüfung werden die zulässigen Fälle vor der Auswahl festgelegt.

## M01 · P versus NP
GroSinnVorMinimum liefert für eine vorgegebene endliche Liste mit mindestens einem zulässigen Eintrag einen zulässigen Minimierer. Der Satz wird direkt wiederverwendet. Bei den Einträgen 1, 2, 3 und der Bedingung größer als 3 bleibt die Liste leer. Python prüft alle 512 Teilmengen von 1 bis 9 einschließlich der leeren Menge und bewahrt Gleichstände. Die Auswahl setzt die Kandidatenliste voraus. Eine polynomielle Laufzeitschranke für die Lösung beliebiger NP-Aufgaben folgt daraus nicht.

## M04 · Hodge-Vermutung
Im bekannten Modell eines Produkts komplexer projektiver Räume der Dimensionen m und n werden die Monome durch i+j=k mit 0≤i≤m und 0≤j≤n beschrieben. Lean bestätigt die genauen Grenzen max(0,k−n)≤i≤min(m,k) und die Umkehrung (i,j)↦(m−i,n−j) im komplementären Grad. Bei m=2, n=3, k=3 sind es (0,3), (1,2), (2,1). Wer nur Randpunkte zählt, verliert (1,2). Die Längenprüfung aus GroMengenerhaltung setzt eine vollständige Aufteilung voraus. Python vergleicht 2.366 Parameterfälle mit direkter Aufzählung. Der Lean-Beweis betrifft die Indizes. Die geometrische Identifikation der Klassen wird vorausgesetzt. Für allgemeine glatte projektive Varietäten fehlt hier der Nachweis algebraischer Darstellbarkeit.

## M06 · Yang–Mills und Massenlücke
Für die Modellfolge 1/N² beweist Lean Positivität bei N≥3. Für jede positive rationale Untergrenze a/b liefert N=b+3 bereits b<aN². Damit liegt 1/N² darunter. Einzelne positive Werte genügen also nicht für eine gemeinsame positive Schranke.

Separat prüft Python am Kreisoperator aus der zweiten Runde für N=3 bis 10.000 numerisch 16≤N²·4sin²(π/N)≤4π². Die Skalierung ist entscheidend. Diese 9.998 Gleitkommatests betreffen einen anderen Operator als die Yang–Mills-Theorie. Deren Konstruktion und der Nachweis einer positiven Massenlücke bleiben außerhalb dieses Modells.

## Reproduktion
[Quellstand](https://github.com/dcgrosi/GroTeckMathe/tree/7eb75746ea9c2d7af084f856abcebc6079ac027e) mit Lean 4.37.1. Die 18 Dateien des M02-Laufs und seine Probe wurden erneut lokal kompiliert. Eine Warnung in GroKettenRueckweg.lean, Zeile 26, betrifft ein unbenutztes simp-Argument. Keine Treffer für sorryAx oder declaration uses sorry in den geprüften Ausgaben. Die beiden folgenden Codeblöcke als Drei.lean und Drei.py im Projektstamm speichern.

```lean
import GroUniversalSelbstpruefung
import GroMengenerhaltung
namespace GroDrei
-- M01: Schnittstelle des vorhandenen Auswahlmoduls
theorem auswahl {α : Type} (l : List α) (k : α → Nat) (p : α → Bool)
    (h : l.filter p ≠ []) :
    ∃ x, x ∈ l ∧ p x = true ∧ ∀ y ∈ l, p y = true → k x ≤ k y :=
  GroUniversalSelbstpruefung.GroSinnVorMinimum l k p h
theorem leer : ([1,2,3].filter (fun n : Nat => n > 3)) = [] := by decide
-- M04: Indizes der Monome
theorem intervall (m n k i : Nat) :
    (∃ j : Nat, i ≤ m ∧ j ≤ n ∧ i+j=k) ↔
      k-n ≤ i ∧ i ≤ min m k := by
  rw [Nat.le_min]
  constructor
  · rintro ⟨j,h,g,e⟩
    omega
  · intro h
    exact ⟨k-i, by omega, by omega, by omega⟩
theorem dual (m n k i j : Nat) (a : i ≤ m) (b : j ≤ n) (c : i+j=k) :
    (m-i)+(n-j)=m+n-k ∧ m-(m-i)=i ∧ n-(n-j)=j := by omega
theorem voll {α : Type} (erfasst rest : List α) :
    (erfasst ++ rest).length = erfasst.length ↔ rest = [] := by
  rw [GroMengenerhaltung.gro_mengenerhaltung_laenge]
  simp
-- M06: positive rationale Modellwerte 1/N²
theorem positiv (n : Nat) (h : 3 ≤ n) : 0 < n*n :=
  Nat.mul_pos (by omega) (by omega)
theorem keineSchranke (a b : Nat) (ha : 0 < a) (_hb : 0 < b) :
    ∃ n : Nat, 3 ≤ n ∧ b < a*(n*n) := by
  let n := b+3
  have hn : 1 ≤ n := by unfold n; omega
  have h1 : n ≤ n*n := by simpa using Nat.mul_le_mul_left n hn
  have h2 : n*n ≤ a*(n*n) := by simpa using Nat.mul_le_mul_right (n*n) ha
  exact ⟨n, by unfold n; omega, by unfold n at *; omega⟩
#print axioms auswahl
#print axioms leer
#print axioms intervall
#print axioms dual
#print axioms voll
#print axioms positiv
#print axioms keineSchranke
end GroDrei
```

```python
from math import sin, pi
from itertools import product
for mask in range(512):
    a = [i for i in range(1,10) if mask & (1 << (i-1))]
    k = lambda i: (i-5)**2
    best = [i for i in a if all(k(i)<=k(j) for j in a)]
    assert best == ([] if not a else [i for i in a if k(i)==min(map(k,a))])
print("M01",512)
count=0
for m,n in product(range(13),repeat=2):
    for k in range(m+n+2):
        pairs={(i,j) for i in range(m+1) for j in range(n+1) if i+j==k}
        assert pairs=={(i,k-i) for i in range(max(0,k-n),min(m,k)+1)}
        assert {(m-i,n-j) for i,j in pairs}=={(i,j) for i in range(m+1) for j in range(n+1) if i+j==m+n-k}
        count+=1
print("M04",count)
for n in range(3,10001):
    gap=4*sin(pi/n)**2
    assert 16 <= n*n*gap <= 4*pi*pi
print("M06",9998)
```

```bash
set -e
export LEAN_PATH="$PWD"
for m in GroModulbauplan GroMengenerhaltung GroUniversalSelbstpruefung; do
  lean -o "$m.olean" "$m.lean"
done
python3 Drei.py
lean Drei.lean
```

### Lokale Ausgabe
```text
M01 512
M04 2366
M06 9998
'GroDrei.auswahl' depends on axioms: [propext, Classical.choice, Quot.sound]
'GroDrei.leer' does not depend on any axioms
'GroDrei.intervall' depends on axioms: [propext, Classical.choice, Quot.sound]
'GroDrei.dual' depends on axioms: [propext, Classical.choice, Quot.sound]
'GroDrei.voll' depends on axioms: [propext, Classical.choice, Quot.sound]
'GroDrei.positiv' depends on axioms: [propext, Classical.choice, Quot.sound]
'GroDrei.keineSchranke' depends on axioms: [propext, Classical.choice, Quot.sound]
```

GT-MILL-DREI-3012 · Ende
