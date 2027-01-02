/- GroTeck | Dennis Christian Großer | ORCID 0009-0001-0727-9505
   Anschluss an Sunny-Allgemeine-Ringverteilung und GT-2912-HH.
   0 bezeichnet den Rest 0. Die HH-Position ist 1 + i.
   Der Wechsel ist eine zusätzliche Operation nach jedem 24. Schritt. -/
namespace GroRingwechsel
set_option maxHeartbeats 8000000
set_option maxRecDepth 8192
abbrev Pair9 := Nat × Nat
def step (p : Pair9) : Pair9 := (p.2, (p.1+p.2)%9)
def jump (p : Pair9) : Pair9 := (4*p.1%9,4*p.2%9)
def key (p : Pair9) : Nat :=
  let r := (p.1*p.1+p.1*p.2+81-p.2*p.2)%9
  min r (9-r)
def states := (List.range 81).map fun i => (i/9,i%9)
def rot (k : Nat) := if k == 1 then 2 else if k == 2 then 4 else if k == 4 then 1 else 0
theorem all81 : states.all (fun p =>
    key (step p) == key p && key (jump p) == rot (key p) &&
    jump (step p) == step (jump p) && jump (jump (jump p)) == p &&
    (key p == 0) == (p.1%3 == 0 && p.2%3 == 0)) = true := by decide
def walk : Nat → Pair9
  | 0 => (2,3)
  | i+1 => if i%24 == 23 then jump (step (walk i)) else step (walk i)
def tour := (List.range 72).map walk
theorem coverage : states.all (fun p => tour.contains p == (key p != 0)) = true := by decide
theorem onceOnly : tour.eraseDups.length = 72 ∧ walk 72 = (2,3) := by decide
theorem blocks : (List.range 72).all (fun i =>
    key (walk i) == (if i < 24 then 1 else if i < 48 then 2 else 4)) = true := by decide
end GroRingwechsel
