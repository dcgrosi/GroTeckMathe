import Lean

/- GT-MAT-QUADRAT-ZWEI-BEOBACHTUNGEN-3012 | Dennis Christian Großer
   ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial
   Interne Anschlussprobe: unabhängige verschobene Beobachtung, nicht die
   nachfolgende Mandelbrot-Iteration. Keine Aussage über die Mandelbrotmenge. -/
namespace GroQuadratZweiBeobachtungen

def Q (c x : Int) : Int := x*x+c

theorem QuadratSpiegel (c x : Int) : Q c (-x) = Q c x := by
  simp [Q, Int.neg_mul, Int.mul_neg]

theorem VerschobenerUnterschied (c x h : Int) :
    Q c (x+h) - Q c x = 2*h*x + h*h := by
  unfold Q
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm x h]
  rw [show 2*h*x = h*x+h*x by
    rw [show (2:Int)=1+1 by decide, Int.add_mul, Int.one_mul, Int.add_mul]]
  omega

theorem ZweiQuadratBeobachtungen (c h x y : Int) (hh : h ≠ 0)
    (h1 : Q c x = Q c y) (h2 : Q c (x+h) = Q c (y+h)) : x=y := by
  have hx := VerschobenerUnterschied c x h
  have hy := VerschobenerUnterschied c y h
  have eq : 2*h*x = 2*h*y := by omega
  have z : (2*h)*(x-y)=0 := by
    rw [Int.mul_sub,eq,Int.sub_self]
  rcases Int.mul_eq_zero.mp z with z1|z2
  · rcases Int.mul_eq_zero.mp z1 with z3|z4
    · omega
    · exact False.elim (hh z4)
  · omega

theorem IterationsKollisionBleibt (c x y : Int) (h : Q c x = Q c y) :
    Q c (Q c x) = Q c (Q c y) := by rw [h]

#print axioms QuadratSpiegel
#print axioms VerschobenerUnterschied
#print axioms ZweiQuadratBeobachtungen
#print axioms IterationsKollisionBleibt
end GroQuadratZweiBeobachtungen
