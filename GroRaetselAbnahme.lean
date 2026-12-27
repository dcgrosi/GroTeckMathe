import Lean

/- 27.12.2026\tGroRaetselAbnahme\tNavi\tGroTeckMathe\tGT-MAT-RAETSEL-ABNAHME-01
   Formale Antwortfassungen im angegebenen Modell; kein Millenniums-Beweis.
   R-08 ist eine dokumentierte Definition, kein mathematischer Satz. -/
namespace GroRaetselAbnahme

-- R-03: Spiegelung der inneren ganzzahligen Punkte.
theorem GroZwischenSpiegel (a b x : Int) (h1 : a < x) (h2 : x < b) :
    a < a+b-x ∧ a+b-x < b ∧ x+(a+b-x)=a+b ∧ a+b-(a+b-x)=x := by omega

-- R-05: Feste Schritte auf den acht aktiven Positionen, je Kosten 1.
def T (x : Nat) : Nat := match x with
  | 2 => 8 | 3 => 9 | 4 => 7 | 5 => 2 | 6 => 3 | 7 => 4 | 8 => 5 | 9 => 6 | _ => x

def S (x : Nat) : Nat := 11-x

def anwenden (w : List Bool) (x : Nat) : Nat :=
  w.foldl (fun u vor => if vor then T u else S u) x

def gut (w : List Bool) : Bool :=
  ([2,3,4,5,6,7,8,9] : List Nat).all (fun x => T (anwenden w x) == x)

def kurz : List (List Bool) := [[],[true],[false],[true,true],[true,false],[false,true],[false,false]]
def dreier : List (List Bool) := [[true,true,true],[true,true,false],[true,false,true],[true,false,false],[false,true,true],[false,true,false],[false,false,true],[false,false,false]]

theorem GroSTS : gut [false,true,false] = true := by decide
theorem GroKeinKuerzerer : kurz.all (fun w => !gut w) = true := by decide
theorem GroEinzigerDreier : dreier.filter gut = [[false,true,false]] := by decide
theorem GroVorwaertsFuenf : gut [true,true,true,true,true] = true := by decide
theorem GroVorwaertsNichtKuerzer : ([[],[true],[true,true],[true,true,true],[true,true,true,true]] : List (List Bool)).all (fun w => !gut w) = true := by decide

-- R-04: Umkehrfunktion auf dem Bild, ausserhalb als none darstellbar.
theorem GroRueckweg {X Y : Type} (T : X → Y) :
    (∃ R : Y → Option X, ∀ x, R (T x) = some x) ↔
    (∀ a b, T a = T b → a = b) := by
  classical
  constructor
  · rintro ⟨R, hR⟩ a b hab
    have hh : some a = some b := calc
      some a = R (T a) := (hR a).symm
      _ = R (T b) := congrArg R hab
      _ = some b := hR b
    exact Option.some.inj hh
  · intro h
    let R : Y → Option X := fun y => if hy : ∃ x, T x = y then some (Classical.choose hy) else none
    refine ⟨R, ?_⟩
    intro x
    have hx : ∃ z, T z = T x := ⟨x, rfl⟩
    change (if hy : ∃ z, T z = T x then some (Classical.choose hy) else none) = some x
    rw [dite_eq_left hx]
    exact congrArg some (h (Classical.choose hx) x (Classical.choose_spec hx))

-- U03: gerichteter Unterschied und Summe bestimmen beide Werte.
theorem GroPaarRueck (a b s d : Int) (hs : s = a+b) (hd : d = b-a) :
    2*a = s-d ∧ 2*b = s+d := by omega

theorem GroPaarEindeutig (a b c d : Int) (hs : a+b=c+d) (hd : b-a=d-c) :
    a=c ∧ b=d := by omega

theorem GroPaarBeispiel (a b : Int) (hs : a+b=10) (hd : b-a=4) : a=3 ∧ b=7 := by omega

theorem GroPaarKeine (a b : Int) (hs : a+b=10) (hd : b-a=3) : False := by omega

-- U01: Hinreichende Darstellung genau fuer eine definierte Zielfrage.
theorem GroHinreichend {X Y : Type} (T : X → Y) (Q : X → Bool) :
    (∃ g : Y → Bool, ∀ x, Q x = g (T x)) ↔
    (∀ a b, T a = T b → Q a = Q b) := by
  classical
  constructor
  · rintro ⟨g, hg⟩ a b hab
    rw [hg a, hg b, hab]
  · intro h
    let g : Y → Bool := fun y => if hy : ∃ x, T x = y then Q (Classical.choose hy) else false
    refine ⟨g, ?_⟩
    intro x
    have hx : ∃ z, T z = T x := ⟨x, rfl⟩
    change Q x = (if hy : ∃ z, T z = T x then Q (Classical.choose hy) else false)
    rw [dite_eq_left hx]
    exact h x (Classical.choose hx) (Classical.choose_spec hx).symm

#print axioms GroZwischenSpiegel
#print axioms GroSTS
#print axioms GroKeinKuerzerer
#print axioms GroEinzigerDreier
#print axioms GroVorwaertsFuenf
#print axioms GroVorwaertsNichtKuerzer
#print axioms GroRueckweg
#print axioms GroPaarRueck
#print axioms GroPaarEindeutig
#print axioms GroPaarBeispiel
#print axioms GroPaarKeine
#print axioms GroHinreichend

end GroRaetselAbnahme
/- 27.12.2026\tLean 4.37.1 geprüft; menschliche Abnahme offen\tNavi\tGroTeckMathe\tGT-MAT-RAETSEL-ABNAHME-01 -/
