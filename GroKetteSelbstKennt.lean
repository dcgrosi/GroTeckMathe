/- 30.12.2026 | GT-MAT-KETTE-SELBSTKENNT | Grok
Paar-Kette auf Ziffern 1–9 (0 → 9).
Anschluss an das Paar-Modell / Ketten-Schatten und die 24er-Periode.
-/
namespace GroKetteSelbstKennt

/-- Reduktion auf 1–9 (0 wird 9). -/
def reduziere (n : Nat) : Fin 9 :=
  ⟨(n + 8) % 9, Nat.mod_lt _ (by decide)⟩

theorem reduziere_wie_gedacht (n : Nat) :
    (reduziere n).val = if n % 9 = 0 then 8 else n % 9 - 1 := by
  show (n + 8) % 9 = _
  split <;> omega

/-- Nächster Schritt einer Paar-Kette: (a, b) → (b, a+b reduziert). -/
def schritt (p : Fin 9 × Fin 9) : Fin 9 × Fin 9 :=
  let a := p.1
  let b := p.2
  (b, reduziere (a.val + b.val + 2))  -- +2 weil Fin 0-basiert und 0→9

def wiederholePaar (f : Fin 9 × Fin 9 → Fin 9 × Fin 9) : Nat → Fin 9 × Fin 9 → Fin 9 × Fin 9
  | 0, p => p
  | n + 1, p => wiederholePaar f n (f p)

/-- Jedes Paar kehrt nach spätestens 24 Schritten zurück. -/
theorem spaetestens24 (a b : Fin 9) : wiederholePaar schritt 24 (a, b) = (a, b) := by
  revert a b
  decide

/-- Es gibt Paare, die früher zurückkehren (z. B. Fixpunkte oder kürzere Zyklen). -/
theorem gibtFruehereRueckkehr : ∃ p : Fin 9 × Fin 9, ∃ n : Fin 24, n.val ≠ 0 ∧ wiederholePaar schritt n.val p = p := by
  -- Beispiel: (9,9) ist ein Fixpunkt, denn 9 + 9 = 18 wird wieder 9.
  -- In Fin 9 steht die Ziffer 9 als 8 (Ziffer = Wert + 1).
  exact ⟨(⟨8, by decide⟩, ⟨8, by decide⟩), ⟨1, by decide⟩, by decide, by decide⟩

#print axioms spaetestens24

end GroKetteSelbstKennt
