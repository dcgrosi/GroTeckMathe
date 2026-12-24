/- GroTeck Ring-Sätze: die Ringprüfung vom 14.12.2026 als Beweis.
   Kein Nachrechnen mehr, sondern maschinelle Prüfung in Lean:
   Ringschluss, vier Paare, Dreh-Tabelle, Spiegelachsen, Schattenprobe,
   und der 24er-Rhythmus der Kette, bewiesen über die Reste bei 9.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

-- Wiederholte Quersumme: Ziffern addieren, bis eine Ziffer übrig bleibt
-- (drei Durchläufe genügen für alle hier vorkommenden Zahlen)
def zsF : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => if n = 0 then 0 else n % 10 + zsF k (n / 10)

def q (n : Nat) : Nat := zsF 40 (zsF 40 (zsF 40 n))

-- Der Ring: Platz i (beginnend bei 0)
def ring : Nat → Nat
  | 0 => 2 | 1 => 3 | 2 => 5 | 3 => 8 | 4 => 4 | 5 => 3 | 6 => 7 | 7 => 1
  | 8 => 8 | 9 => 9 | 10 => 8 | 11 => 8 | 12 => 7 | 13 => 6 | 14 => 4 | 15 => 1
  | 16 => 5 | 17 => 6 | 18 => 2 | 19 => 8 | 20 => 1 | 21 => 9 | 22 => 1 | 23 => 1
  | _ => 0

-- RING-SCHLUSS: an allen 24 Plätzen gilt Q(Vorgänger + Vorvorheriger) = nächster Wert
theorem GroRing24 :
    (List.range 24).all (fun i =>
      ring ((i + 2) % 24) = q (ring i + ring ((i + 1) % 24))) = true := by rfl

-- VIER PAARE: genau (2,2), (3,6), (5,8), (9,9) haben Q(Addition) = Q(Multiplikation)
-- Platz k steht für das Paar (k / 8 + 2, k % 8 + 2); jedes Paar in beiden Reihenfolgen
theorem vier_paare :
    (List.range 64).filter (fun k =>
      q (k / 8 + 2 + (k % 8 + 2)) = q ((k / 8 + 2) * (k % 8 + 2))) = [0, 12, 30, 33, 51, 63] := by rfl

-- TREFFER bei Drehung um k Plätze: Anzahl der Plätze mit Q-Übereinstimmung
def treffer (k : Nat) : Nat :=
  ((List.range 24).filter (fun i =>
    q (ring i + ring ((i + k) % 24)) = q (ring i * ring ((i + k) % 24)))).length

-- DREH-TABELLE: alle 24 Drehstellungen stimmen mit der Prüfnote überein
theorem dreh_tabelle :
    (List.range 24).map treffer =
      [4, 1, 0, 1, 0, 1, 3, 1, 4, 1, 0, 1, 6, 1, 0, 1, 4, 1, 3, 1, 0, 1, 0, 1] := by rfl

-- SPiegel-Achse: Platz +d gegen Platz −d am Pol p; 0 = gleich, 1 = Summe 9, 2 = sonst
def wert (p d : Nat) : Nat :=
  let l := ring ((p + d) % 24)
  let r := ring ((p + 24 - d) % 24)
  if l = r then 0 else if l + r = 9 then 1 else 2

def achse_ok (p : Nat) : Bool :=
  (List.range 11).all (fun d => wert p (d + 1) != 2)

-- ACHSEN: nur die Durchmesser durch die Pole 4 und 10 (Positionen 4/16 und 10/22)
theorem achsen :
    (List.range 12).filter achse_ok = [3, 9] := by rfl

-- Die beiden Achsen haben entgegengesetzte Phase und liegen 90° auseinander
theorem achsen_phase :
    (List.range 11).map (fun d => wert 3 (d + 1)) = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] := by rfl

-- Kettenwert k: A(k) = fib (k+3), B(k) = fib (k+4), Start (2,3)
-- (schrittweise Berechnung, wie das Zählen selbst: von Paar zu Paar)
def fibIt : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | k + 1, a, b => fibIt k b (a + b)

def fib (k : Nat) : Nat := fibIt k 0 1

theorem fibIt_step (k a b : Nat) : fibIt (k + 1) a b = fibIt k b (a + b) := rfl

theorem GroKette (k : Nat) : ∀ a b : Nat, fibIt (k + 2) a b = fibIt (k + 1) a b + fibIt k a b := by
  induction k with
  | zero =>
    intro a b
    simp only [fibIt, Nat.add_comm]
  | succ k ih =>
    intro a b
    have st1 : fibIt (k + 1 + 2) a b = fibIt (k + 2) b (a + b) := rfl
    rw [st1, ih b (a + b), fibIt_step (k + 1) a b, fibIt_step k a b]

-- SCHATTENPROBE: Q(A+1) = Q(B−1) genau bei Schritt 1, 19, 25 und 43
theorem schatten_probe :
    (List.range 49).filter (fun k =>
      q (fib (k + 3) + 1) = q (fib (k + 4) - 1)) = [1, 19, 25, 43] := by rfl

/- ===== Der 24er-Rhythmus: der Beweis über die Reste =====
   Idee: Die Ziffernsumme ändert den Rest bei Division durch 9 nicht,
   und die Reste der Kette wiederholen sich nach 24 Schritten. -/

theorem zsF_zero (k : Nat) : zsF k 0 = 0 := by cases k <;> simp [zsF]

theorem zsF_step (k n : Nat) : zsF (k + 1) n = if n = 0 then 0 else n % 10 + zsF k (n / 10) := rfl

-- Zehnfaches ändert den Rest bei 9 nicht (denn 10 ist nur 1 mehr als 9)
theorem zehn_rest (t r : Nat) : (t % 9 + r) % 9 = (10 * t + r) % 9 := by
  simp [Nat.add_mod, Nat.mul_mod]

-- Die Zerlegung einer Zahl in letzten Schritt und Vorwert
theorem neun_zerlegung (n : Nat) : n % 9 = ((n / 10) % 9 + (n % 10) % 9) % 9 := by
  have h1 : n % 9 = (10 * (n / 10) + n % 10) % 9 := by
    congr 1
    omega
  rw [h1]
  simp [Nat.add_mod, Nat.mul_mod]

-- Die Ziffernsumme erhält den Rest bei 9
theorem zs_mod9 : ∀ (k n : Nat), n < 10 ^ k → (zsF k n) % 9 = n % 9 := by
  intro k
  induction k with
  | zero =>
    intro n h
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [zsF_zero]
  | succ k ih =>
    intro n h
    rw [Nat.pow_succ] at h
    have hd : n / 10 < 10 ^ k := by omega
    by_cases hn0 : n = 0
    · subst hn0
      rw [zsF_zero]
    · rw [zsF_step, if_neg hn0, Nat.add_mod, ih _ hd, neun_zerlegung n]
      simp [Nat.add_comm]

-- Eine einstellige Zahl bleibt sich selbst
theorem zs_fest (k n : Nat) (_h : 0 < k) (hy : n ≤ 9) : zsF k n = n := by
  cases k with
  | zero => omega
  | succ k =>
    cases n with
    | zero => rw [zsF_zero]
    | succ m =>
      rw [zsF_step, if_neg (by omega : ¬(m + 1 = 0))]
      have h1 : (m + 1) % 10 = m + 1 := by omega
      have h2 : (m + 1) / 10 = 0 := by omega
      rw [h1, h2, zsF_zero]

-- Die Ziffernsumme bleibt unter neun mal der Ziffernzahl
theorem zs_le : ∀ (d k n : Nat), n < 10 ^ d → d ≤ k → zsF k n ≤ 9 * d := by
  intro d
  induction d with
  | zero =>
    intro k n h _
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [zsF_zero]
    omega
  | succ d ih =>
    intro k n h hk
    obtain ⟨m, hm⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    subst hm
    by_cases hn0 : n = 0
    · subst hn0
      rw [zsF_zero]
      omega
    · rw [zsF_step, if_neg hn0]
      rw [Nat.pow_succ] at h
      have hd : n / 10 < 10 ^ d := by omega
      have hih := ih m (n / 10) hd (by omega)
      omega

-- Eine echte Zahl hat eine echte Ziffernsumme
theorem zs_pos : ∀ (k n : Nat), 0 < n → n < 10 ^ k → 0 < zsF k n := by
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
    · rw [zsF_step, if_neg hn0]
      by_cases hr : n % 10 = 0
      · have ha : 0 < n / 10 := by omega
        have hb := ih (n / 10) (by omega) (by omega)
        omega
      · omega

-- Dreimal Ziffernsumme ist die Einer-Quersumme: sie hängt nur am Rest bei 9
theorem q_neun (n : Nat) (hn : 0 < n) (hb : n < 100000000000) :
    q n = (n - 1) % 9 + 1 := by
  unfold q
  have p11 : (10 : Nat) ^ 11 = 100000000000 := rfl
  have p40 : (10 : Nat) ^ 40 = 10000000000000000000000000000000000000000 := rfl
  have e1 : (zsF 40 n) % 9 = n % 9 := zs_mod9 40 n (by omega)
  have b1 : zsF 40 n ≤ 99 := zs_le 11 40 n (by omega) (by omega)
  have p1 : 0 < zsF 40 n := zs_pos 40 n hn (by omega)
  have p2 : 0 < zsF 40 (zsF 40 n) := zs_pos 40 _ p1 (by omega)
  have e2 : (zsF 40 (zsF 40 n)) % 9 = (zsF 40 n) % 9 := zs_mod9 40 _ (by omega)
  have b2 : zsF 40 (zsF 40 n) ≤ 18 := by
    have hx : zsF 40 (zsF 40 n) = zsF (39 + 1) (zsF 40 n) := rfl
    rw [hx, zsF_step, if_neg (by omega : ¬(zsF 40 n = 0))]
    have hklein : zsF 39 ((zsF 40 n) / 10) = (zsF 40 n) / 10 :=
      zs_fest 39 _ (by omega) (by omega)
    omega
  have e3 : (zsF 40 (zsF 40 (zsF 40 n))) % 9 = (zsF 40 (zsF 40 n)) % 9 :=
    zs_mod9 40 _ (by omega)
  have b3 : zsF 40 (zsF 40 (zsF 40 n)) ≤ 9 := by
    have hx : zsF 40 (zsF 40 (zsF 40 n)) = zsF (39 + 1) (zsF 40 (zsF 40 n)) := rfl
    rw [hx, zsF_step, if_neg (by omega : ¬(zsF 40 (zsF 40 n) = 0))]
    have hklein : zsF 39 ((zsF 40 (zsF 40 n)) / 10) = (zsF 40 (zsF 40 n)) / 10 :=
      zs_fest 39 _ (by omega) (by omega)
    omega
  have p3 : 0 < zsF 40 (zsF 40 (zsF 40 n)) :=
    zs_pos 40 _ p2 (by omega)
  omega

-- Die Kette: nächstes Glied ist Summe der beiden vorherigen
theorem GroDreier (n : Nat) : fib (n + 2) = fib (n + 1) + fib n :=
  GroKette n 0 1

-- Die Kette ist nie Null (vom ersten Glied an)
theorem fib_pos (n : Nat) (h : 0 < n) : 0 < fib n := by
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

-- Die Kette wächst stetig
theorem fib_mono (n : Nat) : fib n ≤ fib (n + 1) := by
  induction n with
  | zero => exact Nat.zero_le _
  | succ m ih =>
    have h2 : fib (m + 1 + 1) = fib (m + 1) + fib m := GroDreier m
    omega

theorem fib_le (n : Nat) : ∀ m, n ≤ m → fib n ≤ fib m := by
  intro m
  induction m with
  | zero => intro h; exact Nat.le_of_eq (congrArg fib (by omega))
  | succ m ih =>
    intro h
    rcases Nat.eq_or_lt_of_le h with heq | hlt
    · exact Nat.le_of_eq (congrArg fib heq)
    · exact Nat.le_trans (ih (by omega)) (fib_mono m)

-- Die Kette bleibt unter der Hundert-Milliarden (bis Platz 52)
theorem fib_bound (n : Nat) (h : n ≤ 52) : fib n < 100000000000 := by
  have h52 : fib 52 < 100000000000 := by decide
  exact Nat.lt_of_le_of_lt (fib_le n 52 (by omega)) h52

-- DER PISANO-SPRUNG: nach 24 Schritten kehren die Reste bei 9 zurück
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

-- DER 24ER-RHYTHMUS: 24 Schritte weiter, gleiche Quersummen
theorem kette_24er_rhythmus :
    (List.range 24).map (fun k => q (fib (k + 27))) =
      (List.range 24).map (fun k => q (fib (k + 3))) := by
  apply List.map_congr_left
  intro k hk
  have hkr : k < 24 := List.mem_range.mp hk
  have h27 : fib (k + 27) = fib (k + 3 + 24) := rfl
  have ha : 0 < fib (k + 3 + 24) := fib_pos _ (by omega)
  have hb : 0 < fib (k + 3) := fib_pos _ (by omega)
  have hp := GroUnendlich (k + 3)
  rw [h27, q_neun _ ha (fib_bound _ (by omega)), q_neun _ hb (fib_bound _ (by omega))]
  omega

#print axioms GroRing24
#print axioms vier_paare
#print axioms dreh_tabelle
#print axioms achsen
#print axioms achsen_phase
#print axioms schatten_probe
#print axioms q_neun
#print axioms GroUnendlich
#print axioms kette_24er_rhythmus
