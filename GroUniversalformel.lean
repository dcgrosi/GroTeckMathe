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
