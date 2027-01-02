import Lean

/- 29.12.2026	Gro Rueckweg Neun – Pruefentwurf	Navi	GroTeck Hausmeisterservice	GT-2912-BB-EE-Q
   Forschungszuordnung Dennis C. Großer, ORCID 0009-0001-0727-9505.
   Anschluss an BB/CC/DD/EE, N/O und Q; keine allgemeine Fachloesung.
   Fin 9 ist die Restklassendarstellung; 0 steht fuer sichtbare Ziffer 9.
   Eigenstaendiger Entwurf, keine Originaldatei ersetzt. -/

namespace GroRueckwegNeun

-- BB: Paritaet ist genau die unbeschraenkte ganzzahlige Existenzbedingung.
theorem GroParitaet (s d : Int) :
    (∃ a b : Int, a+b=s ∧ b-a=d) ↔ s%2=d%2 := by
  constructor
  · rintro ⟨a,b,hs,hd⟩
    omega
  · intro h
    exact ⟨(s-d)/2,(s+d)/2,by omega,by omega⟩

theorem GroPaarRueckEindeutig (s d a b : Int) (hs : a+b=s) (hd : b-a=d) :
    a=(s-d)/2 ∧ b=(s+d)/2 := by omega

-- CC: vier ungekürzte Werte, zwei Paarstufen.
def CC (a b c d : Int) : Int × Int × Int × Int :=
  (a+b+c+d, (c+d)-(a+b), (b-a)+(d-c), (d-c)-(b-a))

theorem GroCCInjektiv (a b c d e f g h : Int) (he : CC a b c d = CC e f g h) :
    a=e ∧ b=f ∧ c=g ∧ d=h := by
  simp [CC] at he
  omega

theorem GroCCBeispiel : CC 2 3 5 8 = (18,8,4,2) := by decide

-- DD: Addition, gerichtete Differenz und inverse Multiplikation mit 5 modulo neun.
abbrev Neun := Fin 9
def T9 (p : Neun × Neun) : Neun × Neun := (p.1+p.2,p.2-p.1)
def I9 (p : Neun × Neun) : Neun × Neun := (5*(p.1-p.2),5*(p.1+p.2))

theorem GroNeunLinks : ∀ a b : Neun, I9 (T9 (a,b)) = (a,b) := by decide
theorem GroNeunRechts : ∀ a b : Neun, T9 (I9 (a,b)) = (a,b) := by decide
theorem GroNeunLinksP (x : Neun × Neun) : I9 (T9 x)=x := by
  rcases x with ⟨a,b⟩
  exact GroNeunLinks a b
theorem GroNeunRechtsP (x : Neun × Neun) : T9 (I9 x)=x := by
  rcases x with ⟨a,b⟩
  exact GroNeunRechts a b

-- Der rekursive Block steht fuer genau 2^n Ziffern in fester Reihenfolge.
def Block : Nat → Type
  | 0 => Neun
  | n+1 => Block n × Block n

def Mix : (n : Nat) → Block n × Block n → Block n × Block n
  | 0, x => T9 x
  | n+1, ((a,b),(c,d)) =>
    let l := Mix n (a,c)
    let r := Mix n (b,d)
    ((l.1,r.1),(l.2,r.2))

def Unmix : (n : Nat) → Block n × Block n → Block n × Block n
  | 0, x => I9 x
  | n+1, ((a,b),(c,d)) =>
    let l := Unmix n (a,c)
    let r := Unmix n (b,d)
    ((l.1,r.1),(l.2,r.2))

theorem GroMixLinks : ∀ n (x : Block n × Block n), Unmix n (Mix n x)=x := by
  intro n
  induction n with
  | zero => intro x; exact GroNeunLinksP x
  | succ n ih =>
    rintro ⟨⟨a,b⟩,⟨c,d⟩⟩
    simp [Mix, Unmix, ih]

theorem GroMixRechts : ∀ n (x : Block n × Block n), Mix n (Unmix n x)=x := by
  intro n
  induction n with
  | zero => intro x; exact GroNeunRechtsP x
  | succ n ih =>
    rintro ⟨⟨a,b⟩,⟨c,d⟩⟩
    simp [Mix, Unmix, ih]

-- EE: Teilbloecke rekursiv rechnen, dann Summe/Differenz gruppieren.
def Vor : (n : Nat) → Block n → Block n
  | 0, x => x
  | n+1, (a,b) => Mix n (Vor n a,Vor n b)

def Rueck : (n : Nat) → Block n → Block n
  | 0, x => x
  | n+1, x => let p := Unmix n x; (Rueck n p.1,Rueck n p.2)

theorem GroEEHinRueck : ∀ n (x : Block n), Rueck n (Vor n x)=x := by
  intro n
  induction n with
  | zero => intro x; rfl
  | succ n ih => rintro ⟨a,b⟩; simp [Vor, Rueck, GroMixLinks, ih] <;> rfl

theorem GroEERueckHin : ∀ n (x : Block n), Vor n (Rueck n x)=x := by
  intro n
  induction n with
  | zero => intro x; rfl
  | succ n ih =>
    intro x
    simp [Vor, Rueck, ih]
    exact GroMixRechts n x

theorem GroEEInjektiv (n : Nat) (x y : Block n) (h : Vor n x = Vor n y) : x=y := by
  have hg := congrArg (Rueck n) h
  simpa only [GroEEHinRueck] using hg

theorem GroEESurjektiv (n : Nat) (y : Block n) : ∃ x : Block n, Vor n x=y :=
  ⟨Rueck n y, GroEERueckHin n y⟩

-- AA: jede boolesche Zielfrage ist ueber den invertierbaren Zustand rueckfuehrbar.
theorem GroEEHinreichend (n : Nat) (Q : Block n → Bool) :
    ∃ g : Block n → Bool, ∀ x, Q x = g (Vor n x) := by
  refine ⟨fun y => Q (Rueck n y), ?_⟩
  intro x
  simp only [GroEEHinRueck]

-- CC allgemein: die Paarinjektivitaet bleibt durch Blockkomposition erhalten.
abbrev GanzBlock : Nat → Type
  | 0 => Int
  | n+1 => GanzBlock n × GanzBlock n

def TMix : (n : Nat) → GanzBlock n × GanzBlock n → GanzBlock n × GanzBlock n
  | 0, (a,b) => (a+b,b-a)
  | n+1, ((a,b),(c,d)) =>
    let l := TMix n (a,c)
    let r := TMix n (b,d)
    ((l.1,r.1),(l.2,r.2))

theorem GroTMixInjektiv : ∀ n (x y : GanzBlock n × GanzBlock n), TMix n x=TMix n y → x=y := by
  intro n
  induction n with
  | zero =>
    rintro ⟨a,b⟩ ⟨c,d⟩ h
    change ((a:Int)+(b:Int),(b:Int)-(a:Int)) = ((c:Int)+(d:Int),(d:Int)-(c:Int)) at h
    have hsum : (a:Int)+(b:Int) = (c:Int)+(d:Int) := congrArg Prod.fst h
    have hdiff : (b:Int)-(a:Int) = (d:Int)-(c:Int) := congrArg Prod.snd h
    have hab := GroPaarRueckEindeutig ((c:Int)+(d:Int)) ((d:Int)-(c:Int)) (a:Int) (b:Int) hsum hdiff
    have hcd := GroPaarRueckEindeutig ((c:Int)+(d:Int)) ((d:Int)-(c:Int)) (c:Int) (d:Int) rfl rfl
    exact Prod.ext (hab.1.trans hcd.1.symm) (hab.2.trans hcd.2.symm)
  | succ n ih =>
    rintro ⟨⟨a,b⟩,⟨c,d⟩⟩ ⟨⟨e,f⟩,⟨g,h⟩⟩ he
    have hl : TMix n (a,c) = TMix n (e,g) := by
      have h1 := congrArg (fun p : GanzBlock (n+1) × GanzBlock (n+1) => (p.1.1,p.2.1)) he
      simpa only [TMix] using h1
    have hr : TMix n (b,d) = TMix n (f,h) := by
      have h1 := congrArg (fun p : GanzBlock (n+1) × GanzBlock (n+1) => (p.1.2,p.2.2)) he
      simpa only [TMix] using h1
    have hp := ih (a,c) (e,g) hl
    have hq := ih (b,d) (f,h) hr
    have ha := congrArg Prod.fst hp
    have hc := congrArg Prod.snd hp
    have hb := congrArg Prod.fst hq
    have hd := congrArg Prod.snd hq
    cases ha; cases hb; cases hc; cases hd; rfl

def GanzVor : (n : Nat) → GanzBlock n → GanzBlock n
  | 0, x => x
  | n+1, (a,b) => TMix n (GanzVor n a,GanzVor n b)

theorem GroCCRekursivInjektiv : ∀ n (x y : GanzBlock n), GanzVor n x = GanzVor n y → x=y := by
  intro n
  induction n with
  | zero => intro x y h; exact h
  | succ n ih =>
    rintro ⟨a,b⟩ ⟨c,d⟩ he
    have hp := GroTMixInjektiv n (GanzVor n a,GanzVor n b) (GanzVor n c,GanzVor n d) he
    have ha := ih a c (congrArg Prod.fst hp)
    have hb := ih b d (congrArg Prod.snd hp)
    cases ha; cases hb; rfl

def ddVier (a b c d : Neun) : (Neun × Neun) × (Neun × Neun) :=
  let l := T9 (a,b)
  let r := T9 (c,d)
  (T9 (l.1,r.1),T9 (l.2,r.2))

theorem GroDDBeispiel : ddVier 2 3 5 8 = ((0,8),(4,2)) := by decide
theorem GroEEBeispiel : Vor 2 (((2:Neun),(3:Neun)),((5:Neun),(8:Neun))) = (((0:Neun),(4:Neun)),((8:Neun),(2:Neun))) := by rfl
theorem GroDDUndEEPermutation (a b c d : Neun) :
    Vor 2 ((a,b),(c,d)) = let p:=ddVier a b c d; ((p.1.1,p.2.1),(p.1.2,p.2.2)) := by rfl

-- N: geschlossener Ring geordneter gewoehnlicher Nachbarsummen.
def Lauf : List Int → Int → Int
  | [], x => x
  | s::ss, x => Lauf ss (s-x)

theorem GroRingDifferenz (ss : List Int) (x y : Int) :
    Lauf ss x - Lauf ss y = if ss.length%2=0 then x-y else y-x := by
  induction ss generalizing x y with
  | nil => simp [Lauf]
  | cons s ss ih =>
    simp only [Lauf, List.length_cons]
    rw [ih]
    split <;> split <;> omega

theorem GroRingGerade (ss : List Int) (x : Int) (h : ss.length%2=0) :
    Lauf ss x=x ↔ Lauf ss 0=0 := by
  have hd := GroRingDifferenz ss x 0
  simp [h] at hd
  omega

theorem GroRingUngerade (ss : List Int) (x : Int) (h : ss.length%2=1) :
    Lauf ss x=x ↔ Lauf ss 0=2*x := by
  have hn : ss.length%2≠0 := by omega
  have hd := GroRingDifferenz ss x 0
  simp [hn] at hd
  omega

theorem GroRingUngeradeEindeutig (ss : List Int) (x y : Int) (h : ss.length%2=1)
    (hx : Lauf ss x=x) (hy : Lauf ss y=y) : x=y := by
  have a := (GroRingUngerade ss x h).mp hx
  have b := (GroRingUngerade ss y h).mp hy
  omega

theorem GroRingUngeradeExistenz (ss : List Int) (h : ss.length%2=1) :
    (∃ x : Int, Lauf ss x=x) ↔ Lauf ss 0%2=0 := by
  constructor
  · rintro ⟨x,hx⟩; have h1 := (GroRingUngerade ss x h).mp hx; omega
  · intro hx; refine ⟨Lauf ss 0 / 2, (GroRingUngerade ss _ h).mpr ?_⟩; omega

def Gilt (q : Int) : List Int → Int → Int → Bool
  | [], start, x => decide (1 ≤ x ∧ x ≤ q ∧ x=start)
  | s::ss, start, x => decide (1 ≤ x ∧ x ≤ q) && Gilt q ss start (s-x)

-- Beschraenkter Ring: das Startintervall bildet alle Stellen ab.
def Zulässig (q : Int) : List Int → Int → Prop
  | [], x => 1 ≤ x ∧ x ≤ q
  | s::ss, x => (1 ≤ x ∧ x ≤ q) ∧ Zulässig q ss (s-x)

def Intervall (q : Int) : List Int → Int × Int
  | [] => (1,q)
  | s::ss => let p := Intervall q ss; (max 1 (s-p.2), min q (s-p.1))

theorem GroStartIntervall (q : Int) (ss : List Int) (x : Int) :
    Zulässig q ss x ↔ (Intervall q ss).1 ≤ x ∧ x ≤ (Intervall q ss).2 := by
  induction ss generalizing x with
  | nil => rfl
  | cons s ss ih =>
    simp only [Zulässig, Intervall]
    rw [ih]
    omega

theorem GroRingGeradeBeschraenkt (q : Int) (ss : List Int) (x : Int) (h : ss.length%2=0) :
    (Zulässig q ss x ∧ Lauf ss x=x) ↔
    ((Intervall q ss).1 ≤ x ∧ x ≤ (Intervall q ss).2) ∧ Lauf ss 0=0 := by
  rw [GroStartIntervall, GroRingGerade ss x h]

theorem GroRingUngeradeBeschraenkt (q : Int) (ss : List Int) (x : Int) (h : ss.length%2=1) :
    (Zulässig q ss x ∧ Lauf ss x=x) ↔
    ((Intervall q ss).1 ≤ x ∧ x ≤ (Intervall q ss).2) ∧ Lauf ss 0=2*x := by
  rw [GroStartIntervall, GroRingUngerade ss x h]

theorem GroRingGeradeExistenzBeschraenkt (q : Int) (ss : List Int) (h : ss.length%2=0) :
    (∃ x, Zulässig q ss x ∧ Lauf ss x=x) ↔
    (Intervall q ss).1 ≤ (Intervall q ss).2 ∧ Lauf ss 0=0 := by
  constructor
  · rintro ⟨x,hx⟩
    have hp := (GroRingGeradeBeschraenkt q ss x h).mp hx
    exact ⟨by omega, hp.2⟩
  · intro hp
    refine ⟨(Intervall q ss).1, (GroRingGeradeBeschraenkt q ss _ h).mpr ?_⟩
    exact ⟨⟨by omega,hp.1⟩,hp.2⟩

theorem GroRingUngeradeExistenzBeschraenkt (q : Int) (ss : List Int) (h : ss.length%2=1) :
    (∃ x, Zulässig q ss x ∧ Lauf ss x=x) ↔
    Lauf ss 0%2=0 ∧ (Intervall q ss).1 ≤ Lauf ss 0/2 ∧ Lauf ss 0/2 ≤ (Intervall q ss).2 := by
  constructor
  · rintro ⟨x,hx⟩
    have hp := (GroRingUngeradeBeschraenkt q ss x h).mp hx
    omega
  · intro hp
    refine ⟨Lauf ss 0/2, (GroRingUngeradeBeschraenkt q ss _ h).mpr ?_⟩
    omega

def Ring24 : List Int := [2,3,5,8,4,3,7,1,8,9,8,8,7,6,4,1,5,6,2,8,1,9,1,1]
def Nachbar24 := List.zipWith (·+·) Ring24 (Ring24.drop 1 ++ Ring24.take 1)
def Startwerte : List Int := [1,2,3,4,5,6,7,8,9]
def D (x : Int) := 1+(x-1)%9
def ModLauf : List Int → Int → Int
  | [], x => x
  | s::ss, x => ModLauf ss (D (s-x))

theorem GroRing24Exakt : (Startwerte.filter fun x => Gilt 9 Nachbar24 x x)=[2] := by decide
set_option maxRecDepth 8192 in
theorem GroRing24Modular : (Startwerte.filter fun x => ModLauf Nachbar24 x == x).length=9 := by decide

-- Bruecke Fin 9 <-> sichtbare Ziffern 1..9, ohne die Nullklasse zu verlieren.
def Sicht (x : Neun) : Int := if x.val=0 then 9 else Int.ofNat x.val
set_option maxRecDepth 8192 in
theorem GroNeunSicht : ∀ a b : Neun,
    Sicht (T9 (a,b)).1 = D (Sicht a + Sicht b) ∧
    Sicht (T9 (a,b)).2 = D (Sicht b - Sicht a) := by decide
set_option maxRecDepth 8192 in
theorem GroNeunSichtInverse : ∀ s d : Neun,
    Sicht (I9 (s,d)).1 = D (5*(Sicht s - Sicht d)) ∧
    Sicht (I9 (s,d)).2 = D (5*(Sicht s + Sicht d)) := by decide

def ModSpur : List Int → Int → List Int
  | [], x => [x]
  | s::ss, x => x :: ModSpur ss (D (s-x))

def ZyklischFib24 (x : Int) : Bool :=
  let a := (ModSpur Nachbar24 x).take 24
  (List.range 24).all fun i => a[i]! == D (a[(i+22)%24]! + a[(i+23)%24]!)

set_option maxRecDepth 8192 in
theorem GroRing24ZusaetzlicherBezug : Startwerte.filter ZyklischFib24 = [2] := by decide

-- Q: sechs Rundwege (drei gerichtete Uebergaben je Weg).
def Wege : List (List Nat) := [[0,1,2,0],[0,2,1,0],[1,0,2,1],[1,2,0,1],[2,0,1,2],[2,1,0,2]]
def Kanten : List (Nat × Nat) := Wege.flatMap fun w => List.zip w (w.drop 1)
theorem GroQAnzahl : Kanten.length=18 := by decide
theorem GroQKanten : ([ (0,1),(0,2),(1,0),(1,2),(2,0),(2,1)] : List (Nat × Nat)).all (fun k => Kanten.count k == 3)=true := by decide

#print axioms GroParitaet
#print axioms GroPaarRueckEindeutig
#print axioms GroCCInjektiv
#print axioms GroNeunLinks
#print axioms GroNeunRechts
#print axioms GroMixLinks
#print axioms GroMixRechts
#print axioms GroEEHinRueck
#print axioms GroEERueckHin
#print axioms GroEEInjektiv
#print axioms GroEESurjektiv
#print axioms GroEEHinreichend
#print axioms GroTMixInjektiv
#print axioms GroCCRekursivInjektiv
#print axioms GroDDUndEEPermutation
#print axioms GroRingDifferenz
#print axioms GroRingGerade
#print axioms GroRingUngerade
#print axioms GroRingUngeradeEindeutig
#print axioms GroRingUngeradeExistenz
#print axioms GroStartIntervall
#print axioms GroRingGeradeBeschraenkt
#print axioms GroRingUngeradeBeschraenkt
#print axioms GroRingGeradeExistenzBeschraenkt
#print axioms GroRingUngeradeExistenzBeschraenkt
#print axioms GroRing24Exakt
#print axioms GroRing24Modular
#print axioms GroNeunSicht
#print axioms GroNeunSichtInverse
#print axioms GroRing24ZusaetzlicherBezug
#print axioms GroQAnzahl
#print axioms GroQKanten
#print axioms GroCCBeispiel
#print axioms GroNeunLinksP
#print axioms GroNeunRechtsP
#print axioms GroDDBeispiel
#print axioms GroEEBeispiel
end GroRueckwegNeun

/- 29.12.2026	Lean-Pruefentwurf GT-2912 BB-EE N/O Q	Navi	GroTeck Hausmeisterservice	GT-2912-BB-EE-Q -/
