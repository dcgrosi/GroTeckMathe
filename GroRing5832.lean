import Std
/- GroTeck | Dennis Christian Großer | ORCID 0009-0001-0727-9505
   n = k+1. The coordinate hypotheses below are explicit. -/
namespace GroRing5832
theorem inverseExists (n : Nat) : ∃ u v : Nat, 4*u = 1 + 3^n*v := by
  induction n with
  | zero => exact ⟨1,3,by decide⟩
  | succ n ih =>
    obtain ⟨u,v,h⟩ := ih
    refine ⟨9*u-2,3*v,?_⟩
    have e : 3^(n+1)*(3*v) = 9*(3^n*v) := by
      rw [Nat.pow_succ]
      rw [show (9:Nat) = 3*3 by decide]
      ac_rfl
    rw [e]
    omega

def run {α : Type} (f : α → α) (x : α) : Nat → α
  | 0 => x
  | i+1 => f (run f x i)
-- A certificate for arbitrary many blocks, each of arbitrary length.
theorem joinBlocks {α : Type} (f : α → α) (e : Nat → α) (r len : Nat)
    (link : ∀ i, i < r*len → f (e i) = e (i+1))
    (close : e (r*len) = e 0)
    (unique : ∀ i, 0 < i → i < r*len → e i ≠ e 0) :
    run f (e 0) (r*len) = e 0 ∧
    ∀ i, 0 < i → i < r*len → run f (e 0) i ≠ e 0 := by
  have path : ∀ i, i ≤ r*len → run f (e 0) i = e i := by
    intro i
    induction i with
    | zero => intro _; rfl
    | succ i ih =>
      intro h
      rw [run, ih (by omega), link i (by omega)]
  refine ⟨(path _ (Nat.le_refl _)).trans close, ?_⟩
  intro i a b
  rw [path i (Nat.le_of_lt b)]
  exact unique i a b

abbrev P := Nat × Nat
def gate (p : P) : Bool := p.1%3 == 2 && 2*p.2%81 == 3*p.1%81
def scale (k : Nat) (p : P) : P :=
  if gate p then (k*p.1%81,k*p.2%81) else p
def f (p : P) : P := scale 4 (p.2,(p.1+p.2)%81)
def g (p : P) : P :=
  let q := scale 61 p
  ((q.2+81-q.1)%81,q.1)
theorem inverse81 : (List.range 6561).all (fun i =>
    let p := (i/81,i%81)
    g (f p) == p && f (g p) == p) = true := by native_decide
def check : Bool := Id.run do
  let mut seen := Array.replicate 6561 false
  let mut p : P := (2,3)
  for i in [0:5832] do
    let j := p.1*81+p.2
    if seen[j]! || gate p != (i%216 == 0) then return false
    seen := seen.set! j true
    p := f p
  return p == (2,3) && (List.range 6561).all (fun i =>
    seen[i]! == (i/81%3 != 0 || i%81%3 != 0))
theorem tour81 : check = true := by native_decide
end GroRing5832
