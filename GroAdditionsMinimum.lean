/-
30.12.2026 | GT-RAETSEL-PR85-LEAN-ADD | Dennis Christian Großer / Navi
ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial
Forschungsimpuls: kleinste sinnvolle Verbindung; Anknüpfung an Sunnys R-01.
Zwei Regeln charakterisieren Addition auf Nat; keine Herleitung aus U-B-U allein.
-/
namespace GroAdditionsMinimum

def Einerschritt (F : Nat → Nat → Nat) : Prop :=
  ∀ a, F a 1 = a + 1

def LokaleGruppierung (F : Nat → Nat → Nat) : Prop :=
  ∀ a b, F a (F b 1) = F (F a b) 1

theorem GroNeutralitaetFolgt (F : Nat → Nat → Nat)
    (hA : Einerschritt F) (hB : LokaleGruppierung F) (a : Nat) :
    F a 0 = a := by
  have h := hB a 0
  rw [hA 0] at h
  change F a 1 = F (F a 0) 1 at h
  rw [hA a, hA (F a 0)] at h
  omega

theorem GroAdditionAusZweiRegeln (F : Nat → Nat → Nat)
    (hA : Einerschritt F) (hB : LokaleGruppierung F) :
    ∀ a b, F a b = a + b := by
  intro a b
  induction b with
  | zero =>
    simpa using GroNeutralitaetFolgt F hA hB a
  | succ b ih =>
    have h := hB a b
    rw [hA b, hA (F a b)] at h
    change F a (b + 1) = a + (b + 1)
    rw [h, ih]
    rfl

theorem GroZweiRegelnGenauAddition (F : Nat → Nat → Nat) :
    (Einerschritt F ∧ LokaleGruppierung F) ↔ (∀ a b, F a b = a + b) := by
  constructor
  · intro h
    exact GroAdditionAusZweiRegeln F h.1 h.2
  · intro h
    constructor
    · intro a
      exact h a 1
    · intro a b
      simp only [h, Nat.add_assoc]

def GegenmodellOhneEinerschritt (a b : Nat) := a + b + a * b

theorem GroGruppierungOhneEinerschritt :
    LokaleGruppierung GegenmodellOhneEinerschritt := by
  intro a b
  simp only [GegenmodellOhneEinerschritt, Nat.mul_add, Nat.mul_one]
  omega

theorem GroEinerschrittFehlt : ¬ Einerschritt GegenmodellOhneEinerschritt := by
  intro h
  have e := h 1
  change 3 = 2 at e
  omega

def GegenmodellOhneGruppierung (a b : Nat) := a + b + (a - 1) * (b - 1)

theorem GroEinerschrittOhneGruppierung :
    Einerschritt GegenmodellOhneGruppierung := by
  intro a
  simp [GegenmodellOhneGruppierung]

theorem GroGruppierungFehlt : ¬ LokaleGruppierung GegenmodellOhneGruppierung := by
  intro h
  have e := h 2 2
  change 7 = 6 at e
  omega

#print axioms GroNeutralitaetFolgt
#print axioms GroAdditionAusZweiRegeln
#print axioms GroZweiRegelnGenauAddition
#print axioms GroGruppierungOhneEinerschritt
#print axioms GroEinerschrittFehlt
#print axioms GroEinerschrittOhneGruppierung
#print axioms GroGruppierungFehlt
end GroAdditionsMinimum
