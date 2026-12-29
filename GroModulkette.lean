/- 29.12.2026 | Modulketten | Dennis C. Großer | GroTeck | GT-MAT-M07-L
   Formulierung mit ChatGPT. Lean-Kern ohne Mathlib.
   P i enthält alle an Stufe i verfügbaren Daten. -/
namespace GroKette

variable {X A : Type} {S : Nat → Type}
variable (P : (i : Nat) → X → S i) (Q : X → A)

def Erhaelt (i : Nat) : Prop :=
  ∀ x y, P i x = P i y → Q x = Q y

def Erreichbar (i : Nat) := {s : S i // ∃ x, P i x = s}

def Liest (i : Nat) : Prop :=
  ∃ g : Erreichbar P i → A, ∀ x, g ⟨P i x, x, rfl⟩ = Q x

theorem AntwortKriterium (i : Nat) : Liest P Q i ↔ Erhaelt P Q i := by
  constructor
  · rintro ⟨g, hg⟩ x y h
    have e : (⟨P i x, x, rfl⟩ : Erreichbar P i) = ⟨P i y, y, rfl⟩ :=
      Subtype.ext h
    exact (hg x).symm.trans ((congrArg g e).trans (hg y))
  · intro h
    refine ⟨fun s => Q (Classical.choose s.property), ?_⟩
    intro x
    let s : Erreichbar P i := ⟨P i x, x, rfl⟩
    exact h _ x (Classical.choose_spec s.property)

variable (T : (i : Nat) → S i → S (i+1))
variable (schritt : ∀ i x, P (i+1) x = T i (P i x))

include T schritt in
theorem GleichBleibtGleich {i n : Nat} (h : i ≤ n) {x y : X}
    (e : P i x = P i y) : P n x = P n y := by
  induction h with
  | refl => exact e
  | step h ih => rw [schritt, schritt, ih]

include T schritt in
theorem Kettensatz (n : Nat) :
    Liest P Q n ↔ ∀ i, i ≤ n → Erhaelt P Q i := by
  constructor
  · intro hn i hi x y e
    exact (AntwortKriterium P Q n).mp hn x y
      (GleichBleibtGleich P T schritt hi e)
  · intro h
    exact (AntwortKriterium P Q n).mpr (h n (Nat.le_refl n))

include T schritt in
theorem VerlustBleibt {i n : Nat} (h : i ≤ n) {x y : X}
    (e : P i x = P i y) (v : Q x ≠ Q y) : ¬ Liest P Q n := by
  intro lesbar
  exact v ((Kettensatz P Q T schritt n).mp lesbar i h x y e)

theorem AlleFragen (i : Nat) :
    (∀ q : X → Bool, Liest P q i) ↔ (∀ x y, P i x = P i y → x = y) := by
  classical
  constructor
  · intro h x y e
    let q : X → Bool := fun z => decide (x = z)
    have he := (AntwortKriterium P q i).mp (h q) x y e
    simpa [q] using he
  · intro h q
    exact (AntwortKriterium P q i).mpr (fun x y e => congrArg q (h x y e))

-- Zwei Knoten mit derselben Originalkennung x. Keine Annahme über reale Netze.
theorem ZweiKnoten {B C : Type} (u : X → B) (v : X → C) :
    Liest (S := fun _ => B × C) (fun _ x => (u x, v x)) Q 0 ↔
    ∀ x y, u x = u y → v x = v y → Q x = Q y := by
  rw [AntwortKriterium]
  constructor
  · intro h x y hu hv
    exact h x y (Prod.ext hu hv)
  · intro h x y e
    exact h x y (congrArg Prod.fst e) (congrArg Prod.snd e)

theorem KopieReichtNicht {B C : Type} (u : X → B) (f : B → C)
    (x y : X) (e : u x = u y) (v : Q x ≠ Q y) :
    ¬ Liest (S := fun _ => B × C) (fun _ z => (u z, f (u z))) Q 0 := by
  intro lesbar
  exact v ((ZweiKnoten Q u (fun z => f (u z))).mp lesbar x y e (congrArg f e))

#print axioms ZweiKnoten
#print axioms KopieReichtNicht
#print axioms AntwortKriterium
#print axioms GleichBleibtGleich
#print axioms Kettensatz
#print axioms VerlustBleibt
#print axioms AlleFragen
end GroKette
