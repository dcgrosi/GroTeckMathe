import Lean
/- Dennis Christian Großer · ORCID 0009-0001-0727-9505
   GT-EIGEN-2912-NEU · Ergänzende, abgegrenzte Aussagen. Bearbeitung Navi. -/
namespace GroWeitereRaetsel

-- R03. Nur ganzzahlige Zwischenpositionen, keine allgemeine Lernregel.
theorem GroZwischenMitte (a b : Int) (h : a < b) (he : (a+b) % 2 = 0) :
    ∃ x : Int, a < x ∧ x < b ∧ a+b-x=x ∧ ∀ y : Int, a+b-y=y → y=x := by
  refine ⟨(a+b)/2, ?_, ?_, ?_, ?_⟩
  · omega
  · omega
  · omega
  · intro y hy
    omega

theorem GroKeineMitteUngerade (a b : Int) (h : (a+b) % 2 = 1) :
    ¬ ∃ x : Int, a+b-x=x := by
  intro ⟨x, hx⟩
  omega

-- R07. Bekannte euklidische Invarianz für natürliche Startzahlen.
theorem GroTripleGgt (a b : Nat) :
    Nat.gcd a (a+b) = Nat.gcd a b ∧ Nat.gcd b (a+b) = Nat.gcd a b := by
  exact ⟨Nat.gcd_self_add_right a b, (Nat.gcd_add_self_right b a).trans (Nat.gcd_comm b a)⟩

def paar (a b : Nat) : Nat → Nat × Nat
  | 0 => (a,b)
  | n+1 => let p := paar a b n; (p.2, p.1+p.2)

theorem GroKettenGgt (a b n : Nat) :
    Nat.gcd (paar a b n).1 (paar a b n).2 = Nat.gcd a b := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change Nat.gcd (paar a b n).2 ((paar a b n).1+(paar a b n).2) = Nat.gcd a b
    exact (GroTripleGgt _ _).2.trans ih

theorem GroKetteTripleTeilerfremd (a b n : Nat) (h : Nat.gcd a b = 1) :
    let p := paar a b n
    Nat.gcd p.1 p.2 = 1 ∧ Nat.gcd p.1 (p.1+p.2) = 1 ∧ Nat.gcd p.2 (p.1+p.2) = 1 := by
  dsimp
  have h0 := (GroKettenGgt a b n).trans h
  exact ⟨h0, (GroTripleGgt _ _).1.trans h0, (GroTripleGgt _ _).2.trans h0⟩

-- U04. Expliziter Relationserhalt mit erreichbarem Rückweg.
theorem GroBezugTransport {X Y : Type} (f : X → Y) (R : X → X → Prop) (S : Y → Y → Prop)
    (hf : ∀ y, ∃ x, f x = y) (h : ∀ a b, R a b ↔ S (f a) (f b)) :
    (∃ a b, R a b) ↔ (∃ a b, S a b) := by
  constructor
  · rintro ⟨a,b,hab⟩
    exact ⟨f a, f b, (h a b).mp hab⟩
  · rintro ⟨a,b,hab⟩
    obtain ⟨x,hx⟩ := hf a
    obtain ⟨y,hy⟩ := hf b
    exact ⟨x,y,(h x y).mpr (by simpa [hx,hy] using hab)⟩

-- Gleiches ungewichtetes Bild impliziert keine Gewichtsgleichheit.
def gewichtA (a b : Fin 2) : Nat := if a=b then 0 else 1
def gewichtB (a b : Fin 2) : Nat := if a=b then 0 else 2

theorem GroGleicheKanteAnderesGewicht :
    (∀ a b : Fin 2, gewichtA a b > 0 ↔ gewichtB a b > 0) ∧
      gewichtA 0 1 ≠ gewichtB 0 1 := by decide

#print axioms GroZwischenMitte
#print axioms GroKeineMitteUngerade
#print axioms GroTripleGgt
#print axioms GroKettenGgt
#print axioms GroKetteTripleTeilerfremd
#print axioms GroBezugTransport
#print axioms GroGleicheKanteAnderesGewicht
end GroWeitereRaetsel

/- Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GT-EIGEN-2912-NEU · Intern, fachliche Abnahme offen. -/
