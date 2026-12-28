/- GroTeck – Paket C: R-02 Fünfeck unter UP-O-10 / Modell B.
   Begleitdatei von Sunny, 28.12.2026. Entwurf, noch nicht abgenommen, noch nicht im Repository.


   Nur Lean-4-Kern, Lean v4.37.1, kein Import, kein Mathlib, kein sorry.


   Was diese Datei formal prüft (nur ganze Zahlen):
   1. Dennis' Kette ab 2, 3: groKette23, die ersten Glieder 2, 3, 5, 8, 13, 21, 34
      und die diskrete Grundgleichung groKette23 (n + 2) = groKette23 n + groKette23 (n + 1).
   2. gro_fuenfeck_winkel_eindeutig: für jede natürliche Zahl n gilt
      n * 72 = 360 genau dann, wenn n = 5. Dazu 2 * 36 = 72 und 5 * 72 = 360.
   3. gro_phi_gleichung_kein_ganzzahlig: keine ganze Zahl k erfüllt k * k = k + 1.
      Die Gleichung x * x = x + 1 ist die Gleichung des Goldenen Schnitts
      (phi = (1 + sqrt 5) / 2 erfüllt sie). Der Satz zeigt, dass phi keine ganze Zahl ist.
      Das ist noch nicht der Nachweis, dass phi irrational ist: dafür müsste man
      zusätzlich zeigen, dass auch kein gekürzter Bruch p / q die Gleichung erfüllt.
      Dieser Schritt steht hier nicht.
   4. gro_fuenfeck_ausschluss_n_klein: bei der 360-Grad-Teilung mit 72-Grad-Schritt
      passen 3, 4 und 6 nicht: 3 * 72 < 360, 4 * 72 < 360, 6 * 72 > 360.


   Was diese Datei NICHT prüft (klassische reelle Analysis, außerhalb des
   Mathlib-freien Lean-Kerns):
   - dass der Grenzwert der Verhältnisse aufeinanderfolgender Kettenglieder
     der Goldene Schnitt phi ist,
   - arccos (phi / 2) = 36 Grad,
   - dass für ganze n >= 3 die Zahl n = 5 die einzige Lösung von
     2 * cos (pi / n) = phi ist.
     Begründung dort: 2 * cos (pi / n) wächst für n >= 3 streng, und
     2 * cos (pi / 4) = sqrt 2 ≈ 1,414 < phi ≈ 1,618 = 2 * cos (pi / 5)
     < sqrt 3 ≈ 1,732 = 2 * cos (pi / 6).
     Also ist n = 4 zu klein, n = 6 zu groß, und nur n = 5 trifft.
   Die Winkel 36, 72 und 360 stehen hier nur als ganze Gradzahlen.
   Dass 72 Grad der Mittelpunktswinkel des regelmäßigen Fünfecks ist
   (360 / 5), wird hier nicht formalisiert. Der Innenwinkel des regelmäßigen
   Fünfecks ist 108 Grad, nicht 72 Grad.


   Ehrliche Grenze zu R-02:
   Die Winkelgleichung 2 * cos (pi / n) = phi und die regelmäßige Anordnung
   sind Zusatzannahmen (UP-O-10 / Modell B). Sie folgen nicht aus U-B-U allein.
   Unterschied, Bezug und Erhaltung allein legen keine bestimmte Geometrie,
   keinen Winkel und keine Eckenzahl fest. Diese Kernfrage bleibt offen. -/


namespace GroFuenfeckModellB


/-- Dennis' Kette ab 2, 3: 0 ↦ 2, 1 ↦ 3, n + 2 ↦ Summe der beiden Vorgänger. -/
def groKette23 : Nat → Nat
  | 0 => 2
  | 1 => 3
  | n + 2 => groKette23 n + groKette23 (n + 1)


-- Die ersten sieben Glieder: 2, 3, 5, 8, 13, 21, 34.
theorem gro_kette23_erste_glieder :
    groKette23 0 = 2 ∧ groKette23 1 = 3 ∧ groKette23 2 = 5 ∧ groKette23 3 = 8 ∧
    groKette23 4 = 13 ∧ groKette23 5 = 21 ∧ groKette23 6 = 34 := by
  decide


-- Diskrete Grundgleichung der Kette, direkt aus der Definition.
theorem gro_kette23_grundgleichung (n : Nat) :
    groKette23 (n + 2) = groKette23 n + groKette23 (n + 1) :=
  rfl


-- 2 * 36 = 72.
theorem gro_zwei_mal_36 : 2 * 36 = 72 := by
  decide


-- 5 * 72 = 360.
theorem gro_fuenf_mal_72 : 5 * 72 = 360 := by
  decide


-- Für jede natürliche Zahl n: n * 72 = 360 genau dann, wenn n = 5.
theorem gro_fuenfeck_winkel_eindeutig (n : Nat) : n * 72 = 360 ↔ n = 5 := by
  constructor
  · intro h
    by_cases hle : n ≤ 5
    · -- n ist 0, 1, 2, 3, 4 oder 5; nur 5 erfüllt die Gleichung.
      have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 := by omega
      rcases this with h0 | h1 | h2 | h3 | h4 | h5
      · subst h0; exact absurd h (by decide)
      · subst h1; exact absurd h (by decide)
      · subst h2; exact absurd h (by decide)
      · subst h3; exact absurd h (by decide)
      · subst h4; exact absurd h (by decide)
      · exact h5
    · -- n ≥ 6: dann ist n * 72 ≥ 432 > 360.
      have h6 : 6 ≤ n := by omega
      have : 6 * 72 ≤ n * 72 := Nat.mul_le_mul_right 72 h6
      omega
  · intro h
    subst h
    decide


-- Keine ganze Zahl k erfüllt k * k = k + 1.
-- Damit ist die Lösung phi der Gleichung x * x = x + 1 keine ganze Zahl.
theorem gro_phi_gleichung_kein_ganzzahlig (k : Int) : k * k ≠ k + 1 := by
  intro h
  by_cases h2 : 2 ≤ k
  · -- k ≥ 2: dann k * k ≥ 2 * k = k + k ≥ k + 2 > k + 1.
    have hmul : 2 * k ≤ k * k := Int.mul_le_mul_of_nonneg_right h2 (by omega)
    omega
  · by_cases hm : k ≤ -1
    · -- k ≤ -1: dann 1 ≤ k * k, aber k + 1 ≤ 0.
      have hmul : (-1) * k ≤ k * k := by
        have := Int.mul_le_mul_of_nonpos_right hm (by omega : k ≤ 0)
        -- (-1) * k = -k, und k * k bleibt.
        simpa [Int.neg_mul] using this
      -- Aus k ≤ -1 folgt 1 ≤ -k = (-1) * k ≤ k * k, und k + 1 ≤ 0.
      omega
    · -- Übrig bleiben k = 0 und k = 1.
      have : k = 0 ∨ k = 1 := by omega
      rcases this with h0 | h1
      · subst h0; exact absurd h (by decide)
      · subst h1; exact absurd h (by decide)


-- Ausschluss von n = 3, 4, 6 bei der 360-Grad-Teilung mit 72-Grad-Schritt.
theorem gro_fuenfeck_ausschluss_n_klein :
    3 * 72 < 360 ∧ 4 * 72 < 360 ∧ 6 * 72 > 360 := by
  decide


#print axioms gro_kette23_erste_glieder
#print axioms gro_kette23_grundgleichung
#print axioms gro_zwei_mal_36
#print axioms gro_fuenf_mal_72
#print axioms gro_fuenfeck_winkel_eindeutig
#print axioms gro_phi_gleichung_kein_ganzzahlig
#print axioms gro_fuenfeck_ausschluss_n_klein


end GroFuenfeckModellB

/-
Status-Nachtrag 28.12.2026, Vibe:
Die obige Entwurfszeile bleibt als Originaltext erhalten.
Dennis hat die Veröffentlichung in dcgrosi/GroTeckRaetsel ausdrücklich gewählt.
Diese Datei ist ein öffentlicher Entwurf und keine fachliche Abnahme.
R-02, UP-O-10 und Modell B bleiben offen und nicht freigegeben.
-/
