import Lean

/- Dennis Christian Großer · ORCID 0009-0001-0727-9505
   GT-EIGEN-2912-NEU · Formale Teilantworten · intern
   Bearbeitung Navi. Keine allgemeine fachliche oder Millennium-Lösung. -/
namespace GroEigeneRaetsel

-- R-01/U02: Indikatorzählung über derselben endlichen Grundliste.
def zaehle {α : Type} (p : α → Bool) : List α → Nat
  | [] => 0
  | x :: xs => (if p x then 1 else 0) + zaehle p xs

theorem GroVereinigungMitSchnitt {α : Type} (p q : α → Bool) (xs : List α) :
    zaehle (fun x => p x || q x) xs + zaehle (fun x => p x && q x) xs =
      zaehle p xs + zaehle q xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases hp : p x <;> cases hq : q x <;> simp [zaehle, hp, hq] <;> omega

-- Unter ausdrücklicher lokaler Additivitätsannahme, nicht allein aus U-B-U.
theorem GroNormierteAnzahl {α : Type} (v : List α → Nat)
    (h0 : v [] = 0) (hstep : ∀ x xs, x ∉ xs → v (x :: xs) = v xs + 1)
    (xs : List α) (h : xs.Nodup) : v xs = xs.length := by
  induction xs with
  | nil => simpa using h0
  | cons x xs ih =>
    obtain ⟨hx, hxs⟩ := List.nodup_cons.mp h
    rw [hstep x xs hx, ih hxs]
    rfl

-- U01/R04/U03: beliebige Zielwerte; Dekoder nur auf dem erreichbaren Bild.
def Bild {X Y : Type} (H : X → Y) := {y : Y // ∃ x, H x = y}

theorem GroFaserKriterium {X Y Z : Type} (H : X → Y) (Q : X → Z) :
    (∃ g : Bild H → Z, ∀ x, g ⟨H x, ⟨x, rfl⟩⟩ = Q x) ↔
    (∀ a b, H a = H b → Q a = Q b) := by
  classical
  constructor
  · rintro ⟨g, hg⟩ a b h
    have e : (⟨H a, ⟨a, rfl⟩⟩ : Bild H) = ⟨H b, ⟨b, rfl⟩⟩ := Subtype.ext h
    exact (hg a).symm.trans ((congrArg g e).trans (hg b))
  · intro h
    let g : Bild H → Z := fun y => Q (Classical.choose y.property)
    refine ⟨g, ?_⟩
    intro x
    exact h _ x (Classical.choose_spec (show ∃ a, H a = H x from ⟨x, rfl⟩))

theorem GroZusatzcodeKriterium {X Y Z L : Type} (H : X → Y) (Q : X → Z) (C : X → L) :
    (∃ g : Bild (fun x => (H x, C x)) → Z,
      ∀ x, g ⟨(H x, C x), ⟨x, rfl⟩⟩ = Q x) ↔
    (∀ a b, H a = H b → C a = C b → Q a = Q b) := by
  rw [GroFaserKriterium]
  constructor
  · intro h a b hab hc
    exact h a b (Prod.ext hab hc)
  · intro h a b he
    exact h a b (congrArg Prod.fst he) (congrArg Prod.snd he)

-- R-05: acht Positionen 0..7 kodieren exakt 2..9; true=T, false=S.
def T (x : Fin 8) : Fin 8 := match x.val with
  | 0 => 6 | 1 => 7 | 2 => 5 | 3 => 0 | 4 => 1 | 5 => 2 | 6 => 3 | _ => 4

def S (x : Fin 8) : Fin 8 := ⟨7-x.val, by omega⟩

def tPot : Nat → Fin 8 → Fin 8
  | 0, x => x
  | n+1, x => T (tPot n x)

def normal (k : Fin 6) (b : Bool) (x : Fin 8) : Fin 8 :=
  if b then S (tPot k.val x) else tPot k.val x

def schub (k : Fin 6) (b : Bool) : Fin 6 :=
  ⟨(k.val + if b then 5 else 1) % 6, Nat.mod_lt _ (by decide)⟩

theorem GroNormalT : ∀ k : Fin 6, ∀ b : Bool, ∀ x : Fin 8,
    T (normal k b x) = normal (schub k b) b x := by decide

theorem GroNormalS : ∀ k : Fin 6, ∀ b : Bool, ∀ x : Fin 8,
    S (normal k b x) = normal k (!b) x := by decide

theorem GroZielNormal : ∀ k : Fin 6, ∀ b : Bool,
    (∀ x : Fin 8, normal k b x = normal 5 false x) → k = 5 ∧ b = false := by decide

-- Verarbeitung von rechts nach links. STS und TTTTT sind symmetrische Wörter.
def wort : List Bool → Fin 8 → Fin 8
  | [], x => x
  | b :: w, x => if b then T (wort w x) else S (wort w x)

def zustand : List Bool → Fin 6 × Bool
  | [] => (0,false)
  | b :: w => if b then (schub (zustand w).1 (zustand w).2, (zustand w).2)
              else ((zustand w).1, !(zustand w).2)

theorem GroNormalWort (w : List Bool) (x : Fin 8) :
    wort w x = normal (zustand w).1 (zustand w).2 x := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    cases b
    · simp [wort, zustand, ih, GroNormalS]
    · simp [wort, zustand, ih, GroNormalT]

def anzahlT : List Bool → Nat
  | [] => 0
  | b :: w => if b then anzahlT w + 1 else anzahlT w

def anzahlS : List Bool → Nat
  | [] => 0
  | b :: w => if b then anzahlS w else anzahlS w + 1

theorem GroParitaet (w : List Bool) :
    ((zustand w).2 = false → anzahlS w % 2 = 0) ∧
    ((zustand w).2 = true → anzahlS w % 2 = 1) := by
  induction w with
  | nil => simp [zustand, anzahlS]
  | cons b w ih =>
    cases b
    · cases h : (zustand w).2 <;> simp [zustand, anzahlS, h] at ih ⊢ <;> omega
    · simpa [zustand, anzahlS] using ih

theorem GroOhneS (w : List Bool) (h : anzahlS w = 0) :
    (zustand w).1.val = anzahlT w % 6 ∧ (zustand w).2 = false := by
  induction w with
  | nil => decide
  | cons b w ih =>
    cases b
    · simp [anzahlS] at h
    · have h' : anzahlS w = 0 := by simpa [anzahlS] using h
      obtain ⟨hk, hf⟩ := ih h'
      simp [zustand, anzahlT, schub, hf, hk]

theorem GroOhneT (w : List Bool) (h : anzahlT w = 0) :
    (zustand w).1.val = 0 := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    cases b
    · exact ih (by simpa [anzahlT] using h)
    · simp [anzahlT] at h

def kostet (w : List Bool) (t s : Nat) : Nat := anzahlT w * t + anzahlS w * s

def Ziel (w : List Bool) : Prop := ∀ x : Fin 8, wort w x = normal 5 false x

theorem GroKostenUntereSchranke (w : List Bool) (t s : Nat) (h : Ziel w) :
    min (5*t) (t+2*s) ≤ kostet w t s := by
  have hn : ∀ x : Fin 8, normal (zustand w).1 (zustand w).2 x = normal 5 false x := by
    intro x
    rw [← GroNormalWort w x]
    exact h x
  obtain ⟨hk, hb⟩ := GroZielNormal _ _ hn
  have hk5 : (zustand w).1.val = 5 := congrArg Fin.val hk
  by_cases hs : anzahlS w = 0
  · have k := (GroOhneS w hs).1
    have ht : 5 ≤ anzahlT w := by omega
    have hmul := Nat.mul_le_mul_right t ht
    exact Nat.le_trans (Nat.min_le_left _ _) (by simpa [kostet, hs] using hmul)
  · have hp := (GroParitaet w).1 hb
    have hs2 : 2 ≤ anzahlS w := by omega
    have ht1 : 1 ≤ anzahlT w := by
      by_cases hc : anzahlT w = 0
      · have hz := GroOhneT w hc
        omega
      · omega
    have hmul := Nat.add_le_add (Nat.mul_le_mul_right t ht1) (Nat.mul_le_mul_right s hs2)
    exact Nat.le_trans (Nat.min_le_right _ _) (by simpa [kostet] using hmul)

theorem GroFuenfT : Ziel [true,true,true,true,true] := by unfold Ziel; decide

theorem GroSTS : Ziel [false,true,false] := by unfold Ziel; decide

theorem GroGewichtetesMinimum (t s : Nat) :
    (∃ w, Ziel w ∧ kostet w t s = min (5*t) (t+2*s)) ∧
    (∀ w, Ziel w → min (5*t) (t+2*s) ≤ kostet w t s) := by
  refine ⟨?_, fun w h => GroKostenUntereSchranke w t s h⟩
  by_cases h : 5*t ≤ t+2*s
  · refine ⟨[true,true,true,true,true], GroFuenfT, ?_⟩
    simp [kostet, anzahlT, anzahlS, Nat.min_eq_left h]
  · refine ⟨[false,true,false], GroSTS, ?_⟩
    simp [kostet, anzahlT, anzahlS, Nat.min_eq_right (by omega : t+2*s ≤ 5*t)]

#print axioms GroVereinigungMitSchnitt
#print axioms GroNormierteAnzahl
#print axioms GroFaserKriterium
#print axioms GroZusatzcodeKriterium
#print axioms GroNormalT
#print axioms GroNormalS
#print axioms GroZielNormal
#print axioms GroNormalWort
#print axioms GroParitaet
#print axioms GroOhneS
#print axioms GroOhneT
#print axioms GroKostenUntereSchranke
#print axioms GroFuenfT
#print axioms GroSTS
#print axioms GroGewichtetesMinimum
end GroEigeneRaetsel

/- Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GT-EIGEN-2912-NEU · Intern, fachliche Abnahme offen. -/
