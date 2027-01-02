/- GT-3112: Lean-Prüfentwurf, noch nicht kompiliert.
Collatz, Goldbach, Zwillinge, ABC: abgegrenzte Teilresultate. -/
namespace GroZahlentheorieVerbund

def collatzStep (n : Nat) : Nat := if n % 2 = 0 then n / 2 else 3*n+1

theorem collatz_strict_descent_residue_one_mod_four (k : Nat) (h : 0 < k) :
    collatzStep (collatzStep (collatzStep (4*k+1))) = 3*k+1 ∧
    3*k+1 < 4*k+1 := by
  have hodd : (4*k+1)%2 ≠ 0 := by omega
  have h1 : collatzStep (4*k+1) = 12*k+4 := by
    simp only [collatzStep, ite_eq_right hodd]
    omega
  have heven : (12*k+4)%2 = 0 := by omega
  have h2 : collatzStep (12*k+4) = 6*k+2 := by
    simp only [collatzStep, ite_eq_left heven]
    omega
  have heven2 : (6*k+2)%2 = 0 := by omega
  have h3 : collatzStep (6*k+2) = 3*k+1 := by
    simp only [collatzStep, ite_eq_left heven2]
    omega
  rw [h1, h2, h3]
  omega

theorem collatz_strict_increase_residue_three_mod_four (k : Nat) :
    collatzStep (collatzStep (4*k+3)) = 6*k+5 ∧
    4*k+3 < 6*k+5 := by
  have hodd : (4*k+3)%2 ≠ 0 := by omega
  have h1 : collatzStep (4*k+3) = 12*k+10 := by
    simp only [collatzStep, ite_eq_right hodd]
    omega
  have heven : (12*k+10)%2 = 0 := by omega
  have h2 : collatzStep (12*k+10) = 6*k+5 := by
    simp only [collatzStep, ite_eq_left heven]
    omega
  rw [h1, h2]
  omega

theorem symmetric_decomposition_sum (m d : Nat) (h : d ≤ m) :
    (m-d)+(m+d)=2*m := by omega

theorem twin_prime_midpoint_residue_condition (m : Nat) (h : 1 ≤ m)
    (ha : (m-1)%2=1) (hb : (m-1)%3≠0)
    (hc : (m+1)%3≠0) : m%6=0 := by
  let q := m / 6
  have hdecomp : m = 6*q + m%6 := by
    dsimp [q]
    omega
  have hbound : m%6 < 6 := Nat.mod_lt _ (by decide)
  have cases6 : m%6=0 ∨ m%6=1 ∨ m%6=2 ∨ m%6=3 ∨ m%6=4 ∨ m%6=5 := by
    omega
  rcases cases6 with h0 | h1 | h2 | h3 | h4 | h5
  · exact h0
  · have e : m-1=6*q := by omega
    rw [e] at ha
    omega
  · have e : m+1=6*q+3 := by omega
    rw [e] at hc
    omega
  · have e : m-1=6*q+2 := by omega
    rw [e] at ha
    omega
  · have e : m-1=6*q+3 := by omega
    rw [e] at hb
    omega
  · have e : m-1=6*q+4 := by omega
    rw [e] at ha
    omega

theorem divisor_of_sum_and_summand_divides_other (a b c d : Nat)
    (h : a+b=c) (ha : d ∣ a) (hc : d ∣ c) : d ∣ b := by
  have hb : c - a = b := by omega
  rw [← hb]
  exact Nat.dvd_sub hc ha

#print axioms collatz_strict_descent_residue_one_mod_four
#print axioms collatz_strict_increase_residue_three_mod_four
#print axioms symmetric_decomposition_sum
#print axioms twin_prime_midpoint_residue_condition
#print axioms divisor_of_sum_and_summand_divides_other
end GroZahlentheorieVerbund

/- Anschluss: GroWegsaetze.lean, GroDoppelspiegel.lean, GroSpiegelachsen.lean.
Parametrisierung der vorhandenen Spiegelungen; Nat-Domäne x ≤ c.
Originale unverändert; neue Deklarationen noch nicht kompiliert. -/
namespace GroSpiegelAnschluss
def spiegel (c x : Nat) : Nat := c-x
theorem reflection_sum_invariance (c x : Nat) (h : x ≤ c) : x + spiegel c x = c := by
  unfold spiegel
  omega
theorem reflection_involution (c x : Nat) (h : x ≤ c) : spiegel c (spiegel c x) = x := by
  unfold spiegel
  omega
theorem reflection_fixed_point_criterion (c x : Nat) (h : x ≤ c) : spiegel c x = x ↔ c = 2*x := by
  unfold spiegel
  omega
theorem goldbach_symmetric_decomposition (m d : Nat) (h : d ≤ m) :
    spiegel (2*m) (m-d) = m+d := by
  unfold spiegel
  omega
theorem additive_complement_reconstruction (a b c : Nat) (h : a+b=c) :
    spiegel c a = b ∧ spiegel c b = a := by
  unfold spiegel
  omega
#print axioms reflection_sum_invariance
#print axioms reflection_involution
#print axioms reflection_fixed_point_criterion
#print axioms goldbach_symmetric_decomposition
#print axioms additive_complement_reconstruction
end GroSpiegelAnschluss
