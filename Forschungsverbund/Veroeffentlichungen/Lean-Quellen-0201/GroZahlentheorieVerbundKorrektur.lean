/- GT-3112: Lean-Prüfentwurf, noch nicht kompiliert.
Collatz, Goldbach, Zwillinge, ABC: abgegrenzte Teilresultate. -/
namespace GroZahlentheorieVerbund

theorem collatz_abstieg (k : Nat) (h : 0 < k) :
    3*k+1 < 4*k+1 := by omega

theorem collatz_anstieg (k : Nat) :
    4*k+3 < 6*k+5 := by omega

theorem spiegel_summe (m d : Nat) (h : d ≤ m) :
    (m-d)+(m+d)=2*m := by omega

theorem zwilling_raster (m : Nat) (h : 1 ≤ m)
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

theorem abc_gemeinsamer_teiler (a b c d : Nat)
    (h : a+b=c) (ha : d ∣ a) (hc : d ∣ c) : d ∣ b := by
  obtain ⟨x,hx⟩ := ha
  obtain ⟨y,hy⟩ := hc
  have he : b = d*y-d*x := by omega
  rw [he, ← Nat.mul_sub_left_distrib]
  exact ⟨y-x,rfl⟩

end GroZahlentheorieVerbund

/- Anschluss: GroWegsaetze.lean, GroDoppelspiegel.lean, GroSpiegelachsen.lean.
Parametrisierung der vorhandenen Spiegelungen; Nat-Domäne x ≤ c.
Originale unverändert; neue Deklarationen noch nicht kompiliert. -/
namespace GroSpiegelAnschluss
def spiegel (c x : Nat) : Nat := c-x
theorem summe (c x : Nat) (h : x ≤ c) : x + spiegel c x = c := by
  unfold spiegel
  omega
theorem rueckweg (c x : Nat) (h : x ≤ c) : spiegel c (spiegel c x) = x := by
  unfold spiegel
  omega
theorem fixpunkt (c x : Nat) (h : x ≤ c) : spiegel c x = x ↔ c = 2*x := by
  unfold spiegel
  omega
theorem goldbach_spiegel (m d : Nat) (h : d ≤ m) :
    spiegel (2*m) (m-d) = m+d := by
  unfold spiegel
  omega
theorem abc_rueckweg (a b c : Nat) (h : a+b=c) :
    spiegel c a = b ∧ spiegel c b = a := by
  unfold spiegel
  omega
#print axioms summe
#print axioms rueckweg
#print axioms fixpunkt
#print axioms goldbach_spiegel
#print axioms abc_rueckweg
end GroSpiegelAnschluss
#print axioms GroZahlentheorieVerbund.collatz_abstieg
#print axioms GroZahlentheorieVerbund.collatz_anstieg
#print axioms GroZahlentheorieVerbund.spiegel_summe
#print axioms GroZahlentheorieVerbund.zwilling_raster
#print axioms GroZahlentheorieVerbund.abc_gemeinsamer_teiler
