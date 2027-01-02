import GroZusatzalphabet
import GroUniversalformel
import GroRingentfaltung

/- 02.01.2027 | GT-MAT-UNIVERSAL-SELBST-0201
   Dennis Christian Großer, ORCID 0009-0001-0727-9505; KI-Formalisierung Navi.
   Separate Prüffassung; klassische Arithmetik, keine Neuheitsbehauptung. -/
namespace GroUniversalformelAnschluss

def period (m d : Nat) : Nat := d / Nat.gcd d m

theorem GroPeriodPos (m d : Nat) (hd : 0 < d) : 0 < period m d :=
  Nat.div_gcd_pos_of_pos_left m hd

theorem GroPeriodDvd (m d u : Nat) (hd : 0 < d) :
    period m d ∣ u ↔ d ∣ m*u := by
  unfold period
  exact (Nat.div_dvd_iff_dvd_mul (Nat.gcd_dvd_left d m)
    (Nat.gcd_pos_of_pos_left m hd)).trans Nat.dvd_gcd_mul_iff_dvd_mul

private theorem eqModDiff {x y d : Nat} (h : y ≤ x) :
    x % d = y % d ↔ d ∣ x-y := by
  constructor
  · intro he
    exact Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq he)
  · rintro ⟨k,hk⟩
    have e : x = y + d*k := by omega
    rw [e, Nat.add_mul_mod_self_left]

private theorem orderedPeriod (m d r a b : Nat) (hd : 0 < d) (hb : b ≤ a) :
    (r+m*a)%d = (r+m*b)%d ↔ a%period m d = b%period m d := by
  have h : r+m*b ≤ r+m*a :=
    Nat.add_le_add_left (Nat.mul_le_mul_left m hb) r
  calc
    (r+m*a)%d = (r+m*b)%d ↔ d ∣ (r+m*a)-(r+m*b) := eqModDiff h
    _ ↔ d ∣ m*(a-b) := by rw [Nat.add_sub_add_left, Nat.mul_sub]
    _ ↔ period m d ∣ a-b := (GroPeriodDvd m d (a-b) hd).symm
    _ ↔ a%period m d = b%period m d := (eqModDiff hb).symm

theorem GroPeriodEq (m d r a b : Nat) (hd : 0 < d) :
    (r+m*a)%d = (r+m*b)%d ↔ a%period m d = b%period m d := by
  rcases Nat.le_total b a with h|h
  · exact orderedPeriod m d r a b hd h
  · constructor
    · intro he
      exact ((orderedPeriod m d r b a hd h).mp he.symm).symm
    · intro he
      exact ((orderedPeriod m d r b a hd h).mpr he.symm).symm

-- H = bekannte Phase; Q = gesuchte Restklasse; C = Zusatzalphabet.
-- Für m,t,d > 0, kanonischer Index in Fin(m*t).
theorem GroRingFaserMinimum (m t d z : Nat)
    (hm : 0 < m) (ht : 0 < t) (hd : 0 < d) :
    (∃ C : Fin (m*t) → Fin z,
      GroAlphabet.Erhaelt (fun (i : Fin (m*t)) => i.val%m)
        (fun i => i.val%d) C) ↔ min t (period m d) ≤ z := by
  let M := min t (period m d)
  have hMt : M ≤ t := Nat.min_le_left _ _
  have hMp : M ≤ period m d := Nat.min_le_right _ _
  have hpos : 0 < M := by
    have hp := GroPeriodPos m d hd
    dsimp [M]
    omega
  constructor
  · rintro ⟨C,hC⟩
    let ein (i : Fin M) : Fin (m*t) :=
      ⟨m*i.val, Nat.mul_lt_mul_of_pos_left (Nat.lt_of_lt_of_le i.isLt hMt) hm⟩
    let f (i : Fin M) : Fin z := C (ein i)
    apply GroAlphabet.GroFinSchranke f
    intro a b he
    apply Fin.ext
    have hr : (ein a).val%m = (ein b).val%m := by simp [ein]
    have hq := hC (ein a) (ein b) hr he
    have hx : (0+m*a.val)%d = (0+m*b.val)%d := by
      simpa [ein] using hq
    have e := (GroPeriodEq m d 0 a.val b.val hd).mp hx
    simpa only [Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le a.isLt hMp),
      Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le b.isLt hMp)] using e
  · intro hz
    let code (i : Fin (m*t)) : Fin z :=
      ⟨(i.val/m)%M, Nat.lt_of_lt_of_le (Nat.mod_lt _ hpos) hz⟩
    refine ⟨code,?_⟩
    intro a b hr hc
    change a.val%m = b.val%m at hr
    have hmod : (a.val/m)%M = (b.val/m)%M := congrArg Fin.val hc
    have ha : a.val/m < t :=
      (Nat.div_lt_iff_lt_mul hm).mpr (by rw [Nat.mul_comm t m]; exact a.isLt)
    have hb : b.val/m < t :=
      (Nat.div_lt_iff_lt_mul hm).mpr (by rw [Nat.mul_comm t m]; exact b.isLt)
    have hp : (a.val/m)%period m d = (b.val/m)%period m d := by
      by_cases htp : t ≤ period m d
      · have hM : M=t := Nat.min_eq_left htp
        rw [hM,Nat.mod_eq_of_lt ha,Nat.mod_eq_of_lt hb] at hmod
        rw [hmod]
      · have hM : M=period m d := Nat.min_eq_right (by omega)
        rwa [hM] at hmod
    change a.val%d = b.val%d
    calc
      a.val%d = (a.val%m + m*(a.val/m))%d :=
        congrArg (·%d) (Nat.mod_add_div a.val m).symm
      _ = (b.val%m + m*(b.val/m))%d := by
        rw [hr]
        exact (GroPeriodEq m d (b.val%m) (a.val/m) (b.val/m) hd).mpr hp
      _ = b.val%d := congrArg (·%d) (Nat.mod_add_div b.val m)

theorem GroRingLaenge (k j : Nat) (hj : j ≤ k) :
    24*3^k = (24*3^j)*3^(k-j) := by
  have h : j+(k-j)=k := by omega
  calc
    24*3^k = 24*3^(j+(k-j)) := by rw [h]
    _ = (24*3^j)*3^(k-j) := by rw [Nat.pow_add,Nat.mul_assoc]

theorem GroRingEbenenMinimum (k j d z : Nat) (hj : j ≤ k) (hd : 0 < d) :
    (∃ C : Fin (24*3^k) → Fin z,
      GroAlphabet.Erhaelt (fun (i : Fin (24*3^k)) => i.val%(24*3^j))
        (fun i => i.val%d) C) ↔
      min (3^(k-j)) (d / Nat.gcd (24*3^j) d) ≤ z := by
  rw [GroRingLaenge k j hj, Nat.gcd_comm (24*3^j) d]
  exact GroRingFaserMinimum (24*3^j) (3^(k-j)) d z
    (Nat.mul_pos (by decide) (Nat.pow_pos (by decide)))
    (Nat.pow_pos (by decide)) hd

-- Alte qZ-Schnittstelle: prüfen, nicht stillschweigend ändern.
open GroUniversalformel

def ersterFehler : Nat := 2*10^22-1

theorem GroQuersummeBreite (k e n : Nat) (hn : n < 2*10^k) :
    qsF (k+1+e) n ≤ 9*k+1 := by
  induction k generalizing n with
  | zero =>
    have h : n ≤ 1 := by
      simp only [Nat.pow_zero,Nat.mul_one] at hn
      omega
    rw [GroFest _ _ (by omega) (by omega)]
    omega
  | succ k ih =>
    by_cases h0 : n=0
    · subst n
      simp [GroQsFNull]
    · have hq : n/10 < 2*10^k := by
        rw [Nat.pow_succ] at hn
        omega
      have hb := ih (n/10) hq
      rw [show k+1+1+e=k+1+e+1 by omega,GroQsFSchritt,ite_eq_right h0]
      omega

theorem GroQuersummeStrikt (k e n : Nat) (hn : n < 2*10^k-1) :
    qsF (k+1+e) n ≤ 9*k := by
  induction k generalizing n with
  | zero =>
    have h : n=0 := by
      simp only [Nat.pow_zero,Nat.mul_one] at hn
      omega
    subst n
    simp [GroQsFNull]
  | succ k ih =>
    by_cases h0 : n=0
    · subst n
      simp [GroQsFNull]
    · rw [show k+1+1+e=k+1+e+1 by omega,GroQsFSchritt,ite_eq_right h0]
      by_cases h9 : n%10=9
      · have hq : n/10 < 2*10^k-1 := by
          rw [Nat.pow_succ] at hn
          omega
        have hb := ih (n/10) hq
        omega
      · have hq : n/10 < 2*10^k := by
          rw [Nat.pow_succ] at hn
          omega
        have hb := GroQuersummeBreite k e (n/10) hq
        omega

theorem GroVorErstemFehler (n : Nat) (hn : 0 < n) (hb : n < ersterFehler) :
    qZ n = GroRingentfaltung.D n := by
  have hA : qsF 40 n ≤ 198 := GroQuersummeStrikt 22 17 n hb
  have hB : qsF 40 (qsF 40 n) ≤ 18 :=
    GroQuersummeStrikt 2 37 (qsF 40 n) (by omega)
  have hC : qsF 40 (qsF 40 (qsF 40 n)) ≤ 9 :=
    GroQuersummeStrikt 1 38 (qsF 40 (qsF 40 n)) (by omega)
  have cap : n < 10^40 := Nat.lt_trans hb (by decide)
  have p1 := GroPositiv 40 n hn cap
  have p2 := GroPositiv 40 (qsF 40 n) p1 (by omega)
  have p3 := GroPositiv 40 (qsF 40 (qsF 40 n)) p2 (by omega)
  have e1 := GroRestNeun 40 n cap
  have e2 := GroRestNeun 40 (qsF 40 n) (by omega)
  have e3 := GroRestNeun 40 (qsF 40 (qsF 40 n)) (by omega)
  unfold qZ GroRingentfaltung.D
  omega

theorem GroErsterFehler :
    qZ ersterFehler = 10 ∧ GroRingentfaltung.D ersterFehler = 1 := by decide

theorem GroNullKonvention : qZ 0 = 0 ∧ GroRingentfaltung.D 0 = 9 := by decide

#print axioms GroPeriodPos
#print axioms GroPeriodDvd
#print axioms eqModDiff
#print axioms orderedPeriod
#print axioms GroPeriodEq
#print axioms GroRingFaserMinimum
#print axioms GroRingLaenge
#print axioms GroRingEbenenMinimum
#print axioms GroQuersummeBreite
#print axioms GroQuersummeStrikt
#print axioms GroVorErstemFehler
#print axioms GroErsterFehler
#print axioms GroNullKonvention

end GroUniversalformelAnschluss
