import Std
/- GroTeck | Dennis Christian Großer | ORCID 0009-0001-0727-9505
   Integer lifts, equality of states modulo M k. Index k = n - 1. -/
namespace GroAll
set_option maxHeartbeats 4000000
abbrev P := Int × Int
def T (p : P) : P := (p.2,p.1+p.2)
def S (c : Int) (p : P) : P := (c*p.1,c*p.2)
def V : P := (2,3)
def M (k : Nat) : Int := 3^(k+1)
def L (k : Nat) : Nat := 8*3^k
def R (k : Nat) : Nat := 3^k
theorem ms (k : Nat) : M (k+1) = M k * 3 := by unfold M; rw [Int.pow_succ]
theorem mt (k : Nat) : M k = 3 * (3:Int)^k := by unfold M; rw [Int.pow_succ,Int.mul_comm]
theorem nz (k : Nat) : M k ≠ 0 := by
  induction k with
  | zero => decide
  | succ k h => rw [ms]; omega
theorem ls (k : Nat) : L (k+1) = L k + L k + L k := by
  unfold L; rw [Nat.pow_succ, ← Nat.mul_assoc]; omega
theorem rs (k : Nat) : R (k+1) = R k + R k + R k := by
  unfold R; rw [Nat.pow_succ]; omega
def it (f : P → P) (i : Nat) (p : P) : P := Nat.rec p (fun _ q => f q) i
@[simp] theorem iz (f : P → P) (p : P) : it f 0 p = p := rfl
@[simp] theorem iss (f : P → P) (j : Nat) (p : P) : it f (j+1) p = f (it f j p) := rfl
theorem plus (f : P → P) (i j : Nat) (p : P) :
    it f (i+j) p = it f j (it f i p) := by
  induction j with
  | zero => rfl
  | succ j ih => change f (it f (i+j) p) = f (it f j (it f i p)); rw [ih]
def A (x y : Int) (p : P) : P := (x*p.1+y*p.2,x*p.2+y*(p.1+p.2))
theorem dbl (x y : Int) (p : P) :
    A x y (A x y p) = A (x*x+y*y) (2*x*y+y*y) p := by
  apply Prod.ext <;> simp only [A] <;> grind +ring
theorem cube (m a b : Int) (p : P) :
    let x := 1+m*a
    let y := m*b
    A x y (A x y (A x y p)) =
    A (1+3*m*a+3*m^2*(a^2+b^2)+m^3*(a^3+3*a*b^2+b^3))
      (3*m*b+3*m^2*(2*a*b+b^2)+m^3*(3*a^2*b+3*a*b^2+2*b^3)) p := by
  dsimp only
  apply Prod.ext <;> simp only [A] <;> grind +ring
theorem liftT (k : Nat) : ∃ a b : Int, b%3=1 ∧
    ∀ p, it T (L k) p = A (1+M k*a) (M k*b) p := by
  induction k with
  | zero =>
    refine ⟨4,7,by decide,?_⟩
    intro p
    change it T 8 p = A 13 21 p
    apply Prod.ext <;> simp only [iss,iz,T,A] <;> omega
  | succ k ih =>
    obtain ⟨a,b,h,e⟩ := ih
    let z := (3:Int)^k
    let c := a^3+3*a*b^2+b^3
    let d := 3*a^2*b+3*a*b^2+2*b^3
    refine ⟨a+3*(z*(a^2+b^2)+z^2*c),b+3*(z*(2*a*b+b^2)+z^2*d),by omega,?_⟩
    intro p
    rw [ls,plus,plus,e,e,e,cube,ms,mt]
    apply Prod.ext <;> simp only [A,z,c,d] <;> grind +ring
theorem liftS (k : Nat) : ∃ c : Int, c%3=1 ∧ (4:Int)^R k = 1+M k*c := by
  induction k with
  | zero => exact ⟨1,by decide,by decide⟩
  | succ k ih =>
    obtain ⟨a,h,e⟩ := ih
    let z := (3:Int)^k
    refine ⟨a+3*(z*a^2+z^2*a^3),by omega,?_⟩
    rw [rs,Int.pow_add,Int.pow_add,e,ms,mt]
    unfold z
    grind +ring
theorem first (d : Nat → Nat) (H : Nat → Nat → Prop)
    (base : ∀ i, 0 < i → i < d 0 → ¬ H 0 i)
    (triple : ∀ k, d (k+1) = d k + d k + d k)
    (down : ∀ k i, H (k+1) i → H k i)
    (shift : ∀ k i, H k (d k + i) → H k i)
    (one : ∀ k, ¬ H (k+1) (d k))
    (two : ∀ k, ¬ H (k+1) (d k + d k)) :
    ∀ k i, 0 < i → i < d k → ¬ H k i := by
  intro k
  induction k with
  | zero => exact base
  | succ k ih =>
    intro i hi hu h
    rw [triple] at hu
    have q := down k i h
    by_cases h1 : i < d k
    · exact ih i hi h1 q
    by_cases h2 : i = d k
    · exact one k (h2 ▸ h)
    have w := shift k (i-d k) (by rwa [show d k+(i-d k)=i by omega])
    by_cases h3 : i < d k+d k
    · exact ih _ (by omega) (by omega) w
    by_cases h4 : i = d k+d k
    · exact two k (h4 ▸ h)
    have u := shift k (i-d k-d k) (by rwa [show d k+(i-d k-d k)=i-d k by omega])
    exact ih _ (by omega) (by omega) u

def C (k : Nat) (x y : Int) := ∃ z, x = y + M k*z
def E (k : Nat) (p q : P) := C k p.1 q.1 ∧ C k p.2 q.2
theorem cancel (k : Nat) (u : Int) (h : C (k+1) (M k*u) 0) : u%3=0 := by
  obtain ⟨z,hz⟩ := h
  rw [ms,Int.zero_add,Int.mul_assoc] at hz
  have hh : u = 3*z := by
    have : M k * (u-3*z) = 0 := by rw [Int.mul_sub,hz]; omega
    rcases Int.mul_eq_zero.mp this with a|a
    · exact False.elim (nz k a)
    · omega
  omega
theorem lower {k : Nat} {x y : Int} (h : C (k+1) x y) : C k x y := by
  obtain ⟨z,hz⟩ := h
  exact ⟨3*z,by rw [hz,ms,Int.mul_assoc]⟩
def G (k : Nat) (p : P) := p.1%3=2 ∧ C k (2*p.2-3*p.1) 0
theorem eqG {k : Nat} {p q : P} (h : E k p q) (g : G k p) : G k q := by
  obtain ⟨⟨a,ha⟩,⟨b,hb⟩⟩ := h
  obtain ⟨u,⟨z,hz⟩⟩ := g
  constructor
  · rw [mt,Int.mul_assoc] at ha; omega
  · exact ⟨z-2*b+3*a,by grind +ring⟩
theorem wrap (k : Nat) (p : P) : E k (it T (L k) p) p := by
  obtain ⟨a,b,_,e⟩ := liftT k
  rw [e]
  exact ⟨⟨a*p.1+b*p.2,by simp only [A]; grind +ring⟩,
         ⟨a*p.2+b*(p.1+p.2),by simp only [A]; grind +ring⟩⟩
theorem earlyT (k i : Nat) (a : 0 < i) (b : i < L k) : ¬ G k (it T i V) := by
  refine first L (fun n j => G n (it T j V)) ?_ ls ?_ ?_ ?_ ?_ k i a b
  · intro j hj h
    change j < 8 at h
    have e : j=1 ∨ j=2 ∨ j=3 ∨ j=4 ∨ j=5 ∨ j=6 ∨ j=7 := by omega
    rcases e with e|e|e|e|e|e|e <;> subst j <;> simp [G,C,M,V,T] <;> omega
  · exact fun _ _ h => ⟨h.1,lower h.2⟩
  · intro n j h
    rw [Nat.add_comm,plus] at h
    exact eqG (wrap n _) h
  · intro n h
    obtain ⟨x,y,hy,e⟩ := liftT n
    rw [e] at h
    have w := h.2
    rw [show 2*(A (1+M n*x) (M n*y) V).2-3*(A (1+M n*x) (M n*y) V).1 =
      M n*y by simp only [A,V]; grind +ring] at w
    have := cancel n y w
    omega
  · intro n h
    obtain ⟨x,y,hy,e⟩ := liftT n
    rw [plus,e,e,dbl] at h
    have w := h.2
    simp only [A,V] at w
    let u := 2*y+M n*(2*x*y+y*y)
    have l : C (n+1) (M n*u) 0 := by
      obtain ⟨z,hz⟩ := w
      exact ⟨z,by unfold u; grind +ring⟩
    have hw := cancel n u l
    unfold u at hw
    rw [mt,Int.mul_assoc] at hw
    omega
theorem earlyS (k i : Nat) (a : 0 < i) (b : i < R k) : ¬ C k ((4:Int)^i) 1 := by
  refine first R (fun n j => C n ((4:Int)^j) 1) ?_ rs ?_ ?_ ?_ ?_ k i a b
  · intro j hj h; change j < 1 at h; omega
  · exact fun _ _ h => lower h
  · intro n j h
    obtain ⟨x,_,e⟩ := liftS n
    obtain ⟨z,hz⟩ := h
    rw [Int.pow_add,e] at hz
    exact ⟨z-x*4^j,by grind +ring⟩
  · intro n h
    obtain ⟨x,hx,e⟩ := liftS n
    obtain ⟨z,hz⟩ := h
    rw [e] at hz
    have := cancel n x ⟨z,by omega⟩
    omega
  · intro n h
    obtain ⟨x,hx,e⟩ := liftS n
    obtain ⟨z,hz⟩ := h
    rw [Int.pow_add,e] at hz
    have w := cancel n (2*x+M n*(x*x)) ⟨z,by grind +ring⟩
    rw [mt,Int.mul_assoc] at w
    omega

theorem reflE (k : Nat) (p : P) : E k p p :=
  ⟨⟨0,by simp⟩,⟨0,by simp⟩⟩
theorem symE {k : Nat} {p q : P} (h : E k p q) : E k q p := by
  obtain ⟨⟨x,hx⟩,⟨y,hy⟩⟩ := h
  exact ⟨⟨-x,by grind +ring⟩,⟨-y,by grind +ring⟩⟩
theorem trE {k : Nat} {p q r : P} (h : E k p q) (g : E k q r) : E k p r := by
  obtain ⟨⟨x,hx⟩,⟨y,hy⟩⟩ := h
  obtain ⟨⟨u,hu⟩,⟨v,hv⟩⟩ := g
  exact ⟨⟨x+u,by grind +ring⟩,⟨y+v,by grind +ring⟩⟩
theorem tE {k : Nat} {p q : P} (h : E k p q) : E k (T p) (T q) := by
  obtain ⟨⟨x,hx⟩,⟨y,hy⟩⟩ := h
  exact ⟨⟨y,hy⟩,⟨x+y,by simp only [T]; grind +ring⟩⟩
theorem sE {k : Nat} {p q : P} (c : Int) (h : E k p q) : E k (S c p) (S c q) := by
  obtain ⟨⟨x,hx⟩,⟨y,hy⟩⟩ := h
  exact ⟨⟨c*x,by simp only [S]; grind +ring⟩,⟨c*y,by simp only [S]; grind +ring⟩⟩
theorem comm (p : P) : T (S 4 p) = S 4 (T p) := by
  apply Prod.ext <;> simp only [T,S] <;> omega
theorem inv (k : Nat) : ∃ c v : Int, 4*c = 1+M k*v := by
  induction k with
  | zero => exact ⟨1,1,by decide⟩
  | succ n ih =>
    obtain ⟨c,v,e⟩ := ih
    refine ⟨9*c-2,3*v,?_⟩
    rw [ms]
    grind +ring
theorem fourG (k : Nat) (p : P) : G k (S 4 p) ↔ G k p := by
  constructor
  · rintro ⟨u,⟨z,hz⟩⟩
    simp only [S] at u hz
    obtain ⟨c,v,h⟩ := inv k
    exact ⟨by omega,⟨c*z-v*(2*p.2-3*p.1),by grind +ring⟩⟩
  · rintro ⟨u,⟨z,hz⟩⟩
    simp only [S]
    exact ⟨by omega,⟨4*z,by grind +ring⟩⟩
theorem vc (k : Nat) : G k V := ⟨by decide,⟨0,by simp [V]⟩⟩
open Classical in
noncomputable def F (k : Nat) (p : P) := if G k (T p) then S 4 (T p) else T p
theorem fE {k : Nat} {p q : P} (h : E k p q) : E k (F k p) (F k q) := by
  have g : G k (T p) ↔ G k (T q) := ⟨eqG (tE h),eqG (tE (symE h))⟩
  unfold F
  by_cases a : G k (T p)
  · rw [ite_eq_left a,ite_eq_left (g.mp a)]; exact sE _ (tE h)
  · rw [ite_eq_right a,ite_eq_right (fun b => a (g.mpr b))]; exact tE h
theorem fcomm (k : Nat) (p : P) : F k (S 4 p) = S 4 (F k p) := by
  unfold F
  by_cases a : G k (T p)
  · have b : G k (T (S 4 p)) := by rw [comm]; exact (fourG _ _).mpr a
    rw [ite_eq_left b,ite_eq_left a,comm]
  · have b : ¬ G k (T (S 4 p)) := by rw [comm]; exact fun h => a ((fourG _ _).mp h)
    rw [ite_eq_right b,ite_eq_right a,comm]
theorem prefixT (k i : Nat) (hi : i < L k) : it (F k) i V = it T i V := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [iss,ih (by omega),iss]
    exact ite_eq_right (earlyT k (i+1) (by omega) hi)
theorem posL (k : Nat) : 0 < L k := by
  induction k with
  | zero => decide
  | succ k ih => rw [ls]; omega
theorem block (k : Nat) : E k (it (F k) (L k) V) (S 4 V) := by
  have u := posL k
  have h : L k = L k - 1 + 1 := by omega
  have e : T (it T (L k - 1) V) = it T (L k) V := by
    exact congrArg (fun i => it T i V) h.symm
  rw [h,iss,prefixT k _ (by omega)]
  unfold F
  rw [e,ite_eq_left (eqG (symE (wrap k V)) (vc k))]
  exact sE _ (wrap k V)
theorem propagate {k : Nat} {p q : P} (h : E k p q) (i : Nat) :
    E k (it (F k) i p) (it (F k) i q) := by
  induction i with
  | zero => exact h
  | succ i ih => exact fE ih
theorem commute (k i : Nat) (p : P) :
    it (F k) i (S 4 p) = S 4 (it (F k) i p) := by
  induction i with
  | zero => rfl
  | succ i ih => rw [iss,ih,fcomm,iss]
theorem coords (k j i : Nat) :
    E k (it (F k) (L k*j+i) V) (S (4^j) (it (F k) i V)) := by
  induction j with
  | zero =>
    simp only [Nat.mul_zero,Nat.zero_add,Int.pow_zero,S,Int.one_mul]
    exact reflE _ _
  | succ j ih =>
    rw [Nat.mul_succ,Nat.add_comm (L k*j),Nat.add_assoc,plus]
    have h := propagate (block k) (L k*j+i)
    rw [commute] at h
    have e : S ((4:Int)^(j+1)) (it (F k) i V) =
        S 4 (S (4^j) (it (F k) i V)) := by
      rw [Int.pow_succ]
      apply Prod.ext <;> simp only [S] <;> grind +ring
    rw [e]
    exact trE h (sE 4 ih)
theorem gateBack (k j : Nat) (p : P) (h : G k (S (4^j) p)) : G k p := by
  induction j with
  | zero => simpa [S] using h
  | succ j ih =>
    apply ih
    apply (fourG k _).mp
    have e : S 4 (S (4^j) p) = S ((4:Int)^(j+1)) p := by
      rw [Int.pow_succ]
      apply Prod.ext <;> simp only [S] <;> grind +ring
    rwa [e]
theorem period (k : Nat) :
    E k (it (F k) (L k*R k) V) V ∧
    ∀ n, 0 < n → n < L k*R k → ¬ E k (it (F k) n V) V := by
  constructor
  · have h := coords k (R k) 0
    obtain ⟨c,_,e⟩ := liftS k
    rw [e] at h
    apply trE h
    exact ⟨⟨2*c,by simp only [iz,S,V]; grind +ring⟩,
           ⟨3*c,by simp only [iz,S,V]; grind +ring⟩⟩
  · intro n hn hu h
    let j := n / L k
    let i := n % L k
    have a : L k*j+i = n := Nat.div_add_mod n (L k)
    have b : i < L k := Nat.mod_lt n (posL k)
    have c := coords k j i
    rw [a,prefixT k i b] at c
    have d := trE (symE c) h
    have u := gateBack k j _ (eqG (symE d) (vc k))
    have z : i = 0 := by
      apply Classical.byContradiction
      intro hne
      exact earlyT k i (by omega) b u
    rw [z,iz] at d
    obtain ⟨⟨x,hx⟩,⟨y,hy⟩⟩ := d
    simp only [S,V] at hx hy
    have jp : 0 < j := by
      apply Classical.byContradiction
      intro bad
      rw [Nat.eq_zero_of_not_pos bad,Nat.mul_zero] at a
      omega
    have ju : j < R k := by
      apply Classical.byContradiction
      intro bad
      have := Nat.mul_le_mul_left (L k) (show R k ≤ j by omega)
      omega
    exact earlyS k j jp ju ⟨y-x,by grind +ring⟩
theorem distinct (k i j : Nat) (a : i < j) (b : j < L k * R k) :
    ¬ E k (it (F k) i V) (it (F k) j V) := by
  intro h
  have q := propagate h (L k*R k-j)
  rw [← plus,← plus,show j + (L k * R k - j) = L k * R k by omega] at q
  exact (period k).2 (i+(L k*R k-j)) (by omega) (by omega) (trE q (period k).1)
theorem primStep (x y : Int) (h : x%3 ≠ 0 ∨ y%3 ≠ 0) :
    y%3 ≠ 0 ∨ (x+y)%3 ≠ 0 := by
  by_cases a : y%3 = 0
  · right
    rw [Int.add_emod,a,Int.add_zero,Int.emod_emod]
    exact h.resolve_right (fun b => b a)
  · exact Or.inl a
theorem primFour (x : Int) (h : x%3 ≠ 0) : (4*x)%3 ≠ 0 := by
  rw [Int.mul_emod,show (4:Int)%3=1 by decide,Int.one_mul,Int.emod_emod]
  exact h
theorem primitive (k i : Nat) :
    (it (F k) i V).1%3 ≠ 0 ∨ (it (F k) i V).2%3 ≠ 0 := by
  induction i with
  | zero => left; change (2:Int)%3 ≠ 0; decide
  | succ i ih =>
    rw [iss]
    unfold F
    have q := primStep _ _ ih
    split
    · exact q.imp (primFour _) (primFour _)
    · exact q
theorem total (k : Nat) : L k * R k = 8 * 9^k := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [ls,rs,Nat.pow_succ]
    grind +ring
#print axioms period
#print axioms distinct
#print axioms primitive
#print axioms total

-- Projection from modulus M h to M k. A missed switch is counted even
-- for k=0, where multiplication by four is invisible modulo three.
theorem dropG {h k : Nat} {p : P} (le : k ≤ h) (g : G h p) : G k p := by
  induction le with
  | refl => exact g
  | step _ ih => exact ih ⟨g.1,lower g.2⟩
def Miss (k h : Nat) (p : P) := G k (T p) ∧ ¬ G h (T p)
theorem mismatch (k h : Nat) (le : k ≤ h) (p : P) :
    ¬ E k (F k p) (F h p) ↔ k ≠ 0 ∧ Miss k h p := by
  unfold Miss F
  by_cases a : G h (T p)
  · rw [ite_eq_left a,ite_eq_left (dropG le a)]
    exact ⟨fun n => False.elim (n (reflE _ _)),fun q => False.elim (q.2.2 a)⟩
  rw [ite_eq_right a]
  by_cases b : G k (T p)
  · rw [ite_eq_left b]
    constructor
    · intro ne
      refine ⟨?_,b,a⟩
      intro hk
      subst k
      apply ne
      exact ⟨⟨(T p).1,by change 4*(T p).1 = (T p).1 + 3*(T p).1; omega⟩,
             ⟨(T p).2,by change 4*(T p).2 = (T p).2 + 3*(T p).2; omega⟩⟩
    · intro q e
      have u := b.1
      obtain ⟨z,hz⟩ := e.1
      simp only [S] at hz
      cases k with
      | zero => exact q.1 rfl
      | succ k =>
        have hv : M (k+1)*z = 9*((3:Int)^k*z) := by
          rw [ms,mt,show (9:Int)=3*3 by decide]
          ac_rfl
        rw [hv] at hz
        omega
  · rw [ite_eq_right b]
    exact ⟨fun n => False.elim (n (reflE _ _)),fun q => False.elim (b q.2.1)⟩

open Classical in
noncomputable def count (k h : Nat) (p : P) : Nat → Nat
  | 0 => 0
  | n+1 => if Miss k h (it (F h) n p) then count k h p n + 1 else count k h p n

theorem commuteScale (k j : Nat) (p : P) :
    F k (S (4^j) p) = S (4^j) (F k p) := by
  induction j with
  | zero => simp [S]
  | succ j ih =>
    have e (q : P) : S ((4:Int)^(j+1)) q = S 4 (S (4^j) q) := by
      rw [Int.pow_succ]
      apply Prod.ext <;> simp only [S] <;> grind +ring
    rw [e,fcomm,ih,e]

theorem restore (k h : Nat) (le : k ≤ h) (p : P) (n : Nat) :
    it (F k) n p = S (4^count k h p n) (it (F h) n p) := by
  induction n with
  | zero => simp [count,S]
  | succ n ih =>
    rw [iss,ih,commuteScale,iss,count]
    generalize it (F h) n p = q
    by_cases a : G h (T q)
    · have b : ¬ Miss k h q := fun w => w.2 a
      rw [ite_eq_right b]
      unfold F
      rw [ite_eq_left a,ite_eq_left (dropG le a)]
    by_cases b : G k (T q)
    · have m : Miss k h q := ⟨b,a⟩
      rw [ite_eq_left m,Int.pow_succ]
      unfold F
      rw [ite_eq_left b,ite_eq_right a]
      apply Prod.ext <;> simp only [S] <;> grind +ring
    · have w : ¬ Miss k h q := fun m => b m.1
      rw [ite_eq_right w]
      unfold F
      rw [ite_eq_right b,ite_eq_right a]
#print axioms mismatch
#print axioms restore

def U (p : P) : P := (p.2-p.1,p.1)
open Classical in
noncomputable def back (k : Nat) (c : Int) (p : P) :=
  U (if G k p then S c p else p)
theorem undo (k : Nat) (c v : Int) (a : 4*c = 1+M k*v) (p : P) :
    E k (S 4 (S c p)) p := by
  exact ⟨⟨v*p.1,by simp only [S]; grind +ring⟩,⟨v*p.2,by simp only [S]; grind +ring⟩⟩
theorem inverseBoth (k : Nat) (c v : Int) (a : 4*c = 1+M k*v) (p : P) :
    E k (back k c (F k p)) p ∧ E k (F k (back k c p)) p := by
  have u (q : P) : T (U q) = q := by apply Prod.ext <;> simp [T,U]
  have w (q : P) : U (T q) = q := by apply Prod.ext <;> simp [T,U]
  constructor
  · unfold F back
    by_cases b : G k (T p)
    · rw [ite_eq_left b,ite_eq_left ((fourG _ _).mpr b)]
      exact ⟨⟨v*p.1,by simp only [U,S,T]; grind +ring⟩,
             ⟨v*p.2,by simp only [U,S,T]; grind +ring⟩⟩
    · rw [ite_eq_right b,ite_eq_right b,w]; exact reflE _ _
  · unfold F back
    rw [u]
    by_cases b : G k p
    · have h := (fourG k (S c p)).mp (eqG (symE (undo k c v a p)) b)
      rw [ite_eq_left b,ite_eq_left h]
      exact undo k c v a p
    · rw [ite_eq_right b,ite_eq_right b]; exact reflE _ _
#print axioms inverseBoth

-- Two routes: direct, or with the actual trajectory at the middle level.
theorem routes (k j h : Nat) (kj : k ≤ j) (jh : j ≤ h) (p : P) (n : Nat) :
    S (4^count k h p n) (it (F h) n p) =
    S (4^count k j p n) (S (4^count j h p n) (it (F h) n p)) := by
  rw [← restore j h jh, ← restore k j kj, ← restore k h (Nat.le_trans kj jh)]
theorem addCount (k j h : Nat) (kj : k ≤ j) (jh : j ≤ h) (p : P) (n : Nat) :
    count k h p n = count k j p n + count j h p n := by
  have sm (r t : Nat) (q : P) : G r (T (S (4^t) q)) ↔ G r (T q) := by
    induction t with
    | zero => simp [S]
    | succ t ih =>
      have e : S ((4:Int)^(t+1)) q = S 4 (S (4^t) q) := by
        rw [Int.pow_succ]
        apply Prod.ext <;> simp only [S] <;> grind +ring
      rw [e,comm,fourG,ih]
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [count]
    have w : Miss k j (it (F j) n p) ↔ Miss k j (it (F h) n p) := by
      unfold Miss
      rw [restore j h jh p n,sm,sm]
    have a := @dropG j k (T (it (F h) n p)) kj
    have b := @dropG h j (T (it (F h) n p)) jh
    unfold Miss at w ⊢
    split <;> split <;> split <;> grind
theorem trim (k c : Nat) (p : P) :
    E k (S (4^(c%R k)) p) (S (4^c) p) := by
  induction c using Nat.strongRecOn with
  | ind c ih =>
    by_cases h : c < R k
    · rw [Nat.mod_eq_of_lt h]; exact reflE _ _
    have pos : 0 < R k := by unfold R; exact Nat.pow_pos (by decide)
    have l : R k ≤ c := by omega
    rw [Nat.mod_eq_sub_mod l]
    apply trE (ih (c-R k) (by omega))
    obtain ⟨a,_,e⟩ := liftS k
    have u : (4:Int)^c = 4^(c-R k)*(1+M k*a) := by
      rw [← e,← Int.pow_add,Nat.sub_add_cancel l]
    apply symE
    rw [u]
    exact ⟨⟨4^(c-R k)*a*p.1,by simp only [S]; grind +ring⟩,
           ⟨4^(c-R k)*a*p.2,by simp only [S]; grind +ring⟩⟩
#print axioms addCount
#print axioms routes
#print axioms trim

abbrev Label := Nat × Nat × Nat
def high (k : Nat) (x : Int) := ((x/3) % (R k:Int)).toNat
def code (k : Nat) (p : P) : Label :=
  ((3*(p.1%3)+p.2%3-1).toNat, high k p.1, high k p.2)
def Good (p : P) := p.1%3 ≠ 0 ∨ p.2%3 ≠ 0
theorem posR (k : Nat) : 0 < (R k:Int) := by
  have h : 0 < R k := Nat.pow_pos (by decide : 0 < 3)
  omega
theorem highBound (k : Nat) (x : Int) : high k x < R k := by
  unfold high
  have := Int.emod_lt_of_pos (x/3) (posR k)
  have := posR k
  omega
theorem recover (k : Nat) (x y : Int) (a : x%3 = y%3) (b : high k x = high k y) :
    C k x y := by
  have p := posR k
  unfold high at b
  have nx := Int.emod_nonneg (x/3) (Int.ne_of_gt p)
  have ny := Int.emod_nonneg (y/3) (Int.ne_of_gt p)
  have u : (x/3) % (R k:Int) = (y/3) % (R k:Int) := by omega
  have hx := Int.emod_add_mul_ediv (x/3) (R k:Int)
  have hy := Int.emod_add_mul_ediv (y/3) (R k:Int)
  have ax := Int.emod_add_mul_ediv x 3
  have ay := Int.emod_add_mul_ediv y 3
  refine ⟨(x/3)/(R k:Int)-(y/3)/(R k:Int),?_⟩
  have m : M k = 3*(R k:Int) := by rw [mt]; simp [R]
  rw [m,Int.mul_assoc,Int.mul_sub]
  omega
theorem decode {k : Nat} {p q : P} (a : Good p) (b : Good q)
    (e : code k p = code k q) : E k p q := by
  simp only [code,Prod.mk.injEq] at e
  unfold Good at a b
  exact ⟨recover k _ _ (by omega) e.2.1, recover k _ _ (by omega) e.2.2⟩

def labels (k : Nat) : List Label := (List.range 8).flatMap fun a =>
  (List.range (R k)).flatMap fun b => (List.range (R k)).map fun c => (a,b,c)
theorem flatLen {α β : Type} (l : List α) (f : α → List β) (n : Nat)
    (e : ∀ a, (f a).length = n) : (l.flatMap f).length = l.length*n := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [List.flatMap_cons,List.length_append,e,ih,List.length_cons,Nat.succ_mul,Nat.add_comm]
theorem size (k : Nat) : (labels k).length = L k * R k := by
  unfold labels
  rw [flatLen _ _ (R k * R k) (by
    intro a
    rw [flatLen _ _ (R k) (by intro b; simp), List.length_range]),List.length_range]
  unfold L R
  rw [Nat.mul_assoc]
theorem inside (k : Nat) (p : P) (_h : Good p) : code k p ∈ labels k := by
  exact List.mem_flatMap.mpr ⟨(3*(p.1%3)+p.2%3-1).toNat,List.mem_range.mpr (by omega),
    List.mem_flatMap.mpr ⟨high k p.1,List.mem_range.mpr (highBound k _),
    List.mem_map.mpr ⟨high k p.2,List.mem_range.mpr (highBound k _),rfl⟩⟩⟩
theorem coverage (k : Nat) (p : P) (g : Good p) :
    ∃ i, i < L k * R k ∧ E k (it (F k) i V) p ∧
      ∀ j, j < L k * R k → E k (it (F k) j V) p → j = i := by
  let lab := fun i => code k (it (F k) i V)
  let xs := (List.range (L k * R k)).map lab
  have nd : xs.Nodup := by
    apply List.pairwise_map.mpr
    apply List.pairwise_lt_range.imp_of_mem
    intro i j _ hj lt eq
    exact distinct k i j lt (List.mem_range.mp hj) (decode (primitive k i) (primitive k j) eq)
  have ex : code k p ∈ xs := by
    apply Classical.byContradiction
    intro no
    have d := List.nodup_cons.mpr (And.intro no nd)
    have sub : code k p :: xs ⊆ labels k := by
      intro z hz
      rcases List.mem_cons.mp hz with rfl|u
      · exact inside k p g
      · obtain ⟨i,_,rfl⟩ := List.mem_map.mp u
        exact inside k _ (primitive k i)
    have h := d.length_le_of_subset sub
    simp only [xs,List.length_cons,List.length_map,List.length_range,size] at h
    omega
  obtain ⟨i,hi,e⟩ := List.mem_map.mp ex
  have a := List.mem_range.mp hi
  have b := decode (k:=k) (p:=it (F k) i V) (primitive k i) g e
  refine ⟨i,a,b,?_⟩
  intro j hj w
  have u : ¬ i < j := fun t => distinct k i j t hj (trE b (symE w))
  have v : ¬ j < i := fun t => distinct k j i t a (trE w (symE b))
  omega
#print axioms coverage
theorem compact (k h : Nat) (le : k ≤ h) (p : P) (n : Nat) :
    E k (S (4^(count k h p n % R k)) (it (F h) n p)) (it (F k) n p) := by
  rw [restore k h le p n]
  exact trim _ _ _
#print axioms compact

end GroAll
