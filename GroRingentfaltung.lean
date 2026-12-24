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
