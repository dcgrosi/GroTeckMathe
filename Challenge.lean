module

public import Lean

@[expose] public section

/-!
# Phase reconstruction for a Fibonacci pair modulo powers of three
The original (unbounded) pair starts at (2,3) and is updated by (a,b) ↦ (b,a+b).
The finite residue view is defined using the same matrix coefficients as the
proved module. At modulus 3^(j+1) its cycle length is 8*3^j; the child phase
is identified by a ternary digit when the parent pair is nonzero modulo 3.
This is a formalisation of a bounded residue-view structure at each finite
level, not a reconstruction of an absolute index of the unbounded sequence.
The period itself is classical (Wall 1960); the explicit decoder is the selected
formalisation's additional object of scrutiny. No novelty is claimed.
-/
namespace GroDreierPhasenrueckweg

def cmul (x y : Int × Int) : Int × Int :=
  (x.1*y.1+x.2*y.2, x.1*y.2+x.2*y.1+x.2*y.2)

def cube (x : Int × Int) : Int × Int := cmul (cmul x x) x

def coeff (n : Nat) : Int × Int :=
  match n with
  | 0 => (1,0)
  | n+1 => cmul (coeff n) (0,1)

def hup (t u v : Int) : Int :=
  u + 3*t*(u*u+v*v) + 3*t*t*(u*u*u+3*u*v*v+v*v*v)

def hvp (t u v : Int) : Int :=
  v + 3*t*(2*u*v+v*v) + 3*t*t*(3*u*u*v+3*u*v*v+2*v*v*v)

def act (c p : Int × Int) : Int × Int :=
  (c.1*p.1+c.2*p.2,c.2*p.1+(c.1+c.2)*p.2)

def weg (n : Nat) (p : Int × Int) : Int × Int := act (coeff n) p

def ziffer (d e r s : Fin 3) : Fin 3 :=
  if d = 0 then s*e else r*d

def sicht (m : Int) (n : Nat) : Int × Int :=
  ((weg n (2,3)).1 % m,(weg n (2,3)).2 % m)

theorem GroAllgemeineMatrixhebung (j : Nat) :
    ∃ u v : Int,
      coeff (8*3^j) = (1+3*(3:Int)^j*u,3*(3:Int)^j*v) ∧
        u % 3 = 1 ∧ v % 3 = 1 := by
  sorry

theorem GroPhasenHebungGanzzahlig (j : Nat) (a b : Int) :
    let m := 3*(3:Int)^j
    let L := 8*3^j
    ∀ d : Nat, d < 3 →
      ∃ h i : Int,
        weg (d*L) (a,b) =
          (a+(d:Int)*m*(a+b)+3*m*h,b+(d:Int)*m*(a+2*b)+3*m*i) := by
  sorry

theorem GroRingPositionEindeutig (j n p : Nat)
    (hn : n < 8*3^j) (hp : p < 8*3^j)
    (he : sicht (3*(3:Int)^j) n = sicht (3*(3:Int)^j) p) : n=p := by
  sorry

theorem GroRingPeriodisch (j n : Nat) :
    sicht (3*(3:Int)^j) (n+8*3^j) = sicht (3*(3:Int)^j) n := by
  sorry

theorem GroRingMinimalperiode (j : Nat) (n : Nat)
    (hn : 0 < n) (hlt : n < 8*3^j) :
    sicht (3*(3:Int)^j) n ≠ sicht (3*(3:Int)^j) 0 := by
  sorry

theorem GroDirekterGanzzahlRueckweg (j : Nat) (a b : Int) (d : Nat)
    (hd : d<3) (hp : a%3 ≠ 0 ∨ b%3 ≠ 0) :
    let m := 3*(3:Int)^j
    let L := 8*3^j
    let v := weg (d*L) (a,b)
    let r := ((v.1-a)/m)%3
    let s := ((v.2-b)/m)%3
    (if (a+b)%3=0 then (s*(a+2*b))%3 else (r*(a+b))%3) = (d:Int) := by
  sorry

end GroDreierPhasenrueckweg
