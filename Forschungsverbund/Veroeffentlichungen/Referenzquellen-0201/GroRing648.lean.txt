import Std
/- GroTeck | Dennis Christian Großer | 0009-0001-0727-9505
   Finite verification modulo 27. Boundary after each 72nd ordinary step. -/
namespace GroRing648
abbrev P := Nat × Nat
def start : P := (2,3)
def t (p : P) : P := (p.2,(p.1+p.2)%27)
def scale (m : Nat) (p : P) : P := (m*p.1%27,m*p.2%27)
def advance (p : P) (i : Nat) : P :=
  if i%72 == 71 then scale 4 (t p) else t p
def back (p : P) (i : Nat) : P :=
  let q := if i%72 == 71 then scale 7 p else p
  ((q.2+27-q.1)%27,q.1)
def walk (step : P → Nat → P) (p : P) (n : Nat) :=
  (List.range n).foldl step p
def tour := (List.range 648).map (walk advance start)
def target := ((List.range 729).map fun i => (i/27,i%27)).filter
  fun p => p.1%3 != 0 || p.2%3 != 0
theorem cover : tour.eraseDups.length = 648 ∧ target.length = 648 ∧
    target.all (fun p => tour.contains p) = true ∧ walk advance start 648 = start := by
  native_decide
def orbit (p : P) := (List.range 72).map (walk (fun q _ => t q) p)
theorem nine : (List.range 9).all (fun j =>
    let p := walk advance start (72*j)
    (orbit p).eraseDups.length == 72 &&
    walk (fun q _ => t q) p 72 == p &&
    (tour.drop (72*j)).take 72 == orbit p) = true := by
  native_decide
theorem reverseTour : (List.range 648).all (fun i =>
    back (walk advance start (i+1)) i == walk advance start i) = true ∧
    (List.range 648).reverse.foldl back start = start := by
  native_decide
-- No external counter: 2b = 3a mod 27 and a = 2 mod 3.
def gate (p : P) : Bool := p.1%3 == 2 && (2*p.2)%27 == (3*p.1)%27
def forward (p : P) : P := if gate (t p) then scale 4 (t p) else t p
def backward (p : P) : P := back p (if gate p then 71 else 0)
theorem noCounter : (List.range 648).all (fun i =>
    forward (walk advance start i) == walk advance start (i+1)) = true ∧
    (List.range 729).all (fun i =>
      let p := (i/27,i%27)
      backward (forward p) == p && forward (backward p) == p) = true := by
  native_decide
end GroRing648
