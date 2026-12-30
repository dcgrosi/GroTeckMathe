/-
30.12.2026 | GT-RAETSEL-PR85-LEAN-RING | Dennis Christian Großer / Navi
ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial
Fin3-Quotientenlemma für den schriftlichen Kindringbeweis.
Die arithmetische Hebung M^L-I=3^s B_s für beliebige k ist hier
NICHT bewiesen. Geprüft werden die Konsequenzen der Verschiebung
auf den neun Hebungen (zwei Koordinaten in Fin 3).
-/
namespace GroKindringIndex

def index (d e u v : Fin 3) : Fin 3 := d * v - e * u

def phase (d u v : Fin 3) : Fin 3 := if d = 0 then v else u

-- Der konkrete Matrixrest B = [[1,1],[1,2]] ist invertierbar mod 3.
theorem GroMatrixRestNichtNull :
    ∀ a b : Fin 3, (a ≠ 0 ∨ b ≠ 0) →
      (a + b ≠ 0 ∨ a + 2 * b ≠ 0) := by decide

-- Die Ziffer bleibt unter jeder Verschiebung k*(d,e) erhalten.
theorem GroIndexErhaltung :
    ∀ d e u v k : Fin 3, index d e (u + k*d) (v + k*e) = index d e u v := by
  decide

-- Der Index trennt genau die Verschiebungsklassen.
set_option maxHeartbeats 0 in
theorem GroGleicherIndexGenauBahn :
    ∀ d e u v p q : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      (index d e u v = index d e p q ↔
        ∃ k : Fin 3, p = u + k*d ∧ q = v + k*e) := by
  decide

-- Alle drei Indizes kommen vor.
theorem GroDreiKindindizes :
    ∀ d e c : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      ∃ u v : Fin 3, index d e u v = c := by decide

-- Die drei Phasen einer Nichtnull-Verschiebung sind verschieden.
set_option maxHeartbeats 0 in
theorem GroDreiPhasen :
    ∀ d e u v k l : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      ((u + k*d = u + l*d ∧ v + k*e = v + l*e) ↔ k = l) := by
  decide

-- Kindindex und zweiter ternärer Wert ergeben zusammen den Rückweg.
set_option maxHeartbeats 0 in
theorem GroZweiZiffernRueckweg :
    ∀ d e u v p q : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      index d e u v = index d e p q →
      phase d u v = phase d p q → u = p ∧ v = q := by
  decide

-- Kein binäres Alphabet kann drei Kindindizes injektiv kodieren.
theorem GroKeinBinaererKindindex (f : Fin 3 → Fin 2) :
    ¬ (∀ a b : Fin 3, f a = f b → a = b) := by
  intro h
  have h01 : (f 0).val ≠ (f 1).val := by
    intro he
    have e : (0 : Fin 3) = 1 := h 0 1 (Fin.ext he)
    exact (by decide : (0 : Fin 3) ≠ 1) e
  have h02 : (f 0).val ≠ (f 2).val := by
    intro he
    have e : (0 : Fin 3) = 2 := h 0 2 (Fin.ext he)
    exact (by decide : (0 : Fin 3) ≠ 2) e
  have h12 : (f 1).val ≠ (f 2).val := by
    intro he
    have e : (1 : Fin 3) = 2 := h 1 2 (Fin.ext he)
    exact (by decide : (1 : Fin 3) ≠ 2) e
  have h0 := (f 0).isLt
  have h1 := (f 1).isLt
  have h2 := (f 2).isLt
  omega

#print axioms GroMatrixRestNichtNull
#print axioms GroIndexErhaltung
#print axioms GroGleicherIndexGenauBahn
#print axioms GroDreiKindindizes
#print axioms GroDreiPhasen
#print axioms GroZweiZiffernRueckweg
#print axioms GroKeinBinaererKindindex
end GroKindringIndex
