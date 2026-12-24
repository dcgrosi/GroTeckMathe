/- ===== Die Positionen der Schattenketten =====
   Achte Forschungseinheit, nach der Notiz vom 13.12.2026
   (Millennium/Schattenketten-Positionsformel.md).

   Die Kette ist 2, 3, 5, 8, ... mit a(n+2) = a(n+1) + a(n), also a(n) = fib (n+2).
   Der linke Schatten ist L(n) = a(n) - 1. Der linke Schatten wird zerlegt in
   verschiedene, nicht benachbarte Bausteine der Liste 1, 2, 3, 5, 8, ...,
   jeweils der groesste zuerst. Es sei k ihre Anzahl und b der kleinste Baustein.
   Dann gilt: b = 1 ergibt n = 2k - 1, und b = 2 ergibt n = 2k.
   Nach 24 Schritten sind es genau zwoelf Bausteine mehr (Umlauf-Takt). -/

-- Die schnelle Kette (wie in Ringpruefung.lean)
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

-- Die Kette wächst ab Platz 2 streng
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

-- Dieselbe Größe hat nur einen Platz: die Position ist eindeutig aus dem Hauptwert
theorem GroKetteEindeutig (a b : Nat) (ha : 2 ≤ a) (hb : 2 ≤ b) (h : fib a = fib b) : a = b := by
  rcases Nat.lt_trichotomy a b with hlt | heq | hgt
  · exact absurd h (Nat.ne_of_lt (GroKetteWeniger a b ha hlt))
  · exact heq
  · exact absurd h (Nat.ne_of_gt (GroKetteWeniger b a hb hgt))

/- ===== Die Bausteine =====
   stuecke m ist die Zerlegung von fib m - 1 (m ≥ 3), groesster Baustein zuerst:
   die Bausteine sind fib (m-1), fib (m-3), ... bis 1 (ungerades m) oder 2 (gerades m).
   Der Schritt um zwei haengt genau einen Baustein vor die vorhandene Zerlegung. -/

def stuecke : Nat → List Nat
  | 0 => []
  | 1 => []
  | 2 => []
  | 3 => [1]
  | 4 => [2]
  | m + 5 => fib (m + 4) :: stuecke (m + 3)

-- Die ungerade Zeile: Position 2k+1, linker Schatten fib (2k+3) - 1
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

-- Der kleinste Baustein steht am Ende: 1 in der ungeraden Zeile, 2 in der geraden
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

-- Die Bausteine sind Kettenglieder, und in jeder Zeile nur jedes zweite:
-- die ungerade Zeile nimmt die geraden Plätze der Kette, die gerade Zeile die ungeraden.
-- Verschiedene Bausteine und die Nicht-Nachbarschaft folgen daraus.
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

/- ===== Die Positionsformel =====
   Der linke Schatten des Platzes n zerlegt sich in k Bausteine mit kleinstem
   Baustein b, und umgekehrt liefert (k, b) den Platz zuruck:
   b = 1 ergibt n = 2k - 1, b = 2 ergibt n = 2k. -/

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

-- Der Umlauf-Takt: 24 Schritte weiter sind es genau zwoelf Bausteine mehr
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

-- 232 = 144 + 55 + 21 + 8 + 3 + 1: sechs Teile, kleinster Teil 1, also Platz 11
theorem GroProbe232 : stuecke 13 = [144, 55, 21, 8, 3, 1] := by decide

-- 376 = 233 + 89 + 34 + 13 + 5 + 2: sechs Teile, kleinster Teil 2, also Platz 12
theorem GroProbe376 : stuecke 14 = [233, 89, 34, 13, 5, 2] := by decide

-- Die Rundreise: aus jedem Schatten der ersten 24 Plätze kommt der Platz zurück
theorem GroProbeRundreise :
    (List.range 24).map (fun i =>
      if (i + 1) % 2 = 1 then 2 * (stuecke (i + 3)).length - 1
      else 2 * (stuecke (i + 3)).length) =
      (List.range 24).map (fun i => i + 1) := by decide

#print axioms GroDreier
#print axioms GroPositionEindeutig
#print axioms GroPositionsformelUngerade
#print axioms GroPositionsformelGerade
#print axioms GroPositionsformel
#print axioms GroUmlauftakt
#print axioms GroProbeRundreise
