/- R-02 | Dennis Christian Großer | https://orcid.org/0009-0001-0727-9505
   Idee Dennis, Ausarbeitung mit ChatGPT. Lean 4.37.1 ohne Mathlib.
   a,b sind benachbarte Kettenglieder. Q ist das Radiusquadrat.
   Die geometrische Interpretation benötigt die positive goldene Wurzel. -/
import Std
namespace GroFuenfeckWachstum
def k : Nat → Int × Int
  | 0 => (2,3)
  | n+1 => let (a,b) := k n; (b,a+b)

theorem bounds (n : Nat) :
    0 < (k n).1 ∧ (k n).1 < (k n).2 ∧ (k n).2 < 2*(k n).1 := by
  induction n with
  | zero => decide
  | succ n ih => simp only [k]; omega

-- Das Paar (u,v) stellt u + (2-φ)v dar.
def coeff (a b : Int) := (a*a+b*b-2*a*b, a*b)
theorem growth (n : Nat) :
    (coeff (k n).1 (k n).2).1 < (coeff (k (n+1)).1 (k (n+1)).2).1 ∧
    (coeff (k n).1 (k n).2).2 < (coeff (k (n+1)).1 (k (n+1)).2).2 := by
  have step (a b : Int) (h : 0 < a ∧ a < b ∧ b < 2*a) :
      (coeff a b).1 < (coeff b (a+b)).1 ∧
      (coeff a b).2 < (coeff b (a+b)).2 := by
    have h1 := Int.mul_pos (show 0 < b by omega) (show 0 < 2*a-b by omega)
    have h2 := Int.mul_pos (show 0 < b by omega) (show 0 < b by omega)
    simp only [coeff]
    grind
  simp only [k]
  exact step _ _ (bounds n)

section
variable {A : Type} [Lean.Grind.CommRing A]
def Q (p x y : A) := x*x+y*y-p*x*y
theorem delta (p a b : A) :
    Q p b (a+b) - Q p a b = b*(2*a-b)+(2-p)*(b*b) := by
  unfold Q
  grind

def R (p : A) (v : A × A) := (v.2,p*v.2-v.1)
theorem isometry (p x y : A) : Q p y (p*y-x) = Q p x y := by
  unfold Q
  grind
theorem half (p : A) (hp : p*p = p+1) (v : A × A) :
    R p (R p (R p (R p (R p v)))) = (-v.1,-v.2) := by
  simp only [R, Prod.mk.injEq]
  constructor <;> grind
def D (p : A) (v : A × A) := R p (R p v)
theorem closure (p : A) (hp : p*p = p+1) (v : A × A) :
    D p (D p (D p (D p (D p v)))) = v := by
  unfold D
  rw [half p hp, half p hp]
  cases v
  simp only [Prod.mk.injEq]
  constructor <;> grind
end
#print axioms bounds
#print axioms growth
#print axioms delta
#print axioms isometry
#print axioms half
#print axioms closure
end GroFuenfeckWachstum
