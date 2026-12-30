import Lean

/- 30.12.2026 | GT-MAT-SPIEGEL-3012 | Dennis Christian Großer
   ORCID 0009-0001-0727-9505 | GroTeck Hausmeisterservice / KiBi Spezial
   Forschungsimpuls Dennis; Formalisierung KI-unterstützt (Navi).
   Drei mathematische Teilmodelle, kein Millennium-Beweis. -/
namespace GroSpiegelungsTeilbeweise

-- R-03: ungekürzte Folge und ganzzahlige Mitten.
def Kette : Nat → Nat
  | 0 => 2
  | 1 => 3
  | n+2 => Kette n + Kette (n+1)

theorem KetteSchritt (n : Nat) : Kette (n+2) = Kette n + Kette (n+1) := rfl

theorem KetteDreisprung (n : Nat) :
    Kette (n+3) = Kette n + 2 * Kette (n+1) := by
  have h := KetteSchritt n
  have h' := KetteSchritt (n+1)
  simp only [Nat.add_assoc, Nat.reduceAdd] at h'
  omega

theorem KetteSechssprung (n : Nat) :
    Kette (n+6) = 4 * Kette (n+3) + Kette n := by
  have h0 := KetteSchritt n
  have h1 := KetteSchritt (n+1)
  have h2 := KetteSchritt (n+2)
  have h3 := KetteSchritt (n+3)
  have h4 := KetteSchritt (n+4)
  simp only [Nat.add_assoc, Nat.reduceAdd] at h1 h2 h3 h4
  omega

theorem KetteParitaet (j : Nat) :
    Kette (3*j) % 2 = 0 ∧ Kette (3*j+1) % 2 = 1 ∧ Kette (3*j+2) % 2 = 1 := by
  induction j with
  | zero => decide
  | succ j ih =>
    obtain ⟨h0,h1,h2⟩ := ih
    have q0 := KetteSchritt (3*j+1)
    have q1 := KetteSchritt (3*j+2)
    have q2 := KetteSchritt (3*j+3)
    simp only [Nat.mul_succ, Nat.add_assoc, Nat.reduceAdd] at q0 q1 q2 ⊢
    omega

theorem MitteParitaetGenauDann (n : Nat) :
    Kette (n+2) % 2 = 0 ↔ n%3=1 := by
  have p := KetteParitaet (n/3)
  have q := KetteParitaet (n/3+1)
  have e : n = 3*(n/3)+n%3 := by omega
  by_cases h0 : n%3=0
  · have eq : n+2=3*(n/3)+2 := by omega
    rw [eq,p.2.2]
    omega
  by_cases h1 : n%3=1
  · have eq : n+2=3*(n/3+1) := by omega
    rw [eq,q.1]
    omega
  · have eq : n+2=3*(n/3+1)+1 := by omega
    rw [eq,q.2.1]
    omega

theorem KettePosWachsend (n : Nat) : 0 < Kette n ∧ Kette n < Kette (n+1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    have h := KetteSchritt n
    simp only [Nat.add_assoc, Nat.reduceAdd] at ih h ⊢
    exact ⟨by omega, by omega⟩

def Mitte (j : Nat) : Nat := Kette (3*j+3) / 2

theorem MitteExakt (j : Nat) : 2 * Mitte j = Kette (3*j+3) := by
  unfold Mitte
  have h := (KetteParitaet (j+1)).1
  rw [show 3*(j+1) = 3*j+3 by omega] at h
  omega

theorem MittenRekursion (j : Nat) :
    Mitte (j+2) = 4 * Mitte (j+1) + Mitte j := by
  have h0 := MitteExakt j
  have h1 := MitteExakt (j+1)
  have h2 := MitteExakt (j+2)
  have h := KetteSechssprung (3*j+3)
  rw [show 3*(j+1)+3 = (3*j+3)+3 by omega] at h1
  rw [show 3*(j+2)+3 = (3*j+3)+6 by omega] at h2
  omega

theorem MittenAnfang : Mitte 0 = 4 ∧ Mitte 1 = 17 ∧ Mitte 2 = 72 ∧ Mitte 3 = 305 := by decide

theorem ZwischenFixpunkt (a b : Int) (hab : a < b) :
    (∃ x : Int, a < x ∧ x < b ∧ a+b-x=x) ↔ (a+b)%2=0 := by
  constructor
  · intro ⟨x,_,_,h⟩
    omega
  · intro h
    exact ⟨(a+b)/2, by omega, by omega, by omega⟩

-- R-05: alle Rückwegspiegel werden durch drei Startwerte bestimmt.
def D : List Nat := [2,3,4,5,6,7,8,9]
def T : Nat → Nat
  | 2 => 8 | 3 => 9 | 4 => 7 | 5 => 2 | 6 => 3 | 7 => 4 | 8 => 5 | 9 => 6 | x => x
def Ti : Nat → Nat
  | 2 => 5 | 3 => 6 | 4 => 7 | 5 => 8 | 6 => 9 | 7 => 4 | 8 => 2 | 9 => 3 | x => x

def SpiegelAus (a b c : Nat) : Nat → Nat
  | 2 => a | 3 => b | 4 => c
  | 8 => Ti a | 5 => Ti (Ti a)
  | 9 => Ti b | 6 => Ti (Ti b)
  | 7 => Ti c | x => x

theorem SpiegelBestimmt (S : Nat → Nat) (h : ∀ x ∈ D, S (T x) = Ti (S x))
    (x : Nat) (hx : x ∈ D) :
    S x = SpiegelAus (S 2) (S 3) (S 4) x := by
  have h2 := h 2 (by decide)
  have h3 := h 3 (by decide)
  have h4 := h 4 (by decide)
  have h8 := h 8 (by decide)
  have h9 := h 9 (by decide)
  change S 8 = Ti (S 2) at h2
  change S 9 = Ti (S 3) at h3
  change S 7 = Ti (S 4) at h4
  change S 5 = Ti (S 8) at h8
  change S 6 = Ti (S 9) at h9
  simp [D] at hx
  rcases hx with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals simp [SpiegelAus, h2,h3,h4,h8,h9]

def gueltig (S : Nat → Nat) : Bool :=
  D.all (fun x => D.contains (S x) && S (S x) == x && S (T x) == Ti (S x))

def Kandidaten : List (Nat × Nat × Nat) :=
  D.flatMap (fun a => D.flatMap (fun b => D.map (fun c => (a,b,c))))

def Spiegel : List (Nat × Nat × Nat) :=
  Kandidaten.filter (fun (a,b,c) => gueltig (SpiegelAus a b c))

theorem TGeschlossen (x : Nat) (hx : x ∈ D) : T x ∈ D := by
  simp [D] at hx
  rcases hx with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide

theorem SpiegelKonjugation (S : Nat → Nat)
    (geschlossen : ∀ x ∈ D, S x ∈ D)
    (invol : ∀ x ∈ D, S (S x) = x)
    (konj : ∀ x ∈ D, S (T (S x)) = Ti x) :
    ∀ x ∈ D, S (T x) = Ti (S x) := by
  intro x hx
  have h := konj (S x) (geschlossen x hx)
  rw [invol x hx] at h
  exact h

theorem SpiegelVollstaendig (S : Nat → Nat)
    (geschlossen : ∀ x ∈ D, S x ∈ D)
    (invol : ∀ x ∈ D, S (S x) = x)
    (konj : ∀ x ∈ D, S (T (S x)) = Ti x) :
    (S 2,S 3,S 4) ∈ Spiegel := by
  have hk := SpiegelKonjugation S geschlossen invol konj
  apply List.mem_filter.mpr
  constructor
  · unfold Kandidaten
    exact List.mem_flatMap.mpr ⟨S 2, geschlossen 2 (by decide),
      List.mem_flatMap.mpr ⟨S 3, geschlossen 3 (by decide),
        List.mem_map.mpr ⟨S 4, geschlossen 4 (by decide), rfl⟩⟩⟩
  · change gueltig (SpiegelAus (S 2) (S 3) (S 4)) = true
    unfold gueltig
    apply List.all_eq_true.mpr
    intro x hx
    have e := SpiegelBestimmt S hk x hx
    have e2 := SpiegelBestimmt S hk (S x) (geschlossen x hx)
    have et := SpiegelBestimmt S hk (T x) (TGeschlossen x hx)
    rw [←e,←e2,←et]
    simp [geschlossen x hx,invol x hx,hk x hx]

theorem SpiegelKorrekt (a b c : Nat) (h : (a,b,c) ∈ Spiegel) :
    ∀ x ∈ D,
      SpiegelAus a b c x ∈ D ∧
      SpiegelAus a b c (SpiegelAus a b c x) = x ∧
      SpiegelAus a b c (T x) = Ti (SpiegelAus a b c x) := by
  have h1 := (List.mem_filter.mp h).2
  change gueltig (SpiegelAus a b c) = true at h1
  unfold gueltig at h1
  intro x hx
  have h2 := List.all_eq_true.mp h1 x hx
  simp [and_assoc] at h2
  exact h2

theorem SpiegelKonjugationKorrekt (a b c : Nat) (h : (a,b,c) ∈ Spiegel)
    (x : Nat) (hx : x ∈ D) :
    SpiegelAus a b c (T (SpiegelAus a b c x)) = Ti x := by
  have h1 := SpiegelKorrekt a b c h x hx
  have h2 := (SpiegelKorrekt a b c h (SpiegelAus a b c x) h1.1).2.2
  rw [h1.2.1] at h2
  exact h2

set_option maxRecDepth 20000 in
set_option maxHeartbeats 0 in
theorem SpiegelOhneDoppelzaehlung : Spiegel.Nodup := by decide

set_option maxRecDepth 20000 in
set_option maxHeartbeats 0 in
theorem Vierundzwanzig : Spiegel.length = 24 := by decide

set_option maxRecDepth 20000 in
set_option maxHeartbeats 0 in
theorem DreiFixpunktfrei :
    (Spiegel.filter (fun (a,b,c) => D.all (fun x => SpiegelAus a b c x != x))).length = 3 := by decide

theorem StartwerteEindeutig (a b c d e f : Nat)
    (h : ∀ x ∈ D, SpiegelAus a b c x = SpiegelAus d e f x) :
    a = d ∧ b = e ∧ c = f := by
  exact ⟨h 2 (by decide), h 3 (by decide), h 4 (by decide)⟩

def Wort (S : Nat → Nat) (w : List Bool) (x : Nat) : Nat :=
  w.foldl (fun u vor => if vor then T u else S u) x
def Woerter : List (List Bool) :=
  [[],[true],[false],[true,true],[true,false],[false,true],[false,false],
   [true,true,true],[true,true,false],[true,false,true],[true,false,false],
   [false,true,true],[false,true,false],[false,false,true],[false,false,false]]

def Rueckweg (S : Nat → Nat) (w : List Bool) : Bool :=
  D.all (fun x => Wort S w x == Ti x)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 0 in
theorem STSEinzigerKurzweg :
    Spiegel.all (fun (a,b,c) =>
      (Woerter.filter (Rueckweg (SpiegelAus a b c))) == [[false,true,false]]) = true := by decide

-- R-04/U01/U03: zwei Spiegelbeobachtungen auf Restklassen.
def RestGleich (n x y : Int) : Prop := n ∣ x-y
def BeobachtungGleich (n x y : Int) : Prop :=
  RestGleich n x y ∨ RestGleich n x (-y)
def RingEindeutig (n h : Int) : Prop :=
  ∀ x y : Int, BeobachtungGleich n x y →
    BeobachtungGleich n (x+h) (y+h) → RestGleich n x y

theorem ZweiBeobachtungenHin (n h : Int) (hn : ¬ n ∣ 2*h) :
    RingEindeutig n h := by
  intro x y h1 h2
  rcases h1 with q | q
  · exact q
  rcases h2 with r | r
  · unfold RestGleich at r ⊢
    have e : x+h-(y+h) = x-y := by omega
    rwa [e] at r
  · exfalso
    apply hn
    unfold RestGleich at q r
    obtain ⟨k,hk⟩ := q
    obtain ⟨l,hl⟩ := r
    refine ⟨l-k, ?_⟩
    rw [Int.mul_sub]
    omega

theorem ZweiBeobachtungenRueck (n h : Int) (hn : 3 ≤ n)
    (hin : RingEindeutig n h) : ¬ n ∣ 2*h := by
  intro hdiv
  have h1 : BeobachtungGleich n 1 (-1) := by
    right
    unfold RestGleich
    simp
  have h2 : BeobachtungGleich n (1+h) (-1+h) := by
    right
    unfold RestGleich
    have e : 1+h - (-(-1+h)) = 2*h := by omega
    rw [e]
    exact hdiv
  have bad := hin 1 (-1) h1 h2
  unfold RestGleich at bad
  have hd : n ∣ (2:Int) := by
    simpa using bad
  have he := Int.emod_eq_zero_of_dvd hd
  have hm : (2:Int) % n = 2 := Int.emod_eq_of_lt (by omega) (by omega)
  omega

theorem ZweiBeobachtungenGenauDann (n h : Int) (hn : 3 ≤ n) :
    RingEindeutig n h ↔ ¬ n ∣ 2*h :=
  ⟨ZweiBeobachtungenRueck n h hn, ZweiBeobachtungenHin n h⟩

#print axioms KetteSchritt
#print axioms KetteDreisprung
#print axioms KetteSechssprung
#print axioms KetteParitaet
#print axioms MitteParitaetGenauDann
#print axioms KettePosWachsend
#print axioms MitteExakt
#print axioms MittenRekursion
#print axioms MittenAnfang
#print axioms ZwischenFixpunkt
#print axioms SpiegelBestimmt
#print axioms TGeschlossen
#print axioms SpiegelKonjugation
#print axioms SpiegelVollstaendig
#print axioms SpiegelKorrekt
#print axioms SpiegelKonjugationKorrekt
#print axioms SpiegelOhneDoppelzaehlung
#print axioms Vierundzwanzig
#print axioms DreiFixpunktfrei
#print axioms StartwerteEindeutig
#print axioms STSEinzigerKurzweg
#print axioms ZweiBeobachtungenHin
#print axioms ZweiBeobachtungenRueck
#print axioms ZweiBeobachtungenGenauDann

end GroSpiegelungsTeilbeweise
