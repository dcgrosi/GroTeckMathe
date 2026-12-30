/- 30.12.2026 | GT-MAT-FIB-3012 | Dennis C. Großer / ChatGPT
Die Fibonacci-Kette 2, 3, 5, 8, ... als gegenseitige Abhängigkeit:
Jedes aufeinanderfolgende Paar bestimmt den Nachfolger (Summe) und den
Vorgänger (Differenz). Ohne 2 keine 3, ohne 3 keine 2, ohne 3 keine 5,
ohne 5 keine 3, ohne 5 keine 8, ohne 8 keine 5, und so weiter.
Ohne Mathlib: nur Lean-Kern, Nat und Int.
-/
namespace GroFibonacciZweiDrei

-- Die Kette 2, 3, 5, 8, ... als Nat
def fib : Nat → Nat
  | 0 => 2
  | 1 => 3
  | n + 2 => fib (n + 1) + fib n

-- 1. Vorwärts: der Nachfolger ist die Summe der beiden Vorgänger
theorem GroVorwaerts (n : Nat) : fib (n + 2) = fib (n + 1) + fib n := rfl

-- 2. Rückwärts: die Summe ist kommutativ, also auch umgekehrt
theorem GroRueckwaerts (n : Nat) : fib n + fib (n + 1) = fib (n + 2) := by
  rw [Nat.add_comm, GroVorwaerts]

-- 3. Gegenseitige Bestimmung: aus zwei aufeinanderfolgenden Gliedern
--    folgt das nächste durch Addition, das vorherige durch Subtraktion.
theorem GroPaarBestimmtNaechstes (a b : Nat) (h : ∃ n, fib n = a ∧ fib (n + 1) = b) :
    ∃ n, fib n = a ∧ fib (n + 1) = b ∧ fib (n + 2) = a + b := by
  rcases h with ⟨n, hn, hn1⟩
  refine ⟨n, hn, hn1, ?_⟩
  rw [GroVorwaerts n, hn, hn1, Nat.add_comm]

theorem GroPaarBestimmtVorheriges (a b : Nat) (h : ∃ n, fib (n + 1) = a ∧ fib (n + 2) = b) :
    ∃ n, fib n = b - a ∧ fib (n + 1) = a ∧ fib (n + 2) = b := by
  rcases h with ⟨n, hn1, hn2⟩
  refine ⟨n, ?_, hn1, hn2⟩
  rw [GroVorwaerts n] at hn2
  omega

-- 4. Konkrete Instanzen der Kette: ohne 2 keine 3, ohne 3 keine 2, ...
theorem GroZweiDrei : fib 0 = 2 ∧ fib 1 = 3 := by decide

theorem GroOhneZweiKeineDrei : fib 1 = fib 0 + 1 := by decide

theorem GroOhneDreiKeinZwei : fib 0 = fib 1 - 1 := by decide

theorem GroDreiFuenf : fib 2 = fib 0 + fib 1 := by decide

theorem GroOhneDreiKeineFuenf : fib 2 = 5 := by decide

theorem GroOhneFuenfKeineDrei : fib 1 = fib 2 - fib 0 := by decide

theorem GroFuenfAcht : fib 3 = fib 1 + fib 2 := by decide

theorem GroOhneFuenfKeineAcht : fib 3 = 8 := by decide

theorem GroOhneAchtKeineFuenf : fib 2 = fib 3 - fib 1 := by decide

theorem GroAchtDreizehn : fib 4 = fib 2 + fib 3 := by decide

-- 5. Allgemeiner Satz: jedes Glied ist die Differenz der beiden folgenden
theorem GroJedesGliedIstDifferenz (n : Nat) : fib n = fib (n + 2) - fib (n + 1) := by
  rw [GroVorwaerts n]
  omega

-- 6. Hilfslemma: alle Glieder sind positiv
theorem GroPositiv (n : Nat) : 0 < fib n := by
  induction n with
  | zero => decide
  | succ n ih =>
    cases n with
    | zero => decide
    | succ k =>
      rw [GroVorwaerts (k + 1)]
      have h1 : 0 < fib k := GroPositiv k
      have h2 : 0 < fib (k + 1) := ih
      omega

-- 7. Allgemeiner Satz: die Kette ist streng monoton wachsend
theorem GroStrengWachsend (n : Nat) : fib n < fib (n + 1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [show fib (n + 1 + 1) = fib (n + 1) + fib n from GroVorwaerts n]
    have hpos : 0 < fib n := GroPositiv n
    omega

-- 8. Gegenseitige Abhängigkeit als Äquivalenz:
--    Zwei aufeinanderfolgende Glieder sind genau dann gegeben,
--    wenn Nachfolger und Vorgänger bestimmbar sind.
theorem GroGegenseitig (n : Nat) :
    fib (n + 2) = fib (n + 1) + fib n ∧ fib n = fib (n + 2) - fib (n + 1) := by
  constructor
  · exact GroVorwaerts n
  · exact GroJedesGliedIstDifferenz n

#print axioms GroVorwaerts
#print axioms GroRueckwaerts
#print axioms GroPaarBestimmtNaechstes
#print axioms GroPaarBestimmtVorheriges
#print axioms GroZweiDrei
#print axioms GroOhneZweiKeineDrei
#print axioms GroOhneDreiKeinZwei
#print axioms GroDreiFuenf
#print axioms GroOhneDreiKeineFuenf
#print axioms GroOhneFuenfKeineDrei
#print axioms GroFuenfAcht
#print axioms GroOhneFuenfKeineAcht
#print axioms GroOhneAchtKeineFuenf
#print axioms GroAchtDreizehn
#print axioms GroJedesGliedIstDifferenz
#print axioms GroPositiv
#print axioms GroStrengWachsend
#print axioms GroGegenseitig
end GroFibonacciZweiDrei
