/- 30.12.2026 | GT-MAT-R01-GEGENMODELL | Dennis C. Großer / Sunny
Quellen im Repo (Stand origin/main 939c708):
- GroTeckRaetsel/R-01/README.md (Frage und offener Kern UP-O-09)
- GroTeckRaetsel/U02/README.md (Erhaltungsbedingungen aus Minimalprinzip)
- UniversalformelVonUnten.lean (Z. 13-144: Zahl, Anfang, Nachfolger,
  Unterschied, Ordnung, Regel, Additionsregel, MinimumExistiert)
- GroUniversalformel.lean (Z. 174-200: GroKleinsterExistiert)
- GroMengenerhaltung.lean (Z. 31-116: bisheriges Gegenmodell Anzahl^2)
- GroEigeneRaetsel.lean (Z. 8-32: GroVereinigungMitSchnitt, GroNormierteAnzahl)

Zweck und ehrlicher Umfang:
Keine Lösung von R-01 und keine Lösung von UP-O-09, sondern eine scharfe
Eingrenzung direkt auf zweistelligen Rechenregeln F : Zahl → Zahl → Zahl
(statt nur auf Mengenbewertungen wie |A|^2 in GroMengenerhaltung.lean).

Belegt wird:
1. Eine unendliche Familie von Gegenmodellen F_k(a, b) = a + b + k * a * b
   (k ≥ 1, konkret k = 1: a + b + a * b). Jede dieser Regeln erfüllt alle
   sieben Strukturregeln aus U-B-U, Erhaltung und Ordnung:
   Anfang-Erhaltung (links und rechts), Symmetrie, rekursive Gruppierung
   (Assoziativität), Ordnungstreue, strenge Monotonie, Unterschiedserhaltung
   und dieselben Minimierer auf jeder endlichen Kandidatenliste.
   Trotzdem ist keine davon die normale Addition (schon bei 1 und 1 liefert
   k = 1 das Ergebnis 3 statt 2).
2. Der fehlende Baustein: die Einerschritt-Kopplung (F a 1 = Nachfolger a).
3. Der Eindeutigkeitssatz: Kommt diese Einerschritt-Kopplung zu
   Anfang-Erhaltung und Assoziativität hinzu, bleibt nur noch die normale
   Addition übrig (F a b = a + b für alle a, b).

Hinweis zur Eigenständigkeit:
UniversalformelVonUnten.lean steht nicht in der basis_module-Liste des
GitHub-Workflows (.github/workflows/lean-gegenpruefung.yml). Darum werden
die kurzen Grunddefinitionen aus UniversalformelVonUnten.lean hier
wortgetreu übernommen, sodass diese Datei sowohl eigenständig als auch im
Gesamt-Repo ohne Workflow-Änderung kompiliert.

Ohne Mathlib, nur Lean 4.37.1 Kern, kein sorry. -/

namespace GroR01Gegenmodell

/- ===== 1. Grundbausteine (wortgetreu aus UniversalformelVonUnten.lean, Z. 13-73) ===== -/

abbrev Zahl := Nat

def Anfang : Zahl := 0
def Nachfolger (n : Zahl) : Zahl := Nat.succ n
def Unterschied (a b : Zahl) : Prop := a ≠ b
def Ordnung (a b : Zahl) : Prop := a ≤ b

abbrev Regel := Zahl → Zahl → Zahl
def Additionsregel : Regel := fun A B => A + B

/- ===== 2. Regelbündel für U-B-U, Erhaltung und Ordnung auf einer Regel F ===== -/

structure GroUBUErhaltungsRegel (F : Regel) : Prop where
  anfang_rechts : ∀ a, F a Anfang = a
  anfang_links : ∀ b, F Anfang b = b
  symmetrie : ∀ a b, F a b = F b a
  gruppierung : ∀ a b c, F (F a b) c = F a (F b c)
  ordnungstreue : ∀ a a' b b', Ordnung a a' → Ordnung b b' → Ordnung (F a b) (F a' b')
  streng_monoton_rechts : ∀ a b c, b < c → F a b < F a c
  unterschiedserhaltung : ∀ a b c, Unterschied b c → Unterschied (F a b) (F a c)

-- Jede Regel mit diesen Eigenschaften wählt über jeder endlichen Kandidatenliste
-- genau dieselben Minimierer wie die normale Addition (Anschluss an MinimumExistiert).
theorem GroMinimalprinzipTreue (F : Regel) (hF : GroUBUErhaltungsRegel F)
    (a : Zahl) (kandidaten : List Zahl) (m : Zahl) :
    (∀ x ∈ kandidaten, F a m ≤ F a x) ↔
    (∀ x ∈ kandidaten, Additionsregel a m ≤ Additionsregel a x) := by
  constructor
  · intro hmin x hx
    have hle : F a m ≤ F a x := hmin x hx
    have hmx : m ≤ x := by
      by_cases h : m ≤ x
      · exact h
      · have hgt : x < m := Nat.lt_of_not_le h
        have hlt : F a x < F a m := hF.streng_monoton_rechts a x m hgt
        exact False.elim (Nat.not_le_of_gt hlt hle)
    exact Nat.add_le_add_left hmx a
  · intro hmin x hx
    have hadd : a + m ≤ a + x := hmin x hx
    have hmx : m ≤ x := Nat.le_of_add_le_add_left hadd
    exact hF.ordnungstreue a a m x (Nat.le_refl a) hmx

/- ===== 3. Die Gegenmodell-Familie F_k(a, b) = a + b + k * a * b ===== -/

def GroGegenmodellFamilie (k : Zahl) : Regel :=
  fun a b => a + b + k * a * b

-- Konkretes Leitbeispiel k = 1: F_1(a, b) = a + b + a * b = (a + 1) * (b + 1) - 1.
def GroGegenmodellEins : Regel := GroGegenmodellFamilie 1

private theorem mul_triple_comm (k a b : Nat) : k * a * b = k * b * a := by
  rw [Nat.mul_assoc, Nat.mul_comm a b, ← Nat.mul_assoc]

private theorem familie_gruppierung (k a b c : Nat) :
    (a + b + k * a * b) + c + k * (a + b + k * a * b) * c =
    a + (b + c + k * b * c) + k * a * (b + c + k * b * c) := by
  have hL1 : k * (a + b + k * a * b) * c =
      k * a * c + k * b * c + k * (k * a * b) * c := by
    rw [Nat.mul_add, Nat.mul_add, Nat.add_mul, Nat.add_mul]
  have hR1 : k * a * (b + c + k * b * c) =
      k * a * b + k * a * c + k * a * (k * b * c) := by
    rw [Nat.mul_add, Nat.mul_add]
  have hK : k * (k * a * b) * c = k * a * (k * b * c) := by
    calc
      k * (k * a * b) * c
          = k * (k * (a * b)) * c := by rw [Nat.mul_assoc k a b]
      _   = (k * k) * (a * b) * c := by rw [← Nat.mul_assoc k k (a * b)]
      _   = (k * k) * ((a * b) * c) := by rw [Nat.mul_assoc (k * k) (a * b) c]
      _   = (k * k) * (a * (b * c)) := by rw [Nat.mul_assoc a b c]
      _   = (k * k * a) * (b * c) := by rw [← Nat.mul_assoc (k * k) a (b * c)]
      _   = (k * (k * a)) * (b * c) := by rw [Nat.mul_assoc k k a]
      _   = (k * (a * k)) * (b * c) := by rw [Nat.mul_comm k a]
      _   = ((k * a) * k) * (b * c) := by rw [← Nat.mul_assoc k a k]
      _   = (k * a) * (k * (b * c)) := by rw [Nat.mul_assoc (k * a) k (b * c)]
      _   = k * a * (k * b * c) := by rw [← Nat.mul_assoc k b c]
  rw [hL1, hR1, hK]
  omega

theorem GroFamilieErfuelltAlleRegeln (k : Zahl) :
    GroUBUErhaltungsRegel (GroGegenmodellFamilie k) := by
  refine
    { anfang_rechts := ?_
      anfang_links := ?_
      symmetrie := ?_
      gruppierung := ?_
      ordnungstreue := ?_
      streng_monoton_rechts := ?_
      unterschiedserhaltung := ?_ }
  · intro a
    simp [GroGegenmodellFamilie, Anfang]
  · intro b
    simp [GroGegenmodellFamilie, Anfang]
  · intro a b
    dsimp [GroGegenmodellFamilie]
    rw [Nat.add_comm a b, mul_triple_comm k a b]
  · intro a b c
    exact familie_gruppierung k a b c
  · intro a a' b b' ha hb
    dsimp [GroGegenmodellFamilie, Ordnung] at *
    have hab : a + b ≤ a' + b' := Nat.add_le_add ha hb
    have hka : k * a ≤ k * a' := Nat.mul_le_mul_left k ha
    have hkab : k * a * b ≤ k * a' * b' := Nat.mul_le_mul hka hb
    exact Nat.add_le_add hab hkab
  · intro a b c hbc
    dsimp [GroGegenmodellFamilie]
    have hab : a + b < a + c := Nat.add_lt_add_left hbc a
    have hkab : k * a * b ≤ k * a * c := Nat.mul_le_mul_left (k * a) (Nat.le_of_lt hbc)
    exact Nat.add_lt_add_of_lt_of_le hab hkab
  · intro a b c hne
    dsimp [Unterschied] at *
    cases Nat.lt_or_gt_of_ne hne with
    | inl hlt =>
      have hab : a + b < a + c := Nat.add_lt_add_left hlt a
      have hkab : k * a * b ≤ k * a * c := Nat.mul_le_mul_left (k * a) (Nat.le_of_lt hlt)
      exact Nat.ne_of_lt (Nat.add_lt_add_of_lt_of_le hab hkab)
    | inr hgt =>
      have hab : a + c < a + b := Nat.add_lt_add_left hgt a
      have hkab : k * a * c ≤ k * a * b := Nat.mul_le_mul_left (k * a) (Nat.le_of_lt hgt)
      exact Nat.ne_of_gt (Nat.add_lt_add_of_lt_of_le hab hkab)

theorem GroGegenmodellNichtAddition (k : Zahl) (hk : 0 < k) :
    GroGegenmodellFamilie k 1 1 ≠ Additionsregel 1 1 := by
  dsimp [GroGegenmodellFamilie, Additionsregel]
  have h1 : 1 + 1 + k * 1 * 1 = 2 + k := by simp
  rw [h1]
  have hgt : 2 < 2 + k := Nat.lt_add_of_pos_right hk
  exact Nat.ne_of_gt hgt

theorem GroGegenmodellEinsKonkret :
    GroUBUErhaltungsRegel GroGegenmodellEins ∧
    GroGegenmodellEins 1 1 = 3 ∧
    Additionsregel 1 1 = 2 := by
  refine ⟨GroFamilieErfuelltAlleRegeln 1, ?_, ?_⟩
  · decide
  · decide

theorem GroFamiliePaarweiseVerschieden (k1 k2 : Zahl) (h : k1 ≠ k2) :
    GroGegenmodellFamilie k1 1 1 ≠ GroGegenmodellFamilie k2 1 1 := by
  dsimp [GroGegenmodellFamilie]
  have h1 : 1 + 1 + k1 * 1 * 1 = 2 + k1 := by simp
  have h2 : 1 + 1 + k2 * 1 * 1 = 2 + k2 := by simp
  rw [h1, h2]
  intro heq
  exact h (Nat.add_left_cancel heq)

theorem GroGegenmodellGleicheMinimierer (k a : Zahl) (kandidaten : List Zahl) (m : Zahl) :
    (∀ x ∈ kandidaten, GroGegenmodellFamilie k a m ≤ GroGegenmodellFamilie k a x) ↔
    (∀ x ∈ kandidaten, Additionsregel a m ≤ Additionsregel a x) :=
  GroMinimalprinzipTreue (GroGegenmodellFamilie k) (GroFamilieErfuelltAlleRegeln k) a kandidaten m

/- ===== 4. Der fehlende Baustein und der Eindeutigkeitssatz ===== -/

-- Fehlender Baustein: Eins dazutun muss genau dem Einerschritt (Nachfolger) entsprechen.
def GroEinerschrittKopplung (F : Regel) : Prop :=
  ∀ a, F a 1 = Nachfolger a

-- Eindeutigkeitssatz: Anfang-Erhaltung rechts + Assoziativität + Einerschritt-Kopplung
-- erzwingen die normale Addition für alle a und b.
theorem GroAdditionEindeutig (F : Regel)
    (h0 : ∀ a, F a Anfang = a)
    (hass : ∀ a b c, F (F a b) c = F a (F b c))
    (h1 : GroEinerschrittKopplung F) :
    ∀ a b, F a b = Additionsregel a b := by
  intro a b
  induction b with
  | zero =>
    have hz : F a Anfang = a := h0 a
    simpa [Anfang, Additionsregel] using hz
  | succ n ih =>
    have hn : Nachfolger n = F n 1 := (h1 n).symm
    calc
      F a (Nat.succ n)
          = F a (Nachfolger n) := rfl
      _   = F a (F n 1) := by rw [hn]
      _   = F (F a n) 1 := (hass a n 1).symm
      _   = Nachfolger (F a n) := h1 (F a n)
      _   = Nachfolger (Additionsregel a n) := by rw [ih]
      _   = Additionsregel a (Nat.succ n) := rfl

-- Verbindung mit dem gesamten Regelbündel:
theorem GroUBUMitEinerschrittIstAddition (F : Regel)
    (h : GroUBUErhaltungsRegel F)
    (h1 : GroEinerschrittKopplung F) :
    ∀ a b, F a b = Additionsregel a b :=
  GroAdditionEindeutig F h.anfang_rechts h.gruppierung h1

-- Scharfe Trennung in der Gegenmodell-Familie:
-- Einerschritt-Kopplung gilt genau für k = 0 (die normale Addition).
theorem GroFamilieEinerschrittGenauDannWennNull (k : Zahl) :
    GroEinerschrittKopplung (GroGegenmodellFamilie k) ↔ k = 0 := by
  constructor
  · intro h
    have h11 : GroGegenmodellFamilie k 1 1 = Nachfolger 1 := h 1
    dsimp [GroGegenmodellFamilie, Nachfolger] at h11
    have hsimp : 1 + 1 + k * 1 * 1 = 2 + k := by simp
    rw [hsimp] at h11
    have h2 : 2 + k = 2 + 0 := h11
    exact Nat.add_left_cancel h2
  · intro hk a
    subst hk
    dsimp [GroGegenmodellFamilie, Nachfolger]
    simp

theorem GroGegenmodellEinsVerletztEinerschritt :
    ¬ GroEinerschrittKopplung GroGegenmodellEins := by
  intro h
  have h0 : (1 : Zahl) = 0 := (GroFamilieEinerschrittGenauDannWennNull 1).mp h
  exact Nat.succ_ne_zero 0 h0

#print axioms GroMinimalprinzipTreue
#print axioms GroFamilieErfuelltAlleRegeln
#print axioms GroGegenmodellNichtAddition
#print axioms GroGegenmodellEinsKonkret
#print axioms GroFamiliePaarweiseVerschieden
#print axioms GroGegenmodellGleicheMinimierer
#print axioms GroAdditionEindeutig
#print axioms GroUBUMitEinerschrittIstAddition
#print axioms GroFamilieEinerschrittGenauDannWennNull
#print axioms GroGegenmodellEinsVerletztEinerschritt

end GroR01Gegenmodell
