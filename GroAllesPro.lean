
/- ================= Einheit: GroGoldenerBlitz ================= -/

namespace GroGoldenerBlitz

def Zustand : Type := Bool

def aufwand : Zustand → Nat
  | true => 0
  | false => 1

def bestaetige (_z : Zustand) : Zustand := true

def wiederhole : Nat → Zustand → Zustand
  | 0, z => z
  | n + 1, z => bestaetige (wiederhole n z)

def wartet (_n : Nat) (z : Zustand) : Zustand := z

def direkt : Bool → Zustand → Option Nat
  | true, _z => none
  | false, z => some (aufwand z)

def umweg (_z : Zustand) : Option Nat := some 2

theorem GroBlitzStartetOffen : aufwand false = 1 := rfl

theorem GroErsterWegMachtKostenlos (z : Zustand) : aufwand (bestaetige z) = 0 := rfl

theorem GroBestaetigtBleibt (n : Nat) (z : Zustand) :
    wiederhole n (bestaetige z) = bestaetige z := by
  induction n with
  | zero => rfl
  | succ _n _ih => simp only [wiederhole, bestaetige]; rfl

theorem GroSpeicher (n : Nat) (z : Zustand) :
    aufwand (wiederhole n (bestaetige z)) = 0 := by
  rw [GroBestaetigtBleibt]
  rfl

theorem GroOhneWegKeinLernen (n : Nat) (z : Zustand) : aufwand (wartet n z) = aufwand z := rfl

theorem GroWiderspruchSperrt (z : Zustand) : direkt true z = none := rfl

theorem GroUmwegBleibtTeurer (z : Zustand) : (2 : Nat) > aufwand z := by
  cases z <;> decide

theorem GroUmwegErsatz (z : Zustand) : direkt true z = none ∧ umweg z = some 2 := by
  exact ⟨rfl, rfl⟩

end GroGoldenerBlitz

/- ================= Einheit: GroKugel ================= -/

namespace GroKugel

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 9

def S (x : Nat) : Nat := 10 - x

def kugel : Nat := 5

theorem GroKugelLiegtAufDerMitte : kugel = 5 := rfl

theorem GroKugelRuht : S kugel = kugel := by
  unfold kugel S
  omega

theorem GroKugelEinzigeRuhestelle (x : Nat) (_h : raum x) (h : S x = x) :
    x = kugel := by
  unfold raum kugel S at *
  omega

theorem GroWeiteLinks (x : Nat) (_h : raum x) (h : x ≤ kugel) :
    kugel - x = S x - kugel := by
  unfold raum kugel S at *
  omega

theorem GroWeiteRechts (x : Nat) (_h : raum x) (h : kugel ≤ x) :
    x - kugel = kugel - S x := by
  unfold raum kugel S at *
  omega

theorem GroUeberDieKugel (x : Nat) (_h : raum x) :
    (x ≤ kugel ∧ kugel ≤ S x) ∨ (S x ≤ kugel ∧ kugel ≤ x) := by
  unfold raum kugel S at *
  omega

theorem GroKugelInDerMitte (x : Nat) (_h : raum x) : S x + x = 2 * kugel := by
  unfold raum kugel S at *
  omega

theorem GroAnkunft (x : Nat) (h : raum x) : S x = x ↔ x = kugel := by
  unfold raum kugel S at *
  omega

end GroKugel

/- ================= Einheit: GroLuopan ================= -/

namespace GroLuopan

abbrev weg : Type := List Nat

def wurzel : weg := []

def GroRueckweg (p : weg) : weg := p.reverse

def verbinde (a b : weg) : weg := a ++ b.reverse

def halt (k : Nat) (p : weg) : weg := p.take k

theorem GroWurzelBleibt : GroRueckweg wurzel = wurzel := rfl

theorem GroRueckwegDesRueckwegs (p : weg) : GroRueckweg (GroRueckweg p) = p := by
  simp [GroRueckweg]

theorem GroGleicheLaenge (p : weg) : (GroRueckweg p).length = p.length := by
  simp [GroRueckweg]

theorem GroRueckwegVerbindung (a b : weg) : GroRueckweg (verbinde a b) = verbinde b a := by
  simp [GroRueckweg, verbinde]

theorem GroRundweg (p : weg) : GroRueckweg (verbinde p p) = verbinde p p := by
  simp [GroRueckweg, verbinde]

theorem GroTeilungGanz (k : Nat) (p : weg) : halt k p ++ p.drop k = p := by
  simp [halt]

theorem GroHaltIstWeg (k : Nat) (p : weg) : GroRueckweg (halt k p) = (halt k p).reverse := rfl

end GroLuopan

/- ================= Einheit: GroPositionen ================= -/

namespace GroPositionen

def fibIt : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | k + 1, a, b => fibIt k b (a + b)

def fib (k : Nat) : Nat := fibIt k 0 1

theorem GroSchritt (k a b : Nat) : fibIt (k + 1) a b = fibIt k b (a + b) := rfl

theorem GroKette (k : Nat) : ∀ a b : Nat, fibIt (k + 2) a b = fibIt (k + 1) a b + fibIt k a b := by
  induction k with
  | zero =>
    intro a b
    simp only [fibIt, Nat.add_comm]
  | succ k ih =>
    intro a b
    have st1 : fibIt (k + 1 + 2) a b = fibIt (k + 2) b (a + b) := rfl
    rw [st1, ih b (a + b), GroSchritt (k + 1) a b, GroSchritt k a b]

theorem GroDreier (n : Nat) : fib (n + 2) = fib (n + 1) + fib n := GroKette n 0 1

theorem GroKettePositiv (n : Nat) (h : 0 < n) : 0 < fib n := by
  induction n with
  | zero => omega
  | succ m ih =>
    cases m with
    | zero => decide
    | succ p =>
      have e : fib (p + 1 + 1) = fib (p + 1) + fib p := GroDreier p
      have h1 : 0 < fib (p + 1) := ih (by omega)
      omega

theorem GroKetteWaechst (m : Nat) (h : 2 ≤ m) : fib m < fib (m + 1) := by
  induction m with
  | zero => omega
  | succ m _ =>
    have e : fib (m + 1 + 1) = fib (m + 1) + fib m := GroDreier m
    have h1 : 1 ≤ fib m := GroKettePositiv m (by omega)
    omega

theorem GroKetteWeniger : ∀ a b : Nat, 2 ≤ a → a < b → fib a < fib b := by
  intro a b
  induction b with
  | zero => intro _ hb; omega
  | succ b ih =>
    intro ha hab
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hab) with hlt | heq
    · exact Nat.lt_trans (ih ha hlt) (GroKetteWaechst b (by omega))
    · subst heq; exact GroKetteWaechst a ha

theorem GroKetteEindeutig (a b : Nat) (ha : 2 ≤ a) (hb : 2 ≤ b) (h : fib a = fib b) : a = b := by
  rcases Nat.lt_trichotomy a b with hlt | heq | hgt
  · exact absurd h (Nat.ne_of_lt (GroKetteWeniger a b ha hlt))
  · exact heq
  · exact absurd h (Nat.ne_of_gt (GroKetteWeniger b a hb hgt))

def stuecke : Nat → List Nat
  | 0 => []
  | 1 => []
  | 2 => []
  | 3 => [1]
  | 4 => [2]
  | m + 5 => fib (m + 4) :: stuecke (m + 3)

theorem GroSummeUngerade (k : Nat) : (stuecke (2 * k + 3)).sum + 1 = fib (2 * k + 3) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    have e : fib (2 * k + 5) = fib (2 * k + 4) + fib (2 * k + 3) := GroDreier (2 * k + 3)
    rw [h, hstep, List.sum_cons]
    omega

theorem GroSummeGerade (k : Nat) : (stuecke (2 * k + 4)).sum + 1 = fib (2 * k + 4) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    have e : fib (2 * k + 6) = fib (2 * k + 5) + fib (2 * k + 4) := GroDreier (2 * k + 4)
    rw [h, hstep, List.sum_cons]
    omega

theorem GroLaengeUngerade (k : Nat) : (stuecke (2 * k + 3)).length = k + 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    rw [h, hstep, List.length_cons, ih]

theorem GroLaengeGerade (k : Nat) : (stuecke (2 * k + 4)).length = k + 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    rw [h, hstep, List.length_cons, ih]

theorem GroEndeUngerade (k : Nat) : ∃ v : List Nat, stuecke (2 * k + 3) = v ++ [1] := by
  induction k with
  | zero => exact ⟨[], rfl⟩
  | succ k ih =>
    obtain ⟨v, hv⟩ := ih
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    refine ⟨fib (2 * k + 4) :: v, ?_⟩
    rw [h, hstep, hv, List.cons_append]

theorem GroEndeGerade (k : Nat) : ∃ v : List Nat, stuecke (2 * k + 4) = v ++ [2] := by
  induction k with
  | zero => exact ⟨[], rfl⟩
  | succ k ih =>
    obtain ⟨v, hv⟩ := ih
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    refine ⟨fib (2 * k + 5) :: v, ?_⟩
    rw [h, hstep, hv, List.cons_append]

theorem GroGliederUngerade (k : Nat) : ∀ x ∈ stuecke (2 * k + 3), ∃ i, x = fib (2 * i + 2) ∧ i ≤ k := by
  induction k with
  | zero =>
    intro x hx
    have h3 : stuecke 3 = [1] := rfl
    rw [h3] at hx
    rcases List.mem_cons.mp hx with hx1 | hx'
    · subst hx1
      exact ⟨0, by decide, by omega⟩
    · simp at hx'
  | succ k ih =>
    intro x hx
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    rw [h, hstep] at hx
    rcases List.mem_cons.mp hx with rfl | hx'
    · exact ⟨k + 1, rfl, by omega⟩
    · obtain ⟨i, hi, hle⟩ := ih x hx'
      exact ⟨i, hi, Nat.le_trans hle (Nat.le_succ k)⟩

theorem GroGliederGerade (k : Nat) : ∀ x ∈ stuecke (2 * k + 4), ∃ i, x = fib (2 * i + 3) ∧ i ≤ k := by
  induction k with
  | zero =>
    intro x hx
    have h4 : stuecke 4 = [2] := rfl
    rw [h4] at hx
    rcases List.mem_cons.mp hx with hx1 | hx'
    · subst hx1
      exact ⟨0, by decide, by omega⟩
    · simp at hx'
  | succ k ih =>
    intro x hx
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    rw [h, hstep] at hx
    rcases List.mem_cons.mp hx with rfl | hx'
    · exact ⟨k + 1, rfl, by omega⟩
    · obtain ⟨i, hi, hle⟩ := ih x hx'
      exact ⟨i, hi, Nat.le_trans hle (Nat.le_succ k)⟩

def schatten (n : Nat) : Nat := fib (n + 2) - 1

theorem GroPositionEindeutig (x y : Nat) (hx : 1 ≤ x) (hy : 1 ≤ y)
    (h : schatten x = schatten y) : x = y := by
  unfold schatten at h
  have hpx : 1 ≤ fib (x + 2) := GroKettePositiv _ (by omega)
  have hpy : 1 ≤ fib (y + 2) := GroKettePositiv _ (by omega)
  have h2 : fib (x + 2) = fib (y + 2) := by omega
  have h3 := GroKetteEindeutig (x + 2) (y + 2) (by omega) (by omega) h2
  omega

theorem GroPositionsformelUngerade (k : Nat) :
    schatten (2 * k + 1) = (stuecke (2 * k + 1 + 2)).sum
      ∧ (stuecke (2 * k + 1 + 2)).length = (2 * k + 1 + 1) / 2
      ∧ 2 * k + 1 = 2 * (stuecke (2 * k + 1 + 2)).length - 1 := by
  have h : 2 * k + 1 + 2 = 2 * k + 3 := by omega
  rw [h]
  refine ⟨?_, ?_, ?_⟩
  · unfold schatten
    rw [h]
    have hs := GroSummeUngerade k
    omega
  · rw [GroLaengeUngerade k]; omega
  · rw [GroLaengeUngerade k]; omega

theorem GroPositionsformelGerade (k : Nat) :
    schatten (2 * k + 2) = (stuecke (2 * k + 2 + 2)).sum
      ∧ (stuecke (2 * k + 2 + 2)).length = (2 * k + 2 + 1) / 2
      ∧ 2 * k + 2 = 2 * (stuecke (2 * k + 2 + 2)).length := by
  have h : 2 * k + 2 + 2 = 2 * k + 4 := by omega
  rw [h]
  refine ⟨?_, ?_, ?_⟩
  · unfold schatten
    rw [h]
    have hs := GroSummeGerade k
    omega
  · rw [GroLaengeGerade k]; omega
  · rw [GroLaengeGerade k]; omega

theorem GroPositionsformel (n : Nat) (h : 1 ≤ n) :
    schatten n = (stuecke (n + 2)).sum
      ∧ (stuecke (n + 2)).length = (n + 1) / 2
      ∧ (n % 2 = 1 → n = 2 * (stuecke (n + 2)).length - 1)
      ∧ (n % 2 = 0 → n = 2 * (stuecke (n + 2)).length) := by
  obtain ⟨k, hk⟩ : ∃ k, n = 2 * k + 1 ∨ n = 2 * k + 2 := by
    rcases Nat.mod_two_eq_zero_or_one n with hm | hm
    · exact ⟨n / 2 - 1, Or.inr (by omega)⟩
    · exact ⟨(n - 1) / 2, Or.inl (by omega)⟩
  rcases hk with rfl | rfl
  · have hp := GroPositionsformelUngerade k
    refine ⟨hp.1, hp.2.1, ?_, ?_⟩
    · intro _; exact hp.2.2
    · intro h0; omega
  · have hp := GroPositionsformelGerade k
    refine ⟨hp.1, hp.2.1, ?_, ?_⟩
    · intro h1; omega
    · intro _; exact hp.2.2

theorem GroUmlauftakt (n : Nat) (h : 1 ≤ n) :
    (stuecke (n + 2 + 24)).length = (stuecke (n + 2)).length + 12 := by
  obtain ⟨k, hk⟩ : ∃ k, n = 2 * k + 1 ∨ n = 2 * k + 2 := by
    rcases Nat.mod_two_eq_zero_or_one n with hm | hm
    · exact ⟨n / 2 - 1, Or.inr (by omega)⟩
    · exact ⟨(n - 1) / 2, Or.inl (by omega)⟩
  rcases hk with rfl | rfl
  · rw [show 2 * k + 1 + 2 + 24 = 2 * (k + 12) + 1 + 2 from by omega,
      GroLaengeUngerade (k + 12), GroLaengeUngerade k]
  · rw [show 2 * k + 2 + 2 + 24 = 2 * (k + 12) + 2 + 2 from by omega,
      GroLaengeGerade (k + 12), GroLaengeGerade k]

/- ===== Die Gegenproben aus der Notiz ===== -/

theorem GroProbe232 : stuecke 13 = [144, 55, 21, 8, 3, 1] := by decide

theorem GroProbe376 : stuecke 14 = [233, 89, 34, 13, 5, 2] := by decide

theorem GroProbeRundreise :
    (List.range 24).map (fun i =>
      if (i + 1) % 2 = 1 then 2 * (stuecke (i + 3)).length - 1
      else 2 * (stuecke (i + 3)).length) =
      (List.range 24).map (fun i => i + 1) := by decide

end GroPositionen

/- ================= Einheit: GroRingpruefung ================= -/

namespace GroRingpruefung

def zsF : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => if n = 0 then 0 else n % 10 + zsF k (n / 10)

def q (n : Nat) : Nat := zsF 40 (zsF 40 (zsF 40 n))

def ring : Nat → Nat
  | 0 => 2 | 1 => 3 | 2 => 5 | 3 => 8 | 4 => 4 | 5 => 3 | 6 => 7 | 7 => 1
  | 8 => 8 | 9 => 9 | 10 => 8 | 11 => 8 | 12 => 7 | 13 => 6 | 14 => 4 | 15 => 1
  | 16 => 5 | 17 => 6 | 18 => 2 | 19 => 8 | 20 => 1 | 21 => 9 | 22 => 1 | 23 => 1
  | _ => 0

theorem GroRing24 :
    (List.range 24).all (fun i =>
      ring ((i + 2) % 24) = q (ring i + ring ((i + 1) % 24))) = true := by rfl

theorem GroVierPaare :
    (List.range 64).filter (fun k =>
      q (k / 8 + 2 + (k % 8 + 2)) = q ((k / 8 + 2) * (k % 8 + 2))) = [0, 12, 30, 33, 51, 63] := by rfl

def treffer (k : Nat) : Nat :=
  ((List.range 24).filter (fun i =>
    q (ring i + ring ((i + k) % 24)) = q (ring i * ring ((i + k) % 24)))).length

theorem GroDrehTabelle :
    (List.range 24).map treffer =
      [4, 1, 0, 1, 0, 1, 3, 1, 4, 1, 0, 1, 6, 1, 0, 1, 4, 1, 3, 1, 0, 1, 0, 1] := by rfl

def wert (p d : Nat) : Nat :=
  let l := ring ((p + d) % 24)
  let r := ring ((p + 24 - d) % 24)
  if l = r then 0 else if l + r = 9 then 1 else 2

def achse_ok (p : Nat) : Bool :=
  (List.range 11).all (fun d => wert p (d + 1) != 2)

theorem GroAchsen :
    (List.range 12).filter achse_ok = [3, 9] := by rfl

theorem GroAchsenPhase :
    (List.range 11).map (fun d => wert 3 (d + 1)) = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] := by rfl

def fibIt : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | k + 1, a, b => fibIt k b (a + b)

def fib (k : Nat) : Nat := fibIt k 0 1

theorem GroSchritt (k a b : Nat) : fibIt (k + 1) a b = fibIt k b (a + b) := rfl

theorem GroKette (k : Nat) : ∀ a b : Nat, fibIt (k + 2) a b = fibIt (k + 1) a b + fibIt k a b := by
  induction k with
  | zero =>
    intro a b
    simp only [fibIt, Nat.add_comm]
  | succ k ih =>
    intro a b
    have st1 : fibIt (k + 1 + 2) a b = fibIt (k + 2) b (a + b) := rfl
    rw [st1, ih b (a + b), GroSchritt (k + 1) a b, GroSchritt k a b]

theorem GroSchattenProbe :
    (List.range 49).filter (fun k =>
      q (fib (k + 3) + 1) = q (fib (k + 4) - 1)) = [1, 19, 25, 43] := by rfl

theorem GroZsFNull (k : Nat) : zsF k 0 = 0 := by cases k <;> simp [zsF]

theorem GroZsFSchritt (k n : Nat) : zsF (k + 1) n = if n = 0 then 0 else n % 10 + zsF k (n / 10) := rfl

theorem GroZehnRest (t r : Nat) : (t % 9 + r) % 9 = (10 * t + r) % 9 := by
  simp [Nat.add_mod, Nat.mul_mod]

theorem GroNeunZerlegung (n : Nat) : n % 9 = ((n / 10) % 9 + (n % 10) % 9) % 9 := by
  have h1 : n % 9 = (10 * (n / 10) + n % 10) % 9 := by
    congr 1
    omega
  rw [h1]
  simp [Nat.add_mod, Nat.mul_mod]

theorem GroZsRestNeun : ∀ (k n : Nat), n < 10 ^ k → (zsF k n) % 9 = n % 9 := by
  intro k
  induction k with
  | zero =>
    intro n h
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [GroZsFNull]
  | succ k ih =>
    intro n h
    rw [Nat.pow_succ] at h
    have hd : n / 10 < 10 ^ k := by omega
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroZsFNull]
    · rw [GroZsFSchritt, ite_eq_right hn0, Nat.add_mod, ih _ hd, GroNeunZerlegung n]
      simp [Nat.add_comm]

theorem GroZsFest (k n : Nat) (_h : 0 < k) (hy : n ≤ 9) : zsF k n = n := by
  cases k with
  | zero => omega
  | succ k =>
    cases n with
    | zero => rw [GroZsFNull]
    | succ m =>
      rw [GroZsFSchritt, ite_eq_right (by omega : ¬(m + 1 = 0))]
      have h1 : (m + 1) % 10 = m + 1 := by omega
      have h2 : (m + 1) / 10 = 0 := by omega
      rw [h1, h2, GroZsFNull]

theorem GroZsHoechstens : ∀ (d k n : Nat), n < 10 ^ d → d ≤ k → zsF k n ≤ 9 * d := by
  intro d
  induction d with
  | zero =>
    intro k n h _
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [GroZsFNull]
    omega
  | succ d ih =>
    intro k n h hk
    obtain ⟨m, hm⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    subst hm
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroZsFNull]
      omega
    · rw [GroZsFSchritt, ite_eq_right hn0]
      rw [Nat.pow_succ] at h
      have hd : n / 10 < 10 ^ d := by omega
      have hih := ih m (n / 10) hd (by omega)
      omega

theorem GroZsPositiv : ∀ (k n : Nat), 0 < n → n < 10 ^ k → 0 < zsF k n := by
  intro k
  induction k with
  | zero =>
    intro n h _
    omega
  | succ k ih =>
    intro n h1 h2
    rw [Nat.pow_succ] at h2
    by_cases hn0 : n = 0
    · omega
    · rw [GroZsFSchritt, ite_eq_right hn0]
      by_cases hr : n % 10 = 0
      · have ha : 0 < n / 10 := by omega
        have hb := ih (n / 10) (by omega) (by omega)
        omega
      · omega

theorem GroNeunerprobe (n : Nat) (hn : 0 < n) (hb : n < 100000000000) :
    q n = (n - 1) % 9 + 1 := by
  unfold q
  have p11 : (10 : Nat) ^ 11 = 100000000000 := rfl
  have p40 : (10 : Nat) ^ 40 = 10000000000000000000000000000000000000000 := rfl
  have e1 : (zsF 40 n) % 9 = n % 9 := GroZsRestNeun 40 n (by omega)
  have b1 : zsF 40 n ≤ 99 := GroZsHoechstens 11 40 n (by omega) (by omega)
  have p1 : 0 < zsF 40 n := GroZsPositiv 40 n hn (by omega)
  have p2 : 0 < zsF 40 (zsF 40 n) := GroZsPositiv 40 _ p1 (by omega)
  have e2 : (zsF 40 (zsF 40 n)) % 9 = (zsF 40 n) % 9 := GroZsRestNeun 40 _ (by omega)
  have b2 : zsF 40 (zsF 40 n) ≤ 18 := by
    have hx : zsF 40 (zsF 40 n) = zsF (39 + 1) (zsF 40 n) := rfl
    rw [hx, GroZsFSchritt, ite_eq_right (by omega : ¬(zsF 40 n = 0))]
    have hklein : zsF 39 ((zsF 40 n) / 10) = (zsF 40 n) / 10 :=
      GroZsFest 39 _ (by omega) (by omega)
    omega
  have e3 : (zsF 40 (zsF 40 (zsF 40 n))) % 9 = (zsF 40 (zsF 40 n)) % 9 :=
    GroZsRestNeun 40 _ (by omega)
  have b3 : zsF 40 (zsF 40 (zsF 40 n)) ≤ 9 := by
    have hx : zsF 40 (zsF 40 (zsF 40 n)) = zsF (39 + 1) (zsF 40 (zsF 40 n)) := rfl
    rw [hx, GroZsFSchritt, ite_eq_right (by omega : ¬(zsF 40 (zsF 40 n) = 0))]
    have hklein : zsF 39 ((zsF 40 (zsF 40 n)) / 10) = (zsF 40 (zsF 40 n)) / 10 :=
      GroZsFest 39 _ (by omega) (by omega)
    omega
  have p3 : 0 < zsF 40 (zsF 40 (zsF 40 n)) :=
    GroZsPositiv 40 _ p2 (by omega)
  omega

theorem GroDreier (n : Nat) : fib (n + 2) = fib (n + 1) + fib n :=
  GroKette n 0 1

theorem GroKettePositiv (n : Nat) (h : 0 < n) : 0 < fib n := by
  cases n with
  | zero => omega
  | succ m =>
    induction m with
    | zero =>
      show (0 : Nat) < 1
      omega
    | succ k ih =>
      have h2 : fib (k + 1 + 1) = fib (k + 1) + fib k := GroDreier k
      omega

theorem GroKetteMonoton (n : Nat) : fib n ≤ fib (n + 1) := by
  induction n with
  | zero => exact Nat.zero_le _
  | succ m ih =>
    have h2 : fib (m + 1 + 1) = fib (m + 1) + fib m := GroDreier m
    omega

theorem GroKetteWachsend (n : Nat) : ∀ m, n ≤ m → fib n ≤ fib m := by
  intro m
  induction m with
  | zero => intro h; exact Nat.le_of_eq (congrArg fib (by omega))
  | succ m ih =>
    intro h
    rcases Nat.eq_or_lt_of_le h with heq | hlt
    · exact Nat.le_of_eq (congrArg fib heq)
    · exact Nat.le_trans (ih (by omega)) (GroKetteMonoton m)

theorem GroKetteGrenze (n : Nat) (h : n ≤ 52) : fib n < 100000000000 := by
  have h52 : fib 52 < 100000000000 := by decide
  exact Nat.lt_of_le_of_lt (GroKetteWachsend n 52 (by omega)) h52

theorem GroErhaltungssatz (n : Nat) :
    (fib (n + 24) % 9 = fib n % 9) ∧ (fib (n + 1 + 24) % 9 = fib (n + 1) % 9) := by
  induction n with
  | zero => constructor <;> decide
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    constructor
    · exact h2
    · have e1 : fib (n + 1 + 1 + 24) = fib (n + 1 + 24) + fib (n + 24) :=
        GroDreier (n + 24)
      have e2 : fib (n + 1 + 1) = fib (n + 1) + fib n := GroDreier n
      rw [e1, e2, Nat.add_mod (fib (n + 1 + 24)) (fib (n + 24)) 9,
        Nat.add_mod (fib (n + 1)) (fib n) 9, h2, h1]

theorem GroUnendlich (n : Nat) : fib (n + 24) % 9 = fib n % 9 := (GroErhaltungssatz n).1

theorem GroRhythmus24 :
    (List.range 24).map (fun k => q (fib (k + 27))) =
      (List.range 24).map (fun k => q (fib (k + 3))) := by
  apply List.map_congr_left
  intro k hk
  have hkr : k < 24 := List.mem_range.mp hk
  have h27 : fib (k + 27) = fib (k + 3 + 24) := rfl
  have ha : 0 < fib (k + 3 + 24) := GroKettePositiv _ (by omega)
  have hb : 0 < fib (k + 3) := GroKettePositiv _ (by omega)
  have hp := GroUnendlich (k + 3)
  rw [h27, GroNeunerprobe _ ha (GroKetteGrenze _ (by omega)), GroNeunerprobe _ hb (GroKetteGrenze _ (by omega))]
  omega

end GroRingpruefung

/- ================= Einheit: GroSchattenkugel ================= -/

namespace GroSchattenkugel

def licht (x : Int) : Prop := 1 ≤ x ∧ x ≤ 9

def schatten (x : Int) : Prop := -9 ≤ x ∧ x ≤ -1

def Slicht (x : Int) : Int := 10 - x

def Sschatten (x : Int) : Int := -10 - x

theorem GroGegenstueck (x : Int) : Sschatten (-x) = -Slicht x := by
  unfold Sschatten Slicht
  omega

theorem GroKugelRuht : Slicht 5 = 5 := rfl

theorem GroSchattenkugelRuht : Sschatten (-5) = -5 := rfl

theorem GroKugelEinzigeRuhestelle (x : Int) (_h : licht x) (h2 : Slicht x = x) :
    x = 5 := by
  unfold licht Slicht at *
  omega

theorem GroSchattenkugelEinzigeRuhestelle (x : Int) (_h : schatten x)
    (h2 : Sschatten x = x) : x = -5 := by
  unfold schatten Sschatten at *
  omega

theorem GroRueckwegLicht (x : Int) (_h : licht x) : Slicht (Slicht x) = x := by
  unfold licht Slicht at *
  omega

theorem GroRueckwegSchatten (x : Int) (_h : schatten x) : Sschatten (Sschatten x) = x := by
  unfold schatten Sschatten at *
  omega

theorem GroErhaltungLicht (x : Int) (_h : licht x) : Slicht x + x = 10 := by
  unfold licht Slicht at *
  omega

theorem GroErhaltungSchatten (x : Int) (_h : schatten x) : Sschatten x + x = -10 := by
  unfold schatten Sschatten at *
  omega

theorem GroKeinUebergangLicht (x : Int) (h : licht x) : licht (Slicht x) := by
  unfold licht Slicht at *
  omega

theorem GroKeinUebergangSchatten (x : Int) (h : schatten x) : schatten (Sschatten x) := by
  unfold schatten Sschatten at *
  omega

theorem GroNahtBruch : Slicht 10 = 0 ∧ Sschatten (-10) = 0 := by
  exact ⟨rfl, rfl⟩

theorem GroEindeutigkeitBruch : Slicht 10 = Sschatten (-10) ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, by omega⟩

theorem GroNullZweideutig : Slicht 0 = 10 ∧ Sschatten 0 = -10 ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, rfl, by omega⟩

end GroSchattenkugel

/- ================= Einheit: GroWegsaetze ================= -/

namespace GroWegsaetze

/- GroTeck Weg-Sätze, vereinigt: der Sockel k ist frei.
   k = 10 ist die Zehnerwelt mit Kugel (Fixpunkt 5, bisher Einheit Wegsaetze),
   k = 11 ist Milmeinsyippi (Raum 1 bis 10, kein Fixpunkt).
   Der Satz GroAbstand hing in einer alten Fassung an sorryAx;
   in dieser Fassung ist er bewiesen. -/

def raum (k x : Nat) : Prop := 1 ≤ x ∧ x + 1 ≤ k

def S (k x : Nat) : Nat := k - x

theorem GroGrenzen (k x : Nat) (h : raum k x) : 1 ≤ S k x ∧ S k x ≤ k - 1 := by
  unfold raum S at *
  omega

theorem GroRaumerhaltung (k x : Nat) (h : raum k x) : raum k (S k x) := by
  unfold raum S at *
  omega

theorem GroAktiverhaltung (k x : Nat) (h : raum k x) : S k x + x = k := by
  unfold raum S at *
  omega

theorem GroRueckweg (k x : Nat) (h : raum k x) : S k (S k x) = x := by
  unfold raum S at *
  omega

theorem GroOrdnungsumkehr (k x y : Nat) (_hx : raum k x) (_hy : raum k y) (h : x ≤ y) :
    S k y ≤ S k x := by
  unfold raum S at *
  omega

theorem GroAbstand (k x y : Nat) (_hx : raum k x) (_hy : raum k y) (h : x ≤ y) :
    S k x - S k y = y - x := by
  unfold raum S at *
  omega

theorem GroFixpunkt (k x : Nat) (h : raum k x) (h2 : k = 2 * x) : S k x = x := by
  unfold raum S at *
  omega

theorem GroNurFixpunkt (k x : Nat) (h : raum k x) (h2 : S k x = x) : 2 * x = k := by
  unfold raum S at *
  omega

theorem GroKeinFixpunkt (k x : Nat) (h : raum k x) (h2 : k = 2 * x + 1) : S k x ≠ x := by
  unfold raum S at *
  omega

theorem GroEindeutigkeit (k x y : Nat) (hx : raum k x) (hy : raum k y) (h : S k x = S k y) :
    x = y := by
  unfold raum S at *
  omega

theorem GroGeschlossenerWeg (k x : Nat) (h : raum k x) : S k (S k x) = x := GroRueckweg k x h

theorem GroErhaltung (k x : Nat) (h : raum k x) : S k x + x = k := GroAktiverhaltung k x h

theorem GroRichtungswechsel (k x d : Nat) (_hx : raum k x) (hd : x + d + 1 ≤ k) :
    S k x - S k (x + d) = d := by
  unfold raum S at *
  omega

theorem GroSchrittweite (k x : Nat) (_hx : raum k x) (_hd : x + 2 ≤ k) :
    S k (x + 1) = S k x - 1 := by
  unfold raum S at *
  omega

theorem GroPosition (k x d : Nat) (_hx : raum k x) (hd : x + d + 1 ≤ k) :
    x + d = k - S k (x + d) := by
  unfold raum S at *
  omega

theorem GroRekonstruktion (k x y d e : Nat) (hx : raum k x) (hy : raum k y)
    (hd : x + d + 1 ≤ k) (he : y + e + 1 ≤ k)
    (h1 : S k x = S k y) (h2 : S k (x + d) = S k (y + e)) :
    x = y ∧ d = e := by
  unfold raum S at *
  omega

end GroWegsaetze

/- ================= Einheit: GroZwillinge ================= -/

namespace GroZwillinge

def prim (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

theorem GroZwillingMitteSechs (p : Nat) (hf : 5 ≤ p)
    (hp : prim p) (hp2 : prim (p + 2)) : (p + 1) % 6 = 0 := by
  have hodd : p % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one p with h | h
    · exact absurd h (hp.2 2 (by omega) (by omega))
    · exact h
  have hp3 : p % 3 ≠ 0 := hp.2 3 (by omega) (by omega)
  have hp23 : (p + 2) % 3 ≠ 0 := hp2.2 3 (by omega) (by omega)
  have h2m : (p + 1) % 2 = 0 := by omega
  have h3m : (p + 1) % 3 = 0 := by
    have hq : p % 3 < 3 := Nat.mod_lt p (by omega)
    rcases Nat.lt_or_ge (p % 3) 2 with h | h
    · have h01 : p % 3 = 0 ∨ p % 3 = 1 := by omega
      rcases h01 with h0 | h1
      · exact absurd h0 hp3
      · exfalso
        have hbad : (p + 2) % 3 = 0 := by omega
        exact hp23 hbad
    · have h2r : p % 3 = 2 := by omega
      omega
  have d2 : 2 ∣ p + 1 := Nat.dvd_of_mod_eq_zero h2m
  have d3 : 3 ∣ p + 1 := Nat.dvd_of_mod_eq_zero h3m
  have hcop : Nat.Coprime 2 3 := by decide
  have d6 : 2 * 3 ∣ p + 1 := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop d2 d3
  have d66 : 6 ∣ p + 1 := d6
  exact Nat.mod_eq_zero_of_dvd d66

def teilerfrei : Nat → Nat → Bool
  | 0, _ => true
  | 1, _ => true
  | d + 1, n => if n % (d + 1) = 0 then false else teilerfrei d n

def primB (n : Nat) : Bool := if n < 2 then false else teilerfrei (n - 1) n

theorem GroProbeZwillinge50 :
    (List.range 50).filter (fun p => primB p && primB (p + 2)) = [3, 5, 11, 17, 29, 41] := by
  decide

end GroZwillinge


/- ================= Einheit: GroUniversalformel ================= -/

/- GroTeck – Die Universalformel C = F(A,B): die prüfbaren Kerne als Lean-Beweis.
   Belegt wird (nach Dennis' Dokumentation vom 11.12.2026):
   1. Die konkreten Instanzen: F+(2,3)=5, Fmal(2,3)=6, Fdifferenz(3,2)=1, Fquer(2,6)=8.
   2. Die Zerlegung: die Quersumme der Summe ist die reduzierte Summe der Quersummen —
      größte Rechnung spaltet sich in kleinste Teile auf (für die Querverbindung).
   3. Das Minimalitätsprinzip: über einer endlichen zulässigen Menge existiert ein
      Weg mit kleinsten Kosten (Z und K je Aufgabe festgelegt).
   4. Die Verlustbehaftetheit (R09): der Rückweg über die Quersumme ist nicht eindeutig.
   Nicht belegt: eine automatische Formelauswahl, die Ersetzung von Z und K durch
   universelle Regeln, eine Lösung offener Millennium-Probleme.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

namespace GroUniversalformel

-- Wiederholte Quersumme: Ziffern addieren, bis eine Ziffer übrig bleibt
def qsF : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => if n = 0 then 0 else n % 10 + qsF k (n / 10)

def qZ (n : Nat) : Nat := qsF 40 (qsF 40 (qsF 40 n))

theorem GroQsFNull (k : Nat) : qsF k 0 = 0 := by cases k <;> simp [qsF]

theorem GroQsFSchritt (k n : Nat) : qsF (k + 1) n = if n = 0 then 0 else n % 10 + qsF k (n / 10) := rfl

-- Die Ziffernsumme erhält den Rest bei 9
theorem GroRestNeun : ∀ (k n : Nat), n < 10 ^ k → (qsF k n) % 9 = n % 9 := by
  intro k
  induction k with
  | zero =>
    intro n h
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [GroQsFNull]
  | succ k ih =>
    intro n h
    rw [Nat.pow_succ] at h
    have hd : n / 10 < 10 ^ k := by omega
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroQsFNull]
    · rw [GroQsFSchritt, ite_eq_right hn0, Nat.add_mod, ih _ hd]
      have hz : n % 9 = ((n / 10) % 9 + (n % 10) % 9) % 9 := by
        have h1 : n % 9 = (10 * (n / 10) + n % 10) % 9 := by congr 1; omega
        rw [h1]; simp [Nat.add_mod, Nat.mul_mod]
      rw [hz]
      simp [Nat.add_comm]

-- Eine einstellige Zahl bleibt sich selbst
-- Die Summe ueber k Durchlaeufe nimmt je Durchlauf hoechstens eine Ziffer (kleiner 10) auf
theorem GroSchranke : ∀ (k n : Nat), qsF k n ≤ 9 * k := by
  intro k
  induction k with
  | zero => intro n; simp [qsF]
  | succ k ih =>
    intro n
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroQsFNull]
      omega
    · rw [GroQsFSchritt, ite_eq_right hn0]
      have h := ih (n / 10)
      omega

theorem GroFest (k n : Nat) (_h : 0 < k) (hy : n ≤ 9) : qsF k n = n := by
  cases k with
  | zero => omega
  | succ k =>
    cases n with
    | zero => rw [GroQsFNull]
    | succ m =>
      rw [GroQsFSchritt, ite_eq_right (by omega : ¬(m + 1 = 0))]
      have h1 : (m + 1) % 10 = m + 1 := by omega
      have h2 : (m + 1) / 10 = 0 := by omega
      rw [h1, h2, GroQsFNull]

-- Die Ziffernsumme bleibt unter neun mal der Ziffernzahl
theorem GroHoechstens : ∀ (d k n : Nat), n < 10 ^ d → d ≤ k → qsF k n ≤ 9 * d := by
  intro d
  induction d with
  | zero =>
    intro k n h _
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [GroQsFNull]
    omega
  | succ d ih =>
    intro k n h hk
    obtain ⟨m, hm⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    subst hm
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroQsFNull]
      omega
    · rw [GroQsFSchritt, ite_eq_right hn0]
      rw [Nat.pow_succ] at h
      have hd : n / 10 < 10 ^ d := by omega
      have hih := ih m (n / 10) hd (by omega)
      omega

-- Eine echte Zahl hat eine echte Ziffernsumme
theorem GroPositiv : ∀ (k n : Nat), 0 < n → n < 10 ^ k → 0 < qsF k n := by
  intro k
  induction k with
  | zero =>
    intro n h _
    omega
  | succ k ih =>
    intro n h1 h2
    rw [Nat.pow_succ] at h2
    by_cases hn0 : n = 0
    · omega
    · rw [GroQsFSchritt, ite_eq_right hn0]
      by_cases hr : n % 10 = 0
      · have ha : 0 < n / 10 := by omega
        have hb := ih (n / 10) (by omega) (by omega)
        omega
      · omega

-- Dreimal Ziffernsumme ist die Einer-Quersumme
theorem GroNeunerprobe (n : Nat) (hn : 0 < n) (hb : n < 100000000000) :
    qZ n = (n - 1) % 9 + 1 := by
  unfold qZ
  have e1 : (qsF 40 n) % 9 = n % 9 := GroRestNeun 40 n (by omega)
  have b1 : qsF 40 n ≤ 99 := GroHoechstens 11 40 n (by omega) (by omega)
  have p1 : 0 < qsF 40 n := GroPositiv 40 n hn (by omega)
  have p2 : 0 < qsF 40 (qsF 40 n) := GroPositiv 40 _ p1 (by omega)
  have e2 : (qsF 40 (qsF 40 n)) % 9 = (qsF 40 n) % 9 := GroRestNeun 40 _ (by omega)
  have b2 : qsF 40 (qsF 40 n) ≤ 18 := by
    have hx : qsF 40 (qsF 40 n) = qsF (39 + 1) (qsF 40 n) := rfl
    rw [hx, GroQsFSchritt, ite_eq_right (by omega : ¬(qsF 40 n = 0))]
    have hklein : qsF 39 ((qsF 40 n) / 10) = (qsF 40 n) / 10 :=
      GroFest 39 _ (by omega) (by omega)
    omega
  have e3 : (qsF 40 (qsF 40 (qsF 40 n))) % 9 = (qsF 40 (qsF 40 n)) % 9 :=
    GroRestNeun 40 _ (by omega)
  have b3 : qsF 40 (qsF 40 (qsF 40 n)) ≤ 9 := by
    have hx : qsF 40 (qsF 40 (qsF 40 n)) = qsF (39 + 1) (qsF 40 (qsF 40 n)) := rfl
    rw [hx, GroQsFSchritt, ite_eq_right (by omega : ¬(qsF 40 (qsF 40 n) = 0))]
    have hklein : qsF 39 ((qsF 40 (qsF 40 n)) / 10) = (qsF 40 (qsF 40 n)) / 10 :=
      GroFest 39 _ (by omega) (by omega)
    omega
  have p3 : 0 < qsF 40 (qsF 40 (qsF 40 n)) :=
    GroPositiv 40 _ p2 (by omega)
  omega

/- ===== 1. Die Instanzen (aus der Dokumentation) ===== -/

theorem GroPlusInstanz : qZ (2 + 3) = 5 := by decide

theorem GroMalInstanz : 2 * 3 = 6 := rfl

theorem GroDifferenzInstanz : 3 - 2 = 1 := rfl

theorem GroQuerverbindungInstanz : qZ (2 + 6) = 8 := by decide

/- ===== 2. Die Zerlegung: größte Rechnung -> kleinste Teile =====
   Die Quersumme der Summe ist die reduzierte Summe der Quersummen.
   Beispiel aus der Notiz: 5 und 15 -> 20 -> 2, und 13 und 40 -> 53 -> 8. -/

theorem GroZerlegungBeispiel : qZ (5 + 15) = 2 ∧ qZ (13 + 40) = 8 := by decide

theorem GroZerlegung (a b : Nat) (ha : 0 < a) (hb : 0 < b)
    (h : a + b < 100000000000) :
    qZ (a + b) = qZ (qZ a + qZ b) := by
  have ea : qZ a = (a - 1) % 9 + 1 := GroNeunerprobe a ha (by omega)
  have eb : qZ b = (b - 1) % 9 + 1 := GroNeunerprobe b hb (by omega)
  have es : qZ (a + b) = (a + b - 1) % 9 + 1 := GroNeunerprobe (a + b) (by omega) h
  have ra : qZ a % 9 = a % 9 := by omega
  have rb : qZ b % 9 = b % 9 := by omega
  have klein : 0 < qZ a + qZ b ∧ qZ a + qZ b ≤ 18 := by omega
  have et : qZ (qZ a + qZ b) = (qZ a + qZ b - 1) % 9 + 1 :=
    GroNeunerprobe (qZ a + qZ b) klein.1 (by omega)
  omega

/- ===== 3. Das Minimalitätsprinzip: der kleinste zulässige Weg existiert =====
   Z (zulässige Menge) und K (Kosten) werden je Aufgabe festgelegt;
   über einer endlichen nichtleeren zulässigen Menge existiert ein Minimum. -/

theorem GroKleinsterExistiert (f : Nat → Nat) : ∀ (l : List Nat), l ≠ [] →
    ∃ m, m ∈ l ∧ ∀ x ∈ l, f m ≤ f x := by
  intro l
  induction l with
  | nil => intro h; exact absurd rfl h
  | cons a t ih =>
    intro _
    cases t with
    | nil =>
      refine ⟨a, by simp, ?_⟩
      intro x hx
      simp at hx
      subst hx
      omega
    | cons b t' =>
      obtain ⟨m0, hm0, hb⟩ := ih (by simp)
      by_cases g : f a ≤ f m0
      · refine ⟨a, by simp, ?_⟩
        intro x hx
        rcases List.mem_cons.mp hx with rfl | hx
        · omega
        · exact Nat.le_trans g (hb x hx)
      · refine ⟨m0, by simp [hm0], ?_⟩
        intro x hx
        rcases List.mem_cons.mp hx with rfl | hx
        · omega
        · exact hb x hx

/- ===== 4. Die Verlustbehaftetheit (R09): der Rückweg ist nicht eindeutig =====
   Die Quersumme 8 kann 8, 17, 26 und mehr bedeuten — das Beispiel aus der Notiz. -/

theorem GroVerlustbehaftet : ∃ x y : Nat, x ≠ y ∧ qZ x = qZ y :=
  ⟨8, 17, by decide, by decide⟩

/- ===== 5. Die kleinste Rechenprobe (aus der Notiz) =====
   2+3=5; 3+5=8; 5+8=13; 5·8=40; 13+40=53; 5+3=8. Ergebnis: 8. -/

theorem GroKleinsteProbe :
    (2 + 3 = 5) ∧ (3 + 5 = 8) ∧ (5 + 8 = 13) ∧ (5 * 8 = 40) ∧ (13 + 40 = 53) ∧ (5 + 3 = 8) := by
  decide

end GroUniversalformel

/- ================= Einheit: GroRingentfaltung ================= -/

namespace GroRingentfaltung

/- GroTeck Ringentfaltung (Notiz vom 11.12.2026): drei Linien aus einer Kette.
   D ist die wiederholte Quersumme, reduziert auf 1 bis 9; die 0 gehört zur 9.
   Dokumentation und Ringprüfung, kein Millenniums-Beweis. -/

def D (x : Nat) : Nat := (x + 8) % 9 + 1

def b : Nat → Nat
  | 0 => 2
  | 1 => 3
  | n + 2 => D (b n + b (n + 1))

def E (i : Nat) : Nat := b (2 * i)

def O (i : Nat) : Nat := b (2 * i + 1)

def P (i : Nat) : Nat := D (b i * b (i + 1))

def Q (i : Nat) : Nat := D (E i * O i)

theorem GroDNeun : D 9 = 9 := rfl

theorem GroDNullZuNeun : D 0 = 9 := rfl

theorem GroDHoechstens (x : Nat) : D x ≤ 9 := by
  unfold D
  omega

theorem GroDVertraeglich (x y : Nat) : D (x + y) = D (D x + D y) := by
  unfold D
  omega

theorem GroDMixed (x y : Nat) : D (x + D y) = D (x + y) := by
  unfold D
  omega

theorem GroBSchritt (n : Nat) : b (n + 2) = D (b n + b (n + 1)) := rfl

theorem GroEUebergang (i : Nat) : E (i + 1) = D (E i + O i) := by
  show b (2 * (i + 1)) = D (b (2 * i) + b (2 * i + 1))
  have h : 2 * (i + 1) = 2 * i + 2 := by omega
  rw [h, GroBSchritt]

theorem GroOUebergang (i : Nat) : O (i + 1) = D (E i + 2 * O i) := by
  have h1 : 2 * (i + 1) + 1 = 2 * i + 3 := by omega
  have hO : b (2 * i + 1) = O i := rfl
  have hE1 : b (2 * i + 2) = D (E i + O i) := GroEUebergang i
  have h3 : O (i + 1) = D (O i + D (E i + O i)) := by
    show b (2 * (i + 1) + 1) = D (O i + D (E i + O i))
    rw [h1, GroBSchritt (2 * i + 1), hO, hE1]
  rw [h3, GroDMixed (O i) (E i + O i)]
  congr 1
  omega

theorem GroHauptkette24 :
    (List.range 24).map b
      = [2, 3, 5, 8, 4, 3, 7, 1, 8, 9, 8, 8, 7, 6, 4, 1, 5, 6, 2, 8, 1, 9, 1, 1] := by
  decide

theorem GroProduktkette12 :
    (List.range 12).map P = [6, 6, 4, 5, 3, 3, 7, 8, 9, 9, 1, 2] := by
  decide

theorem GroTabelle12 :
    (List.range 12).map (fun i => (E i, O i, P i, Q i))
      = [(2, 3, 6, 6), (5, 8, 6, 4), (4, 3, 4, 3), (7, 1, 5, 7), (8, 9, 3, 9), (8, 8, 3, 1),
         (7, 6, 7, 6), (4, 1, 8, 4), (5, 6, 9, 3), (2, 8, 9, 7), (1, 9, 1, 9), (1, 1, 2, 1)] := by
  decide

theorem GroQSechs :
    (List.range 12).map Q = [6, 4, 3, 7, 9, 1, 6, 4, 3, 7, 9, 1] := by
  decide

theorem GroQiP :
    (List.range 12).all (fun i => Q i = P ((2 * i) % 12)) = true := by
  decide

theorem GroPeriode12 :
    (List.range 12).all
      (fun i => E (i + 12) = E i ∧ O (i + 12) = O i ∧ P (i + 12) = P i) = true := by
  decide

/- Der Rückweg aus der Notiz, in Nat-Schreibweise mit +9 (die 0 gehört zur 9;
   unter der 1-bis-9-Reduktion gleichwertig zu E = 2E' − O', O = O' − E'). -/

theorem GroRueckweg12 :
    (List.range 12).all
      (fun i => E i = D (2 * E (i + 1) + 9 - O (i + 1))
                 ∧ O i = D (O (i + 1) + 9 - E (i + 1))) = true := by
  decide

end GroRingentfaltung

/- ================= Einheit: GroPaarmodell ================= -/

/- GroTeck — GroPaarmodell: das korrigierte Paar-Modell (Korrektur vom 22.12.2026)
   Anwendung auf die Millenniumsrätsel als Prüfsatz-Einheit.

   Herkunft [B]: Dennis C. Großer (GroTeck). Die Ursprungsidee ist die Paar-Kette
   (2,3) → (3,5) → (5,8) → …, jede Zahl auf 1 bis 9 reduziert (0 heißt 9).
   Der ältere Satz „schattenweg“ (spiegel ∘ vor ∘ spiegel = schatten ∘ rueck
   für alle Paare) wurde am 22.12.2026 von decide widerlegt (Gegenbeispiel).
   Diese Einheit enthält die korrigierten, wahren Sätze — das falsche Modell
   steht hier nicht drin.

   Modell ohne Mathlib: ein Paar (a, b) aus Ziffern 0..8 wird als Zahl
   n = 9*a + b codiert; die 81 Paare sind genau die Zahlen n < 81.
   Die 0 in einer Ziffer heißt im Alltag die 9.

   Grenze, ehrlich gesagt: Das ist ein Prüfmodell der Kette selbst.
   Es beweist keine Lösung eines Millenniumsrätsels. Es zeigt, welche Wege
   im Paar-Raum stimmen und wo die Spiegelung bricht.

   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

set_option maxRecDepth 10000

namespace GroPaarmodell

-- Ein Paar (a, b) ist die Zahl 9*a + b; Ziffer 0 heißt im Alltag 9.
def paar (a b : Nat) : Nat := 9 * a + b

-- T: der Kettenschritt (a, b) ↦ (b, a + b), jede Ziffer auf 0..8 gehalten.
def T (n : Nat) : Nat := (n % 9) * 9 + ((n / 9 + n % 9) % 9)

-- R: der Rückweg, die Umkehrung von T (a, b) ↦ (b − a, a).
def R (n : Nat) : Nat := ((n % 9 + 9 - n / 9) % 9) * 9 + (n / 9)

-- S: die Spiegelung (Vertauschung beider Ziffern).
def S (n : Nat) : Nat := (n % 9) * 9 + (n / 9)

-- 24 Schritte von Hand gelegt (die Schreibweise f^[24] gehört zu Mathlib).
def kette : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => T (kette k n)

def alle : List Nat := List.range 81

-- Hinweg und Rückweg heben sich auf: T ∘ R = R ∘ T = Ursprung (alle 81 Paare).
theorem groHinRueckHin : (alle.all fun n => T (R n) == n) = true := by decide

theorem groRueckHinRueck : (alle.all fun n => R (T n) == n) = true := by decide

-- Die Spiegelung kehrt sich selbst um: S ∘ S = Ursprung (alle 81 Paare).
theorem groSpiegelDoppelt : (alle.all fun n => S (S n) == n) = true := by decide

-- Der Kettenschritt hat Periode 24 auf allen 81 Paaren.
theorem groPeriode24 : (alle.all fun n => kette 24 n == n) = true := by decide

-- Das Anfangspaar (2,3) geht den ersten Schritt zur (3,5).
theorem groErsterSchritt : T (paar 2 3) = paar 3 5 := rfl

-- Fixpunkt-Zahlen: 1 Paar bleibt nach einem Schritt, 9 nach acht, alle 81 nach 24.
theorem groFixpunkte1 : (alle.filter (fun n => T n == n)).length = 1 := by decide

theorem groFixpunkte8 : (alle.filter (fun n => kette 8 n == n)).length = 9 := by decide

theorem groFixpunkte24 : (alle.filter (fun n => kette 24 n == n)).length = 81 := by decide

-- Spiegelgrenze (die korrigierte Stelle): am Anfangspaar kehrt die Spiegelung
-- den Kettenschritt NICHT um. Genau hier war der alte Satz falsch.
theorem groSpiegelgrenze : S (T (S (paar 2 3))) ≠ R (S (paar 2 3)) := by decide

-- Ziffern-Modell: Spiegelung s(x) = 11 − x und Kettenschritt t(x) = x + 6
-- (jeweils auf 0..8; 0 heißt 9). Hier gilt die Spiegelregel wirklich.
def s (x : Nat) : Nat := (11 - x) % 9
def t (x : Nat) : Nat := (x + 6) % 9
def tInv (x : Nat) : Nat := (x + 3) % 9

theorem groSpiegelRegelZiffern : (List.range 9).all (fun x => s (t (s x)) == tInv x) = true := by decide

theorem groSpiegelRuecklauf : (List.range 9).all (fun x => t (tInv x) == x) = true := by decide

end GroPaarmodell
