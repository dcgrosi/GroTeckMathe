/- ===== Die Primzahlzwillinge: die Lücke gehört der 6 =====
   Zwillinge sind Primzahlen mit der Lücke 2: (3,5), (5,7), (11,13), ...
   Die Vermutung, dass es unendlich viele gibt, ist offen (seit 1849).
   Hier steht NICHT der Beweis der Vermutung - hier steht ein bewiesener
   Satz über die Lücke selbst: Bei jedem Zwilling über (3,5) fällt die
   Zahl in der Mitte der Lücke in die 6. Genau die Beobachtung, die die
   Rechenprobe unter 1.000.000 bestätigt (8168 von 8169 Paaren, einzige Ausnahme (3,5)). -/

def prim (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

-- Die Lücken-Zahl: bei jedem Zwilling p, p+2 mit p > 3 ist (p+1) durch 6 teilbar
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

-- Die Probe: die Zwillings-Anfänge unter 50
def teilerfrei : Nat → Nat → Bool
  | 0, _ => true
  | 1, _ => true
  | d + 1, n => if n % (d + 1) = 0 then false else teilerfrei d n

def primB (n : Nat) : Bool := if n < 2 then false else teilerfrei (n - 1) n

theorem GroProbeZwillinge50 :
    (List.range 50).filter (fun p => primB p && primB (p + 2)) = [3, 5, 11, 17, 29, 41] := by
  decide

#print axioms GroZwillingMitteSechs
#print axioms GroProbeZwillinge50
