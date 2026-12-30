# M02 · Auswahl und Mengenerhaltung
30.12.2026 · GT-M02-LEAN-3012 · Dennis Christian Großer / GroTeck KiBi Spezial · öffentlich
Forschungsimpuls Dennis, Gegenrechnung und Protokoll ChatGPT.

[Originalstand GroTeckMathe](https://github.com/dcgrosi/GroTeckMathe/tree/7eb75746ea9c2d7af084f856abcebc6079ac027e) · Millennium/Universalformel.md · Forschungsverbund/Millennium-Zweite-Pruefsatzrunde.md

## Korrektur
Die Wahl K(x)=(2x−1)² stammt aus der vorigen ChatGPT-Antwort. Die Universalformel schreibt sie nicht vor. GroKriterienAbhaengigkeit zeigt den Einfluss der Kosten. GroSinnVorMinimum verlangt ein gegebenes Kriterium und eine nichtleere gefilterte Liste. Es liefert einen Minimierer. Ob alle Kandidaten minimale Kosten haben, bleibt gesondert zu zeigen.

## Gegenprobe
Für x=n/10, n=1 bis 9, ergibt 100K die Folge 64,36,16,4,0,4,16,36,64. Ohne 5 minimieren 4 und 6 gemeinsam. Bei 100−100K minimieren 1 und 9. In allen 511 nichtleeren Teilmengen ist 5 genau dann einziges Minimum von 100K, wenn 5 enthalten ist. Dieser vollständige endliche Test sagt nichts über die Verteilung der Zeta-Nullstellen aus.

Für u=10(s−1/2) hat P(s)=(u²+100)((u²+99)²+400) die sechs verschiedenen Nullstellen 0,4±i, 0,5±i und 0,6±i. Einsetzen mit ganzen Zahlen bestätigt alle sechs, der Grad schließt weitere aus. Die Symmetrien s↦1−s und s↦konjugiert(s) erhalten die Menge. Die Minimierung behält 2 von 6. Gegenbeispiel zur Schlussregel, kein Gegenbeispiel zur Riemannschen Vermutung.

## Anschluss an die Mengenerhaltung
In einer vollständigen endlichen Liste, aufgeteilt in Mitte und Rest, stimmt die Gesamtzahl genau dann mit der Zahl in der Mitte überein, wenn der Rest leer ist. Für verschiedene Punkte müssen die Listen disjunkt und frei von Doppelungen sein oder man zählt durchgehend mit Vielfachheiten. Für Riemann wäre diese Gleichheit für jede Höhenbegrenzung unabhängig zu beweisen. Eine bloße Auswahl der günstigsten Punkte liefert sie nicht. Die neue Probe formalisiert endliche Modelle und Logik. Kein Beweis über die Zetafunktion.

## Lokaler Lauf mit Lean 4.37.1
18 Originaldateien und Probe.lean erfolgreich kompiliert. Keine Treffer für sorryAx oder declaration uses sorry in den Ausgaben. Eine Warnung zu einem unbenutzten simp-Argument in GroKettenRueckweg.lean 26:39. Kein neuer GitHub-Actions-Lauf. Probe.lean im selben Ordner wie die Originale anlegen und das Skript mit dem Lean-Pfad anpassen.

```text
GroUniversalformel OK
GroAllesPro OK
GroModulbauplan OK
GroRaetselAbnahme OK
GroRaetselVerbund OK
GroPaarmodell OK
GroRingentfaltung OK
GroMengenerhaltung OK
GroEigeneRaetsel OK
GroUniversalSelbstpruefung OK
GroAxiomenKontrolle OK
GroRingpruefung OK
GroSpiegelungsTeilbeweise OK
GroDoppelspiegel OK
GroKettenRueckweg OK
GroSchattenSumme OK
GroUniversalRingverbund OK
GroKugelVerbund OK
Probe OK
'M02.mitte' depends on axioms: [propext, Quot.sound]
'M02.spiegelpaar' depends on axioms: [propext, Classical.choice, Quot.sound]
'M02.wechsel' depends on axioms: [propext, Classical.choice, Quot.sound]
'M02.vollstaendig' does not depend on any axioms
'M02.erhaltung' depends on axioms: [propext, Classical.choice, Quot.sound]
'GroUniversalSelbstpruefung.GroKriterienAbhaengigkeit' depends on axioms: [propext, Quot.sound]
'GroUniversalSelbstpruefung.GroSinnVorMinimum' depends on axioms: [propext, Classical.choice, Quot.sound]
```

### Probe.lean
```lean
import GroMengenerhaltung
import GroUniversalSelbstpruefung
open GroUniversalSelbstpruefung
namespace M02
-- x = n/10, K = 100 (2x - 1)^2
def K (n : Nat) := (2*n - 10 + (10 - 2*n))^2
def alle := [1,2,3,4,5,6,7,8,9]
def ohne := alle.filter (fun n => n != 5)
theorem mitte : Minimum alle K 5 := by
  simp [Minimum, alle, K] <;> decide
theorem spiegelpaar : Minimum ohne K 4 ∧ Minimum ohne K 6 ∧ 5 ∉ ohne := by
  simp [Minimum, ohne, alle, K] <;> decide
theorem wechsel : Minimum alle (fun n => 100 - K n) 1 ∧ Minimum alle (fun n => 100 - K n) 9 := by
  simp [Minimum, alle, K] <;> decide
#print axioms mitte
#print axioms spiegelpaar
#print axioms wechsel
-- Beliebige Kandidatenmenge und natuerliche Fehlerkosten
theorem vollstaendig {α : Type} (Z : α → Prop) (k : α → Nat) :
    (∀ x, Z x → k x = 0) ↔ ¬ ∃ x, Z x ∧ 0 < k x := by
  constructor
  · rintro h ⟨x, hx, hp⟩
    rw [h x hx] at hp
    exact (Nat.lt_irrefl 0) hp
  · intro h x hx
    exact Nat.eq_zero_of_not_pos (fun hp => h ⟨x, hx, hp⟩)
#print axioms vollstaendig
theorem erhaltung {α : Type} (mitte rest : List α) :
    (mitte ++ rest).length = mitte.length ↔ rest = [] := by
  rw [GroMengenerhaltung.gro_mengenerhaltung_laenge]
  simp
#print axioms erhaltung
end M02
```

### Laufreihenfolge
```bash
export LEAN_PATH=$PWD
for m in GroUniversalformel GroAllesPro GroModulbauplan GroRaetselAbnahme GroRaetselVerbund GroPaarmodell GroRingentfaltung GroMengenerhaltung GroEigeneRaetsel GroUniversalSelbstpruefung GroAxiomenKontrolle GroRingpruefung GroSpiegelungsTeilbeweise GroDoppelspiegel GroKettenRueckweg GroSchattenSumme GroUniversalRingverbund GroKugelVerbund Probe; do
 if lean-*/bin/lean -o "$m.olean" "$m.lean" >"$m.log" 2>&1 && ! grep -Eq 'sorryAx|declaration uses .sorry.' "$m.log"; then echo "$m OK"; else echo "$m FAIL"; head -3 "$m.log"; fi
done
```

### Unabhängige endliche Gegenprobe
```python
from fractions import Fraction as Q
from itertools import product
def minima(a,k):
 return [n for n in a if k(n)==min(map(k,a))]
K=lambda n:(2*n-10)**2
a=list(range(1,10))
assert minima(a,K)==[5]
assert minima([n for n in a if n!=5],K)==[4,6]
assert minima(a,lambda n:100-K(n))==[1,9]
for m in range(1,512):
 b=[n for n in a if m & (1<<(n-1))]
 assert (minima(b,K)==[5])==(5 in b)
print("511/511")
# u=10(s-1/2), complex numbers represented by integer pairs
def mul(z,w):
 x,y=z; a,b=w
 return x*a-y*b,x*b+y*a
def p(z):
 x,y=mul(z,z)
 return mul((x+100,y),tuple(sum(v) for v in zip(mul((x+99,y),(x+99,y)),(400,0))))
roots=[(x,y) for x,y in product(range(-5,6),range(-12,13)) if p((x,y))==(0,0)]
assert set(roots)==set(product((-1,0,1),(-10,10)))
print(roots)
```

GT-M02-LEAN-3012 · Rückweg zum Originalstand oben · Ende
