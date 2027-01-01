import Std
/- GT-MAT-SUDOKU-TRANSFER-0101 · Dennis Christian Großer · ORCID 0009-0001-0727-9505
   Research impulse Dennis; formalization with Navi (AI). Scoped partial statements.
   R-05 original: GroRaetselAbnahme.lean, positions 2..9; here coded as Fin 8 by subtracting 2.
   U04: conjugacy/return; W-01: joint weights, integer (or common-denominator) masses.
   No general Millennium or unrestricted graph/linear-dimension theorem. -/
namespace GroSudokuTransfer

def T (x : Fin 8) : Fin 8 :=
  match x.val with
  | 0 => 6 | 1 => 7 | 2 => 5 | 3 => 0
  | 4 => 1 | 5 => 2 | 6 => 3 | _ => 4

def S (x : Fin 8) : Fin 8 := ⟨7-x.val, by omega⟩
def Ti (x : Fin 8) : Fin 8 :=
  match x.val with
  | 0 => 3 | 1 => 4 | 2 => 5 | 3 => 6
  | 4 => 7 | 5 => 2 | 6 => 0 | _ => 1

def step (b : Bool) (x : Fin 8) := if b then T x else S x
def run : List Bool → Fin 8 → Fin 8
  | [], x => x
  | b::w, x => run w (step b x)
abbrev good (w : List Bool) : Prop := ∀ x : Fin 8, run w x = Ti x

theorem inverse_concrete : ∀ x : Fin 8, T (Ti x) = x ∧ Ti (T x) = x := by decide
theorem sts_concrete : good [false,true,false] := by decide
theorem t5_concrete : good [true,true,true,true,true] := by decide
theorem no_short_t : ∀ n : Fin 5, ¬ good (List.replicate n.val true) := by decide
theorem s2t1_unique : ∀ w : Fin 3,
    good (match w.val with | 0 => [false,false,true] | 1 => [false,true,false] | _ => [true,false,false]) ↔ w.val = 1 := by decide

-- Every valid word in the paper's normal form is in one of these two cost classes.
-- The word-to-normal-form proof is separately written; here the numerical lower
-- bound, attainment values and tie criterion are formalized without that hidden premise.
theorem weighted_lower (t s nt ns : Nat)
    (h : (ns = 0 ∧ 5 ≤ nt) ∨ (2 ≤ ns ∧ 1 ≤ nt)) :
    min (5*t) (t+2*s) ≤ nt*t+ns*s := by
  rcases h with ⟨h0,h5⟩ | ⟨h2,h1⟩
  · have hh := Nat.mul_le_mul_right t h5
    simp [h0]
    exact Nat.le_trans (Nat.min_le_left _ _) hh
  · have ht := Nat.mul_le_mul_right t h1
    have hs := Nat.mul_le_mul_right s h2
    have hh : t+2*s ≤ nt*t+ns*s := by omega
    exact Nat.le_trans (Nat.min_le_right _ _) hh

theorem weighted_threshold (t s : Nat) :
    (s < 2*t → t+2*s < 5*t) ∧
    (2*t < s → 5*t < t+2*s) ∧
    (s = 2*t ↔ t+2*s = 5*t) := by omega

-- U04, the cycle-return invariant for arbitrary types; no reliance on a finite sample.
def iter {A : Type} (f : A → A) : Nat → A → A
  | 0, x => x
  | n+1, x => f (iter f n x)

theorem commute_iter {A B : Type} (p : A → A) (q : B → B) (f : A → B)
    (h : ∀ x, f (p x) = q (f x)) (n : Nat) (x : A) :
    f (iter p n x) = iter q n (f x) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [iter, h, ih]

theorem return_iff {A B : Type} (p : A → A) (q : B → B) (f : A → B)
    (hi : ∀ a b, f a = f b → a = b)
    (h : ∀ x, f (p x) = q (f x)) (n : Nat) (x : A) :
    iter p n x = x ↔ iter q n (f x) = f x := by
  rw [← commute_iter p q f h n x]
  exact ⟨fun h => congrArg f h, fun h => hi _ _ h⟩

theorem least_return_iff {A B : Type} (p : A → A) (q : B → B) (f : A → B)
    (hi : ∀ a b, f a = f b → a = b)
    (h : ∀ x, f (p x) = q (f x)) (n : Nat) (x : A) :
    (0 < n ∧ iter p n x = x ∧ ∀ k, 0 < k → k < n → iter p k x ≠ x) ↔
    (0 < n ∧ iter q n (f x) = f x ∧ ∀ k, 0 < k → k < n → iter q k (f x) ≠ f x) := by
  constructor
  · rintro ⟨hn,hr,hm⟩
    exact ⟨hn,(return_iff p q f hi h n x).mp hr,
      fun k hk hkn hq => hm k hk hkn ((return_iff p q f hi h k x).mpr hq)⟩
  · rintro ⟨hn,hr,hm⟩
    exact ⟨hn,(return_iff p q f hi h n x).mpr hr,
      fun k hk hkn hp => hm k hk hkn ((return_iff p q f hi h k x).mp hp)⟩

-- Sufficient construction when common cycle labels and both inverse maps are supplied.
theorem label_transport {A B K : Type} (p : A → A) (q : B → B) (r : K → K)
    (a : A → K) (ai : K → A) (b : B → K) (bi : K → B)
    (ha : ∀ x, ai (a x) = x) (hai : ∀ k, a (ai k) = k)
    (hb : ∀ y, bi (b y) = y) (hbi : ∀ k, b (bi k) = k)
    (hp : ∀ x, a (p x) = r (a x)) (hq : ∀ y, b (q y) = r (b y)) :
    (∀ x, ai (b (bi (a x))) = x) ∧
    (∀ y, bi (a (ai (b y))) = y) ∧
    (∀ x, bi (a (p x)) = q (bi (a x))) := by
  refine ⟨?_,?_,?_⟩
  · intro x; rw [hbi,ha]
  · intro y; rw [hai,hb]
  · intro x
    have z : b (bi (a (p x))) = b (q (bi (a x))) := by rw [hbi,hp,hq,hbi]
    have zz := congrArg bi z
    simpa only [hb] using zz

-- W-01: each pair separately, with integer masses in a common unit.
theorem pair_recover (x y u v : Int) (h : x+y = u+v) (hb : y=v) : x=u := by omega
theorem pair_valid (total part : Int) :
    (0 ≤ part ∧ part ≤ total) ↔ (0 ≤ part ∧ 0 ≤ total-part) := by omega
theorem two_pairs_marginal_collision (a b c d e : Int) :
    ((a-e)+(b+e)=a+b) ∧ ((c+e)+(d-e)=c+d) ∧
    ((b+e)+(d-e)=b+d) ∧ (e ≠ 0 → a-e ≠ a) := by omega

theorem concrete_marginal_collision :
    (0+2=1+1 : Prop) ∧ (2+0=1+1 : Prop) ∧
    (2+0=1+1 : Prop) ∧ (0 ≠ 1 : Prop) := by decide

#print axioms inverse_concrete
#print axioms sts_concrete
#print axioms t5_concrete
#print axioms no_short_t
#print axioms s2t1_unique
#print axioms weighted_lower
#print axioms weighted_threshold
#print axioms commute_iter
#print axioms return_iff
#print axioms least_return_iff
#print axioms label_transport
#print axioms pair_recover
#print axioms pair_valid
#print axioms two_pairs_marginal_collision
#print axioms concrete_marginal_collision
end GroSudokuTransfer
