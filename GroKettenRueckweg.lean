/- 30.12.2026 | GT-MAT-SECHS-MODULPRUEFUNG-3012
Dennis Christian Großer, ORCID 0009-0001-0727-9505
GroTeck Hausmeisterservice / KiBi Spezial | KI-Ausarbeitung Navi
Algebraische Teilidentitäten und Fin3/Fin9-Gegenprobe zur Ringdarstellung.
Die allgemeine arithmetische Matrixhebung und das vollständige
Eindeutigkeitskriterium für beliebige 3^k bleiben separat schriftlich bewiesen.
-/
namespace GroKettenRueckweg

def I (a b : Int) : Int := b*b - a*b - a*a

theorem GroCassiniSchritt (a b : Int) : I b (a+b) = - I a b := by
  unfold I
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm b a]
  omega

theorem GroQuotientenKreuzprodukt (a b : Int) :
    a*(a+b)-b*b = -I a b := by
  unfold I
  simp only [Int.mul_add]
  omega

theorem GroDifferenzFaktor (a b c : Int) :
    I a c - I a b = (c-b)*(c+b-a) := by
  unfold I
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add,
    Int.mul_comm b c, Int.mul_comm c a, Int.mul_comm b a]
  omega

-- Die singuläre Phase hat horizontale Verschiebung null und
-- vertikale Verschiebung ungleich null im Matrixrest modulo drei.
theorem GroSingulaereHebung :
    ∀ a b : Fin 3, (a ≠ 0 ∨ b ≠ 0) → 2*b-a = 0 →
      a+b = 0 ∧ a+2*b ≠ 0 := by decide

def I9 (a b : Fin 9) : Fin 9 := b*b-a*b-a*a
def sicht9 (a b : Fin 9) : Fin 9 × Fin 9 × Nat :=
  (a,I9 a b,b.val % 3)

theorem GroNeunDreiUrbilder :
    sicht9 8 4 = sicht9 8 7 ∧ sicht9 8 7 = sicht9 8 1 ∧
      (4 : Fin 9) ≠ 7 ∧ (7 : Fin 9) ≠ 1 ∧ (4 : Fin 9) ≠ 1 := by decide

#print axioms GroCassiniSchritt
#print axioms GroQuotientenKreuzprodukt
#print axioms GroDifferenzFaktor
#print axioms GroSingulaereHebung
#print axioms GroNeunDreiUrbilder
end GroKettenRueckweg
