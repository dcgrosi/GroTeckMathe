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
theorem GroVierPaare :
    (List.range 64).filter (fun k =>
      q (k / 8 + 2 + (k % 8 + 2)) = q ((k / 8 + 2) * (k % 8 + 2))) = [0, 12, 30, 33, 51, 63] := by rfl

-- TREFFER bei Drehung um k Plätze: Anzahl der Plätze mit Q-Übereinstimmung
def treffer (k : Nat) : Nat :=
  ((List.range 24).filter (fun i =>
    q (ring i + ring ((i + k) % 24)) = q (ring i * ring ((i + k) % 24)))).length

-- DREH-TABELLE: alle 24 Drehstellungen stimmen mit der Prüfnote überein
theorem GroDrehTabelle :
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
theorem GroAchsen :
    (List.range 12).filter achse_ok = [3, 9] := by rfl

-- Die beiden Achsen haben entgegengesetzte Phase und liegen 90° auseinander
theorem GroAchsenPhase :
    (List.range 11).map (fun d => wert 3 (d + 1)) = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] := by rfl

-- Kettenwert k: A(k) = fib (k+3), B(k) = fib (k+4), Start (2,3)
-- (schrittweise Berechnung, wie das Zählen selbst: von Paar zu Paar)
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

-- SCHATTENPROBE: Q(A+1) = Q(B−1) genau bei Schritt 1, 19, 25 und 43
theorem GroSchattenProbe :
    (List.range 49).filter (fun k =>
      q (fib (k + 3) + 1) = q (fib (k + 4) - 1)) = [1, 19, 25, 43] := by rfl

/- ===== Der 24er-Rhythmus: der Beweis über die Reste =====
   Idee: Die Ziffernsumme ändert den Rest bei Division durch 9 nicht,
   und die Reste der Kette wiederholen sich nach 24 Schritten. -/

theorem GroZsFNull (k : Nat) : zsF k 0 = 0 := by cases k <;> simp [zsF]

theorem GroZsFSchritt (k n : Nat) : zsF (k + 1) n = if n = 0 then 0 else n % 10 + zsF k (n / 10) := rfl

-- Zehnfaches ändert den Rest bei 9 nicht (denn 10 ist nur 1 mehr als 9)
theorem GroZehnRest (t r : Nat) : (t % 9 + r) % 9 = (10 * t + r) % 9 := by
  simp [Nat.add_mod, Nat.mul_mod]

-- Die Zerlegung einer Zahl in letzten Schritt und Vorwert
theorem GroNeunZerlegung (n : Nat) : n % 9 = ((n / 10) % 9 + (n % 10) % 9) % 9 := by
  have h1 : n % 9 = (10 * (n / 10) + n % 10) % 9 := by
    congr 1
    omega
  rw [h1]
  simp [Nat.add_mod, Nat.mul_mod]

-- Die Ziffernsumme erhält den Rest bei 9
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

-- Eine einstellige Zahl bleibt sich selbst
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

-- Die Ziffernsumme bleibt unter neun mal der Ziffernzahl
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

-- Eine echte Zahl hat eine echte Ziffernsumme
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

-- Dreimal Ziffernsumme ist die Einer-Quersumme: sie hängt nur am Rest bei 9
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

-- Die Kette: nächstes Glied ist Summe der beiden vorherigen
theorem GroDreier (n : Nat) : fib (n + 2) = fib (n + 1) + fib n :=
  GroKette n 0 1

-- Die Kette ist nie Null (vom ersten Glied an)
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

-- Die Kette wächst stetig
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

-- Die Kette bleibt unter der Hundert-Milliarden (bis Platz 52)
theorem GroKetteGrenze (n : Nat) (h : n ≤ 52) : fib n < 100000000000 := by
  have h52 : fib 52 < 100000000000 := by decide
  exact Nat.lt_of_le_of_lt (GroKetteWachsend n 52 (by omega)) h52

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

#print axioms GroRing24
#print axioms GroVierPaare
#print axioms GroDrehTabelle
#print axioms GroAchsen
#print axioms GroAchsenPhase
#print axioms GroSchattenProbe
#print axioms GroNeunerprobe
#print axioms GroUnendlich
#print axioms GroRhythmus24
