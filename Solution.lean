module

public import Lean

@[expose] public section

/-
30.12.2026 | GT-MAT-DREIER-RUECKWEG-3012
Dennis Christian Großer | ORCID 0009-0001-0727-9505
GroTeck Hausmeisterservice / KiBi Spezial | Ausarbeitung Navi
Ganzzahlige Matrixhebung, Modulo-3-Phasenwahl und Phasenindex.
-/
namespace GroDreierPhasenrueckweg

-- Koeffizienten (a,b) der Matrix aI+bM, M=(0,1;1,1), M²=I+M.
def cmul (x y : Int × Int) : Int × Int :=
  (x.1*y.1+x.2*y.2, x.1*y.2+x.2*y.1+x.2*y.2)

def cube (x : Int × Int) : Int × Int := cmul (cmul x x) x

def coeff (n : Nat) : Int × Int :=
  match n with
  | 0 => (1,0)
  | n+1 => cmul (coeff n) (0,1)

theorem GroKoeffAssoziativ (x y z : Int × Int) :
    cmul (cmul x y) z = cmul x (cmul y z) := by
  apply Prod.ext <;> simp only [cmul] <;> grind

theorem GroKoeffAddition (n m : Nat) :
    coeff (n+m) = cmul (coeff n) (coeff m) := by
  induction m with
  | zero =>
    simp [coeff, cmul]
  | succ m ih =>
    rw [Nat.add_succ, coeff, ih, GroKoeffAssoziativ]
    rfl

theorem GroKoeffGrundacht : coeff 8 = (13,21) := by decide

def hup (t u v : Int) : Int :=
  u + 3*t*(u*u+v*v) + 3*t*t*(u*u*u+3*u*v*v+v*v*v)
def hvp (t u v : Int) : Int :=
  v + 3*t*(2*u*v+v*v) + 3*t*t*(3*u*u*v+3*u*v*v+2*v*v*v)

-- Kubieren hebt die Dreierpotenz und erhält den Rest der Koeffizienten.
theorem GroKubischeHebung (t u v : Int) :
    cube (1+3*t*u,3*t*v) =
      (1+9*t*hup t u v,9*t*hvp t u v) := by
  apply Prod.ext <;> simp only [cube, cmul, hup, hvp] <;> grind

theorem GroHebungRest (t u v : Int) :
    (hup t u v) % 3 = u % 3 ∧ (hvp t u v) % 3 = v % 3 := by
  constructor
  · have h : hup t u v = u + 3*(t*(u*u+v*v)+t*t*(u*u*u+3*u*v*v+v*v*v)) := by
      unfold hup
      grind
    rw [h]
    omega
  · have h : hvp t u v = v + 3*(t*(2*u*v+v*v)+t*t*(3*u*u*v+3*u*v*v+2*v*v*v)) := by
      unfold hvp
      grind
    rw [h]
    omega

-- Allgemeine arithmetische Hebung: jede Potenz 8·3^j.
theorem GroAllgemeineMatrixhebung (j : Nat) :
    ∃ u v : Int,
      coeff (8*3^j) = (1+3*(3:Int)^j*u,3*(3:Int)^j*v) ∧
        u % 3 = 1 ∧ v % 3 = 1 := by
  induction j with
  | zero =>
    exact ⟨4,7,by decide,by decide,by decide⟩
  | succ j ih =>
    obtain ⟨u,v,huv,hu,hv⟩ := ih
    let t : Int := (3:Int)^j
    refine ⟨hup t u v,hvp t u v,?_,?_,?_⟩
    · have hN : 8*3^(j+1) = (8*3^j + 8*3^j) + 8*3^j := by
        rw [Nat.pow_succ]
        omega
      rw [hN,GroKoeffAddition,GroKoeffAddition,huv]
      change cube (1+3*t*u,3*t*v) = _
      rw [GroKubischeHebung]
      simp only [Int.pow_succ]
      apply Prod.ext <;> simp only [t] <;> grind
    · exact (GroHebungRest t u v).1.trans hu
    · exact (GroHebungRest t u v).2.trans hv

-- Koeffizienten wirken tatsächlich als Schritt der Paarfolge.
def act (c p : Int × Int) : Int × Int :=
  (c.1*p.1+c.2*p.2,c.2*p.1+(c.1+c.2)*p.2)

def weg (n : Nat) (p : Int × Int) : Int × Int := act (coeff n) p

theorem GroAktionsProdukt (x y p : Int × Int) :
    act (cmul x y) p = act x (act y p) := by
  apply Prod.ext <;> simp only [act,cmul] <;> grind

theorem GroWegAddition (n m : Nat) (p : Int × Int) :
    weg (n+m) p = weg n (weg m p) := by
  unfold weg
  rw [GroKoeffAddition,GroAktionsProdukt]

theorem GroWegNull (p : Int × Int) : weg 0 p=p := by
  apply Prod.ext <;> simp [weg,coeff,act]

theorem GroWegSchritt (n : Nat) (p : Int × Int) :
    weg (n+1) p = ((weg n p).2,(weg n p).1+(weg n p).2) := by
  rw [show n+1=1+n by omega,GroWegAddition]
  simp [weg,coeff,cmul,act]

-- Exakte modulo-3m-Verschiebung für einen bzw. zwei Elternumläufe.
-- Witness-Form: Differenz ist ein Vielfaches von 3m.
theorem GroEinUndZweiHebungen (t r s a b : Int) :
    let m := 3*t
    let c := (1+m*(1+3*r),m*(1+3*s))
    (∃ h i : Int,
      act c (a,b) = (a+m*(a+b)+3*m*h,b+m*(a+2*b)+3*m*i)) ∧
    (∃ h i : Int,
      act c (act c (a,b)) =
        (a+2*m*(a+b)+3*m*h,b+2*m*(a+2*b)+3*m*i)) := by
  dsimp only
  constructor
  · refine ⟨r*a+s*b,s*a+(r+s)*b,?_⟩
    apply Prod.ext <;> simp only [act] <;> grind
  · let u := 1+3*r
    let v := 1+3*s
    refine ⟨2*(r*a+s*b)+t*((u*u+v*v)*a+(2*u*v+v*v)*b),
      2*(s*a+(r+s)*b)+t*((2*u*v+v*v)*a+(u*u+2*u*v+2*v*v)*b),?_⟩
    apply Prod.ext <;> simp only [act,u,v] <;> grind

theorem GroPhasenHebungGanzzahlig (j : Nat) (a b : Int) :
    let m := 3*(3:Int)^j
    let L := 8*3^j
    ∀ d : Nat, d < 3 →
      ∃ h i : Int,
        weg (d*L) (a,b) =
          (a+(d:Int)*m*(a+b)+3*m*h,b+(d:Int)*m*(a+2*b)+3*m*i) := by
  dsimp only
  obtain ⟨u,v,huv,hu,hv⟩ := GroAllgemeineMatrixhebung j
  let r := u/3
  let s := v/3
  have hU : u=1+3*r := by dsimp [r]; omega
  have hV : v=1+3*s := by dsimp [s]; omega
  have hc := GroEinUndZweiHebungen ((3:Int)^j) r s a b
  intro d hd
  have hcases : d=0 ∨ d=1 ∨ d=2 := by omega
  rcases hcases with h | h | h
  · subst d
    refine ⟨0,0,?_⟩
    simp [GroWegNull]
  · subst d
    simpa [weg,huv,hU,hV] using hc.1
  · subst d
    rw [show 2*(8*3^j) = (8*3^j)+(8*3^j) by omega,GroWegAddition]
    simpa [weg,huv,hU,hV] using hc.2

-- Fin3: Verschiebungsvektor B·w und expliziter Decoder.
def ziffer (d e r s : Fin 3) : Fin 3 :=
  if d = 0 then s*e else r*d

theorem GroVerschiebungNichtNull :
    ∀ a b : Fin 3, (a ≠ 0 ∨ b ≠ 0) →
      (a+b ≠ 0 ∨ a+2*b ≠ 0) := by decide

theorem GroDirekteZiffer :
    ∀ d e p : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      ziffer d e (p*d) (p*e) = p := by decide

theorem GroZifferGenauZulaessig :
    ∀ d e r s : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      ((∃ p : Fin 3, r=p*d ∧ s=p*e) ↔
       (r=ziffer d e r s*d ∧ s=ziffer d e r s*e)) := by decide

theorem GroZifferEindeutig :
    ∀ d e r s p q : Fin 3, (d ≠ 0 ∨ e ≠ 0) →
      r=p*d → s=p*e → r=q*d → s=q*e → p=q := by decide

-- Der Index aus Elternphase und ternärer Ziffer ist eindeutig und vollständig.
theorem GroPhasenIndexEindeutig (L n m d e : Nat)
    (hL : 0 < L) (hn : n < L) (hm : m < L)
    (_hd : d < 3) (_he : e < 3)
    (h : n+d*L=m+e*L) : n=m ∧ d=e := by
  have hnmod : (n+d*L)%L=n := by
    rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hn]
  have hmmod : (m+e*L)%L=m := by
    rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hm]
  have hnm : n=m := by rw [←hnmod,←hmmod,h]
  subst m
  have hde : d*L=e*L := by omega
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right hL hde⟩

-- Restansicht der festen Originalstartbahn.
def sicht (m : Int) (n : Nat) : Int × Int :=
  ((weg n (2,3)).1 % m,(weg n (2,3)).2 % m)

theorem GroBahnPrimitiv (n : Nat) :
    (weg n (2,3)).1 % 3 ≠ 0 ∨ (weg n (2,3)).2 % 3 ≠ 0 := by
  induction n with
  | zero => rw [GroWegNull]; decide
  | succ n ih =>
    rw [GroWegSchritt]
    simp only
    omega

theorem GroGrundbahnEindeutig :
    ∀ n m : Fin 8, sicht 3 n.val = sicht 3 m.val → n=m := by decide

theorem GroRestHebung (a d m A h : Int) :
    (a+d*m*A+3*m*h) % m = a % m := by
  have he : a+d*m*A+3*m*h = a+m*(d*A+3*h) := by grind
  rw [he, Int.add_mul_emod_self_left]

theorem GroRestDifferenz (a d e m A h i : Int) (hm : m ≠ 0)
    (he : (a+d*m*A+3*m*h) % (3*m) =
          (a+e*m*A+3*m*i) % (3*m)) :
    ((d-e)*A) % 3 = 0 := by
  have hz := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp he
  have hdiv := Int.dvd_of_emod_eq_zero hz
  have eq : a+d*m*A+3*m*h-(a+e*m*A+3*m*i)
      = m*((d-e)*A+3*(h-i)) := by grind
  rw [eq,Int.mul_comm 3 m] at hdiv
  have h3 := (Int.mul_dvd_mul_iff_left hm).mp hdiv
  have he' := Int.emod_eq_zero_of_dvd h3
  rw [Int.add_mul_emod_self_left] at he'
  exact he'

theorem GroRestZifferTrennung (a b d e : Int)
    (hp : a%3 ≠ 0 ∨ b%3 ≠ 0)
    (hd : 0 ≤ d ∧ d < 3) (he : 0 ≤ e ∧ e < 3)
    (h1 : ((d-e)*(a+b))%3=0)
    (h2 : ((d-e)*(a+2*b))%3=0) : d=e := by
  have hd' : d=0 ∨ d=1 ∨ d=2 := by omega
  have he' : e=0 ∨ e=1 ∨ e=2 := by omega
  rcases hd' with h|h|h <;> rcases he' with q|q|q <;>
    subst d <;> subst e <;> simp only [Int.reduceSub] at h1 h2 <;> omega

-- Globaler Satz: alle Phasen im vorgegebenen Ring eindeutig.
theorem GroRingPositionEindeutig (j n p : Nat)
    (hn : n < 8*3^j) (hp : p < 8*3^j)
    (he : sicht (3*(3:Int)^j) n = sicht (3*(3:Int)^j) p) : n=p := by
  induction j generalizing n p with
  | zero =>
    have hn' : n < 8 := by simpa using hn
    have hp' : p < 8 := by simpa using hp
    have he' : sicht 3 n = sicht 3 p := by simpa using he
    exact congrArg Fin.val (GroGrundbahnEindeutig ⟨n,hn'⟩ ⟨p,hp'⟩ he')
  | succ j ih =>
    let L : Nat := 8*3^j
    let m : Int := 3*(3:Int)^j
    have hL : 0 < L := by dsimp [L]; exact Nat.mul_pos (by decide) (Nat.pow_pos (by decide))
    have hm : 0 < m := by dsimp [m]; exact Int.mul_pos (by decide) (Int.pow_pos (by decide))
    let r := n%L
    let s := p%L
    let d := n/L
    let e := p/L
    have hr : r<L := Nat.mod_lt _ hL
    have hs : s<L := Nat.mod_lt _ hL
    have hn3 : n < L*3 := by simpa [L,Nat.pow_succ,Nat.mul_assoc] using hn
    have hp3 : p < L*3 := by simpa [L,Nat.pow_succ,Nat.mul_assoc] using hp
    have hd : d<3 := (Nat.div_lt_iff_lt_mul hL).2 (by simpa [Nat.mul_comm] using hn3)
    have he3 : e<3 := (Nat.div_lt_iff_lt_mul hL).2 (by simpa [Nat.mul_comm] using hp3)
    have hnd : n=d*L+r := by dsimp [d,r]; simpa [Nat.mul_comm,Nat.add_comm] using (Nat.mod_add_div n L).symm
    have hpe : p=e*L+s := by dsimp [e,s]; simpa [Nat.mul_comm,Nat.add_comm] using (Nat.mod_add_div p L).symm
    have hshiftN : ∃ h i : Int, weg n (2,3) =
       ((weg r (2,3)).1+(d:Int)*m*((weg r (2,3)).1+(weg r (2,3)).2)+3*m*h,
        (weg r (2,3)).2+(d:Int)*m*((weg r (2,3)).1+2*(weg r (2,3)).2)+3*m*i) := by
      rw [hnd,GroWegAddition]
      exact GroPhasenHebungGanzzahlig j (weg r (2,3)).1 (weg r (2,3)).2 d hd
    have hshiftP : ∃ h i : Int, weg p (2,3) =
       ((weg s (2,3)).1+(e:Int)*m*((weg s (2,3)).1+(weg s (2,3)).2)+3*m*h,
        (weg s (2,3)).2+(e:Int)*m*((weg s (2,3)).1+2*(weg s (2,3)).2)+3*m*i) := by
      rw [hpe,GroWegAddition]
      exact GroPhasenHebungGanzzahlig j (weg s (2,3)).1 (weg s (2,3)).2 e he3
    obtain ⟨h,i,hN⟩ := hshiftN
    obtain ⟨h',i',hP⟩ := hshiftP
    have he' : sicht (3*m) n = sicht (3*m) p := by
      have hmod : 3*m = 3*(3:Int)^(j+1) := by dsimp [m]; rw [Int.pow_succ]; grind
      rw [hmod]; exact he
    have hparentN : sicht m n = sicht m r := by
      unfold sicht
      rw [hN]
      apply Prod.ext <;> simp only <;> apply GroRestHebung
    have hparentP : sicht m p = sicht m s := by
      unfold sicht
      rw [hP]
      apply Prod.ext <;> simp only <;> apply GroRestHebung
    have hred : m ∣ 3*m := ⟨3,by grind⟩
    have hsmall : sicht m n = sicht m p := by
      have hA := congrArg (fun x : Int × Int => x.1 % m) he'
      have hB := congrArg (fun x : Int × Int => x.2 % m) he'
      simp only [sicht,Int.emod_emod_of_dvd _ hred] at hA hB
      exact Prod.ext hA hB
    have hrs : r=s := ih r s hr hs (hparentN.symm.trans (hsmall.trans hparentP))
    rw [←hrs] at hP
    have hA := congrArg Prod.fst he'
    have hB := congrArg Prod.snd he'
    simp only [sicht] at hA hB
    rw [hN,hP] at hA hB
    have h1 := GroRestDifferenz _ _ _ _ _ _ _ (Int.ne_of_gt hm) hA
    have h2 := GroRestDifferenz _ _ _ _ _ _ _ (Int.ne_of_gt hm) hB
    have hde : (d:Int)=(e:Int) := GroRestZifferTrennung _ _ _ _
      (GroBahnPrimitiv r) ⟨Int.natCast_nonneg d,by omega⟩ ⟨Int.natCast_nonneg e,by omega⟩ h1 h2
    have hde' : d=e := by omega
    rw [hnd,hpe,hrs,hde']

-- Die Periode ist wirklich eine Rückkehr, nicht bloß eine obere Schranke
-- für den Indexraum. Zusammen mit Eindeutigkeit folgt die Minimalperiode.
theorem GroRingPeriodisch (j n : Nat) :
    sicht (3*(3:Int)^j) (n+8*3^j) = sicht (3*(3:Int)^j) n := by
  let m := 3*(3:Int)^j
  let L : Nat := 8*3^j
  obtain ⟨h,i,hW⟩ := GroPhasenHebungGanzzahlig j
    (weg n (2,3)).1 (weg n (2,3)).2 1 (by decide)
  have he : weg (n+L) (2,3) = weg (1*L) (weg n (2,3)) := by
    rw [show n+L = L+n by omega,GroWegAddition]
    simp
  change sicht m (n+L) = sicht m n
  unfold sicht
  rw [he,hW]
  apply Prod.ext <;> simp only <;> apply GroRestHebung

theorem GroRingMinimalperiode (j : Nat) (n : Nat)
    (hn : 0 < n) (hlt : n < 8*3^j) :
    sicht (3*(3:Int)^j) n ≠ sicht (3*(3:Int)^j) 0 := by
  intro he
  have h0 : 0 < 8*3^j := by omega
  have hz := GroRingPositionEindeutig j n 0 hlt h0 he
  omega

-- Aus der ganzzahligen Differenz wird die ternäre Ziffer tatsächlich gelesen.
theorem GroRestQuotient (a d m A h : Int) (hm : m ≠ 0) :
    ((a+d*m*A+3*m*h-a)/m)%3 = (d*A)%3 := by
  have he : a+d*m*A+3*m*h-a = m*(d*A+3*h) := by grind
  rw [he,Int.mul_ediv_cancel_left _ hm,Int.add_mul_emod_self_left]

theorem GroNichtNullZifferInvers (d A : Int)
    (hd : 0 ≤ d ∧ d < 3) (hA : A%3 ≠ 0) :
    ((d*A)%3*A)%3 = d := by
  rw [Int.mul_emod,Int.mul_emod d A]
  have hA0 := Int.emod_nonneg A (by decide : (3:Int) ≠ 0)
  have hA3 := Int.emod_lt_of_pos A (by decide : (0:Int)<3)
  have hcases : A%3=1 ∨ A%3=2 := by omega
  have hdcases : d=0 ∨ d=1 ∨ d=2 := by omega
  rcases hcases with h|h <;> rcases hdcases with q|q|q <;> rw [h,q] <;> decide

theorem GroDirekterGanzzahlRueckweg (j : Nat) (a b : Int) (d : Nat)
    (hd : d<3) (hp : a%3 ≠ 0 ∨ b%3 ≠ 0) :
    let m := 3*(3:Int)^j
    let L := 8*3^j
    let v := weg (d*L) (a,b)
    let r := ((v.1-a)/m)%3
    let s := ((v.2-b)/m)%3
    (if (a+b)%3=0 then (s*(a+2*b))%3 else (r*(a+b))%3) = (d:Int) := by
  dsimp only
  let m := 3*(3:Int)^j
  have hm : 0 < m := Int.mul_pos (by decide) (Int.pow_pos (by decide))
  obtain ⟨h,i,hW⟩ := GroPhasenHebungGanzzahlig j a b d hd
  rw [hW]
  simp only
  have h1 := GroRestQuotient a (d:Int) m (a+b) h (Int.ne_of_gt hm)
  have h2 := GroRestQuotient b (d:Int) m (a+2*b) i (Int.ne_of_gt hm)
  dsimp [m] at h1 h2
  rw [h1,h2]
  split
  · rename_i hZ
    have hu : (a+2*b)%3 ≠ 0 := by omega
    exact GroNichtNullZifferInvers _ _ ⟨Int.natCast_nonneg d,by omega⟩ hu
  · rename_i hZ
    exact GroNichtNullZifferInvers _ _ ⟨Int.natCast_nonneg d,by omega⟩ hZ

#print axioms GroKoeffAssoziativ
#print axioms GroKoeffAddition
#print axioms GroKoeffGrundacht
#print axioms GroKubischeHebung
#print axioms GroHebungRest
#print axioms GroAllgemeineMatrixhebung
#print axioms GroAktionsProdukt
#print axioms GroWegAddition
#print axioms GroWegNull
#print axioms GroWegSchritt
#print axioms GroEinUndZweiHebungen
#print axioms GroPhasenHebungGanzzahlig
#print axioms GroVerschiebungNichtNull
#print axioms GroDirekteZiffer
#print axioms GroZifferGenauZulaessig
#print axioms GroZifferEindeutig
#print axioms GroPhasenIndexEindeutig
#print axioms GroBahnPrimitiv
#print axioms GroGrundbahnEindeutig
#print axioms GroRestHebung
#print axioms GroRestDifferenz
#print axioms GroRestZifferTrennung
#print axioms GroRingPositionEindeutig
#print axioms GroRingPeriodisch
#print axioms GroRingMinimalperiode
#print axioms GroRestQuotient
#print axioms GroNichtNullZifferInvers
#print axioms GroDirekterGanzzahlRueckweg

end GroDreierPhasenrueckweg
