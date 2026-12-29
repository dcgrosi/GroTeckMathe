/- GroTeck Ketten-Schatten-Verbund mit expliziter Ring-Anbindung
   Entwurf 29.12.2026
   Plus- und Minus-Ketten, Schatten, und die endlichen periodischen Bahnen.
   Kein sorry.
-/

namespace GroKettenSchatten

def fibPlus : Nat → Int
  | 0 => 2
  | 1 => 3
  | n + 2 => fibPlus (n + 1) + fibPlus n

def fibMinus : Nat → Int
  | 0 => -2
  | 1 => -3
  | n + 2 => fibMinus (n + 1) + fibMinus n

-- Digitale Wurzel / Schatten (Vorzeichen erhalten)
def schatten (x : Int) : Int :=
  if x = 0 then 0
  else
    let s := if 0 < x then (1 : Int) else -1
    let ax := Int.natAbs x
    s * ((ax - 1) % 9 + 1)

theorem GroKettenSpiegel : (n : Nat) → fibMinus n = -fibPlus n
  | 0 => rfl
  | 1 => rfl
  | n + 2 => by
    have h1 := GroKettenSpiegel (n + 1)
    have h0 := GroKettenSpiegel n
    simp only [fibMinus, fibPlus]
    omega

theorem GroSchattenSpiegel (x : Int) : schatten (-x) = -schatten x := by
  by_cases hx : x = 0
  · subst x
    decide
  · have hn : -x ≠ 0 := by omega
    by_cases hp : 0 < x
    · have hnp : ¬ x < 0 := by omega
      simp [schatten, hx, hn, hp, hnp, Int.natAbs_neg]
    · have hnp : x < 0 := by omega
      simp [schatten, hx, hn, hp, hnp, Int.natAbs_neg]

-- Endliche Schattenprobe (erste 12)
theorem GroSchattenProbe :
    schatten (fibPlus 0) = 2 ∧ schatten (fibMinus 0) = -2 ∧
    schatten (fibPlus 1) = 3 ∧ schatten (fibMinus 1) = -3 ∧
    schatten (fibPlus 2) = 5 ∧ schatten (fibMinus 2) = -5 ∧
    schatten (fibPlus 3) = 8 ∧ schatten (fibMinus 3) = -8 ∧
    schatten (fibPlus 4) = 4 ∧ schatten (fibMinus 4) = -4 ∧
    schatten (fibPlus 5) = 3 ∧ schatten (fibMinus 5) = -3 ∧
    schatten (fibPlus 6) = 7 ∧ schatten (fibMinus 6) = -7 ∧
    schatten (fibPlus 7) = 1 ∧ schatten (fibMinus 7) = -1 ∧
    schatten (fibPlus 8) = 8 ∧ schatten (fibMinus 8) = -8 ∧
    schatten (fibPlus 9) = 9 ∧ schatten (fibMinus 9) = -9 ∧
    schatten (fibPlus 10) = 8 ∧ schatten (fibMinus 10) = -8 ∧
    schatten (fibPlus 11) = 8 ∧ schatten (fibMinus 11) = -8 := by
  decide

-- Explizite Anbindung an den 24er-Rhythmus:
-- Die Schatten der Plus-Kette über 24 Schritte und das Spiegelbild der Minus-Kette
def schattenPlus24 : List Int :=
  (List.range 24).map (fun i => schatten (fibPlus i))

def schattenMinus24 : List Int :=
  (List.range 24).map (fun i => schatten (fibMinus i))

theorem GroRing24Spiegel :
    schattenMinus24 = schattenPlus24.map (fun x => -x) := by
  simp [schattenMinus24, schattenPlus24, List.map_map, Function.comp_def, GroKettenSpiegel, GroSchattenSpiegel]

-- Analog für den 72er (erste 72 Schritte)
def schattenPlus72 : List Int :=
  (List.range 72).map (fun i => schatten (fibPlus i))

def schattenMinus72 : List Int :=
  (List.range 72).map (fun i => schatten (fibMinus i))

theorem GroRing72Spiegel :
    schattenMinus72 = schattenPlus72.map (fun x => -x) := by
  simp [schattenMinus72, schattenPlus72, List.map_map, Function.comp_def, GroKettenSpiegel, GroSchattenSpiegel]

#print axioms GroKettenSpiegel
#print axioms GroSchattenSpiegel
#print axioms GroSchattenProbe
#print axioms GroRing24Spiegel
#print axioms GroRing72Spiegel

end GroKettenSchatten

