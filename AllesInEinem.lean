/- ===== GroTeck: alle Prüfungen in einem Stück =====
   Diese Datei vereint die neun Prüfeinheiten des Repositories in einer
   einzigen Lean-Datei. Der Inhalt jeder Einheit ist unverändert; nur
   der Namensraum ist je Einheit gesetzt, damit sich gleiche Namen
   (z. B. fib, schatten, raum) nicht in die Quere kommen.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

/- ================= Einheit: Collatz ================= -/

namespace Collatz

/- ===== Die Collatz-Kette: die Probe =====
   Die Kette, die ihren Schritt vom Unterschied nimmt:
   gerade (kein Unterschied) -> nimm die Hälfte,
   ungerade (Unterschied) -> verdreifache und gib eins dazu.
   Die Vermutung: jede Kette kehrt zur 1 zurück. Offen seit den 1930ern.
   Hier steht NICHT der Beweis (den gibt es nicht) - hier steht die Probe:
   die ersten acht Startwerte, maschinell geprüft, plus der Weg des
   Anfangspaares 2, 3 der Hauptkette. -/

def schritt (n : Nat) : Nat := if n % 2 = 0 then n / 2 else 3 * n + 1

def kette : Nat → Nat → List Nat
  | 0, _ => []
  | t + 1, n => if n = 0 then [] else if n = 1 then [1] else n :: kette t (schritt n)

-- Die Probe: die ersten acht Startwerte kehren alle zur 1 zurück
theorem GroProbeEinsBisAcht :
    (List.range 8).map (fun i => (kette 60 (i + 1)).getLast!) = [1, 1, 1, 1, 1, 1, 1, 1] := by
  decide

-- Der Anfangspaar-Weg: 2 geht direkt zum Anfang
theorem GroKetteVonZwei : kette 20 2 = [2, 1] := by decide

-- 3 geht über die 10 und die Kugel 5 zum Anfang
theorem GroKetteVonDrei : kette 20 3 = [3, 10, 5, 16, 8, 4, 2, 1] := by decide

#print axioms GroProbeEinsBisAcht
#print axioms GroKetteVonZwei
#print axioms GroKetteVonDrei

end Collatz

/- ================= Einheit: GoldenerBlitz ================= -/

namespace GoldenerBlitz

/- GroTeck Goldener Blitz: das Blitz-Prinzip als Mathematik.
   Fünfte Forschungseinheit nach Dennis' Luna-Berichten vom 17.12.2026:
   Der Blitz lernt über seinen Speicher. Vor dem ersten Durchgang kostet
   der Weg Aufwand 1, nach der Bestätigung 0, und er bleibt dabei -
   wiederholtes Training bringt keinen weiteren Fortschritt.
   Ein künstlicher Widerspruch sperrt den direkten Weg, der Umweg kostet 2
   und bleibt begehbar. Dies ist das Prinzip als Beweis, nicht die
   Werkstatt-Software.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

-- Zustand des Blitzes: false = offen, true = bestätigt
def Zustand : Type := Bool

-- Aufwand: bestätigt kostet 0, offen kostet 1
def aufwand : Zustand → Nat
  | true => 0
  | false => 1

-- Ein Durchgang durch den Weg bestätigt ihn
def bestaetige (_z : Zustand) : Zustand := true

-- n Durchläufe hintereinander
def wiederhole : Nat → Zustand → Zustand
  | 0, z => z
  | n + 1, z => bestaetige (wiederhole n z)

-- Warten ohne Durchgang
def wartet (_n : Nat) (z : Zustand) : Zustand := z

-- Der direkte Weg, mit Widerspruch als Sperre
def direkt : Bool → Zustand → Option Nat
  | true, _z => none
  | false, z => some (aufwand z)

-- Der Umweg über die offene Nebenstelle
def umweg (_z : Zustand) : Option Nat := some 2

-- START: ohne Kenntnis kostet der Weg 1
theorem GroBlitzStartetOffen : aufwand false = 1 := rfl

-- DER ERSTE DURCHGANG: danach kostet der Weg 0
theorem GroErsterWegMachtKostenlos (z : Zustand) : aufwand (bestaetige z) = 0 := rfl

-- SPEICHER-SATZ: einmal bestätigt, bleibt bestätigt - egal wie oft der Blitz läuft
theorem GroBestaetigtBleibt (n : Nat) (z : Zustand) :
    wiederhole n (bestaetige z) = bestaetige z := by
  induction n with
  | zero => rfl
  | succ _n _ih => simp only [wiederhole, bestaetige]; rfl

theorem GroSpeicher (n : Nat) (z : Zustand) :
    aufwand (wiederhole n (bestaetige z)) = 0 := by
  rw [GroBestaetigtBleibt]
  rfl

-- KEIN LERNEN IM LEERGANG: warten ändert den Aufwand nicht
theorem GroOhneWegKeinLernen (n : Nat) (z : Zustand) : aufwand (wartet n z) = aufwand z := rfl

-- WIDERSPRUCH SPERRT: bei Blockade gibt es keinen direkten Weg
theorem GroWiderspruchSperrt (z : Zustand) : direkt true z = none := rfl

-- UMWEG: er kostet 2, mehr als der Weg in jedem Zustand
theorem GroUmwegBleibtTeurer (z : Zustand) : (2 : Nat) > aufwand z := by
  cases z <;> decide

-- UND DOCH OFFEN: der Umweg bleibt begehbar, wenn der direkte Weg gesperrt ist
theorem GroUmwegErsatz (z : Zustand) : direkt true z = none ∧ umweg z = some 2 := by
  exact ⟨rfl, rfl⟩

#print axioms GroBlitzStartetOffen
#print axioms GroErsterWegMachtKostenlos
#print axioms GroBestaetigtBleibt
#print axioms GroSpeicher
#print axioms GroOhneWegKeinLernen
#print axioms GroWiderspruchSperrt
#print axioms GroUmwegBleibtTeurer
#print axioms GroUmwegErsatz

end GoldenerBlitz

/- ================= Einheit: Kugel ================= -/

namespace Kugel

/- GroTeck Kugel-Sätze zu S(x) = 10 − x, Raum 1 bis 9.
   Zweite Forschungseinheit: die Kugel liegt auf der 5, der Mitte.
   Alle Sätze sind bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 9

def S (x : Nat) : Nat := 10 - x

def kugel : Nat := 5

-- Die Kugel liegt auf der Mitte
theorem GroKugelLiegtAufDerMitte : kugel = 5 := rfl

-- Spiegelt man die Kugel, bleibt sie liegen
theorem GroKugelRuht : S kugel = kugel := by
  unfold kugel S
  omega

-- Nur die Kugel bleibt liegen, jede andere Zahl wandert
theorem GroKugelEinzigeRuhestelle (x : Nat) (_h : raum x) (h : S x = x) :
    x = kugel := by
  unfold raum kugel S at *
  omega

-- Links der Kugel: der Abstand zur Kugel bleibt, die Seite wechselt
theorem GroWeiteLinks (x : Nat) (_h : raum x) (h : x ≤ kugel) :
    kugel - x = S x - kugel := by
  unfold raum kugel S at *
  omega

-- Rechts der Kugel: ebenso, der Abstand bleibt, die Seite wechselt
theorem GroWeiteRechts (x : Nat) (_h : raum x) (h : kugel ≤ x) :
    x - kugel = kugel - S x := by
  unfold raum kugel S at *
  omega

-- Jeder Weg von einer Zahl zu ihrer Spiegelung führt über die Kugel
theorem GroUeberDieKugel (x : Nat) (_h : raum x) :
    (x ≤ kugel ∧ kugel ≤ S x) ∨ (S x ≤ kugel ∧ kugel ≤ x) := by
  unfold raum kugel S at *
  omega

-- Die Kugel liegt genau in der Mitte: Zahl und Spiegelbild teilen sich die Strecke
theorem GroKugelInDerMitte (x : Nat) (_h : raum x) : S x + x = 2 * kugel := by
  unfold raum kugel S at *
  omega

-- Ankunft: wer nach der Spiegelung noch dort liegt, wo er war, ist die Kugel
theorem GroAnkunft (x : Nat) (h : raum x) : S x = x ↔ x = kugel := by
  unfold raum kugel S at *
  omega

#print axioms GroKugelLiegtAufDerMitte
#print axioms GroKugelRuht
#print axioms GroKugelEinzigeRuhestelle
#print axioms GroWeiteLinks
#print axioms GroWeiteRechts
#print axioms GroUeberDieKugel
#print axioms GroKugelInDerMitte
#print axioms GroAnkunft

end Kugel

/- ================= Einheit: Luopan ================= -/

namespace Luopan

/- GroTeck Luopan: die Arbeitsoberfläche als Mathematik.
   Sechste Forschungseinheit nach Dennis' Luopan-Oberfläche (15.12.2026):
   Ein Ort ist ein Weg von der Wurzel. Rückweg offen. So wenig wie nötig.
   Wurzel bleibt gleich. Die Rückreise der Verbindung ist die umgekehrte
   Verbindung. Jeder Weg teilt sich in angekommenen Teil und Restweg.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

-- Ein Weg: die Schritte von der Wurzel aus (z. B. [Dennis, GroTeck, Arbeit])
abbrev weg : Type := List Nat

-- Die Wurzel: der leere Weg, kein Schritt nötig
def wurzel : weg := []

-- Der Rückweg: dieselben Schritte rückwärts
def rueckweg (p : weg) : weg := p.reverse

-- Die Verbindung von Ort A nach Ort B: hin zu A, dann B rückwärts aufgesammelt
def verbinde (a b : weg) : weg := a ++ b.reverse

-- Ein Zwischenhalt: die ersten k Schritte des Wegs
def halt (k : Nat) (p : weg) : weg := p.take k

-- WURZEL BLEIBT: am Anfang ist der Rückweg der leere Weg
theorem GroWurzelBleibt : rueckweg wurzel = wurzel := rfl

-- RÜCKWEG OFFEN: jeder Ort hat seinen Rückweg, und zweimal rückwärts ist man wieder da
theorem GroRueckwegDesRueckwegs (p : weg) : rueckweg (rueckweg p) = p := by
  simp [rueckweg]

-- SO WENIG WIE NÖTIG: der Rückweg kostet keinen Schritt mehr als der Hinweg
theorem GroGleicheLaenge (p : weg) : (rueckweg p).length = p.length := by
  simp [rueckweg]

-- VERBINDUNG: die Rückreise der Verbindung ist die umgekehrte Verbindung
theorem GroRueckwegVerbindung (a b : weg) : rueckweg (verbinde a b) = verbinde b a := by
  simp [rueckweg, verbinde]

-- GESCHLOSSENER WEG: wer zu sich selbst verbindet, läuft einen geschlossenen Rundweg -
-- sein Rückweg kommt bei sich selbst wieder an
theorem GroRundweg (p : weg) : rueckweg (verbinde p p) = verbinde p p := by
  simp [rueckweg, verbinde]

-- ZWISCHENHALT: jeder Weg teilt sich an jeder Stelle in angekommenen Teil und Restweg
-- und fügt sich dahinter wieder zu einem Ganzen
theorem GroTeilungGanz (k : Nat) (p : weg) : halt k p ++ p.drop k = p := by
  simp [halt]

-- ZWISCHENHALT IST ORT: auch der Teilweg ist ein vollwertiger Ort mit eigenem Rückweg
theorem GroHaltIstWeg (k : Nat) (p : weg) : rueckweg (halt k p) = (halt k p).reverse := rfl

#print axioms GroWurzelBleibt
#print axioms GroRueckwegDesRueckwegs
#print axioms GroGleicheLaenge
#print axioms GroRueckwegVerbindung
#print axioms GroRundweg
#print axioms GroTeilungGanz

end Luopan

/- ================= Einheit: Positionen ================= -/

namespace Positionen

/- ===== Die Positionen der Schattenketten =====
   Achte Forschungseinheit, nach der Notiz vom 13.12.2026
   (Millennium/Schattenketten-Positionsformel.md).

   Die Kette ist 2, 3, 5, 8, ... mit a(n+2) = a(n+1) + a(n), also a(n) = fib (n+2).
   Der linke Schatten ist L(n) = a(n) - 1. Der linke Schatten wird zerlegt in
   verschiedene, nicht benachbarte Bausteine der Liste 1, 2, 3, 5, 8, ...,
   jeweils der groesste zuerst. Es sei k ihre Anzahl und b der kleinste Baustein.
   Dann gilt: b = 1 ergibt n = 2k - 1, und b = 2 ergibt n = 2k.
   Nach 24 Schritten sind es genau zwoelf Bausteine mehr (Umlauf-Takt). -/

-- Die schnelle Kette (wie in Ringpruefung.lean)
def fibIt : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | k + 1, a, b => fibIt k b (a + b)

def fib (k : Nat) : Nat := fibIt k 0 1

theorem GroSchritt (k a b : Nat) : fibIt (k + 1) a b = fibIt k b (a + b) := rfl

theorem GroKette (k : Nat) : ∀ a b : Nat, fibIt (k + 2) a b = fibIt (k + 1) a b + fibIt k a b := by
  induction k with
  | zero =>
    intro a b
    simp only [fibIt, Nat.add_comm]
  | succ k ih =>
    intro a b
    have st1 : fibIt (k + 1 + 2) a b = fibIt (k + 2) b (a + b) := rfl
    rw [st1, ih b (a + b), GroSchritt (k + 1) a b, GroSchritt k a b]

theorem GroDreier (n : Nat) : fib (n + 2) = fib (n + 1) + fib n := GroKette n 0 1

theorem GroKettePositiv (n : Nat) (h : 0 < n) : 0 < fib n := by
  induction n with
  | zero => omega
  | succ m ih =>
    cases m with
    | zero => decide
    | succ p =>
      have e : fib (p + 1 + 1) = fib (p + 1) + fib p := GroDreier p
      have h1 : 0 < fib (p + 1) := ih (by omega)
      omega

-- Die Kette wächst ab Platz 2 streng
theorem GroKetteWaechst (m : Nat) (h : 2 ≤ m) : fib m < fib (m + 1) := by
  induction m with
  | zero => omega
  | succ m _ =>
    have e : fib (m + 1 + 1) = fib (m + 1) + fib m := GroDreier m
    have h1 : 1 ≤ fib m := GroKettePositiv m (by omega)
    omega

theorem GroKetteWeniger : ∀ a b : Nat, 2 ≤ a → a < b → fib a < fib b := by
  intro a b
  induction b with
  | zero => intro _ hb; omega
  | succ b ih =>
    intro ha hab
    rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hab) with hlt | heq
    · exact Nat.lt_trans (ih ha hlt) (GroKetteWaechst b (by omega))
    · subst heq; exact GroKetteWaechst a ha

-- Dieselbe Größe hat nur einen Platz: die Position ist eindeutig aus dem Hauptwert
theorem GroKetteEindeutig (a b : Nat) (ha : 2 ≤ a) (hb : 2 ≤ b) (h : fib a = fib b) : a = b := by
  rcases Nat.lt_trichotomy a b with hlt | heq | hgt
  · exact absurd h (Nat.ne_of_lt (GroKetteWeniger a b ha hlt))
  · exact heq
  · exact absurd h (Nat.ne_of_gt (GroKetteWeniger b a hb hgt))

/- ===== Die Bausteine =====
   stuecke m ist die Zerlegung von fib m - 1 (m ≥ 3), groesster Baustein zuerst:
   die Bausteine sind fib (m-1), fib (m-3), ... bis 1 (ungerades m) oder 2 (gerades m).
   Der Schritt um zwei haengt genau einen Baustein vor die vorhandene Zerlegung. -/

def stuecke : Nat → List Nat
  | 0 => []
  | 1 => []
  | 2 => []
  | 3 => [1]
  | 4 => [2]
  | m + 5 => fib (m + 4) :: stuecke (m + 3)

-- Die ungerade Zeile: Position 2k+1, linker Schatten fib (2k+3) - 1
theorem GroSummeUngerade (k : Nat) : (stuecke (2 * k + 3)).sum + 1 = fib (2 * k + 3) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    have e : fib (2 * k + 5) = fib (2 * k + 4) + fib (2 * k + 3) := GroDreier (2 * k + 3)
    rw [h, hstep, List.sum_cons]
    omega

theorem GroSummeGerade (k : Nat) : (stuecke (2 * k + 4)).sum + 1 = fib (2 * k + 4) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    have e : fib (2 * k + 6) = fib (2 * k + 5) + fib (2 * k + 4) := GroDreier (2 * k + 4)
    rw [h, hstep, List.sum_cons]
    omega

theorem GroLaengeUngerade (k : Nat) : (stuecke (2 * k + 3)).length = k + 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    rw [h, hstep, List.length_cons, ih]

theorem GroLaengeGerade (k : Nat) : (stuecke (2 * k + 4)).length = k + 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    rw [h, hstep, List.length_cons, ih]

-- Der kleinste Baustein steht am Ende: 1 in der ungeraden Zeile, 2 in der geraden
theorem GroEndeUngerade (k : Nat) : ∃ v : List Nat, stuecke (2 * k + 3) = v ++ [1] := by
  induction k with
  | zero => exact ⟨[], rfl⟩
  | succ k ih =>
    obtain ⟨v, hv⟩ := ih
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    refine ⟨fib (2 * k + 4) :: v, ?_⟩
    rw [h, hstep, hv, List.cons_append]

theorem GroEndeGerade (k : Nat) : ∃ v : List Nat, stuecke (2 * k + 4) = v ++ [2] := by
  induction k with
  | zero => exact ⟨[], rfl⟩
  | succ k ih =>
    obtain ⟨v, hv⟩ := ih
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    refine ⟨fib (2 * k + 5) :: v, ?_⟩
    rw [h, hstep, hv, List.cons_append]

-- Die Bausteine sind Kettenglieder, und in jeder Zeile nur jedes zweite:
-- die ungerade Zeile nimmt die geraden Plätze der Kette, die gerade Zeile die ungeraden.
-- Verschiedene Bausteine und die Nicht-Nachbarschaft folgen daraus.
theorem GroGliederUngerade (k : Nat) : ∀ x ∈ stuecke (2 * k + 3), ∃ i, x = fib (2 * i + 2) ∧ i ≤ k := by
  induction k with
  | zero =>
    intro x hx
    have h3 : stuecke 3 = [1] := rfl
    rw [h3] at hx
    rcases List.mem_cons.mp hx with hx1 | hx'
    · subst hx1
      exact ⟨0, by decide, by omega⟩
    · simp at hx'
  | succ k ih =>
    intro x hx
    have h : 2 * (k + 1) + 3 = 2 * k + 5 := by omega
    have hstep : stuecke (2 * k + 5) = fib (2 * k + 4) :: stuecke (2 * k + 3) := rfl
    rw [h, hstep] at hx
    rcases List.mem_cons.mp hx with rfl | hx'
    · exact ⟨k + 1, rfl, by omega⟩
    · obtain ⟨i, hi, hle⟩ := ih x hx'
      exact ⟨i, hi, Nat.le_trans hle (Nat.le_succ k)⟩

theorem GroGliederGerade (k : Nat) : ∀ x ∈ stuecke (2 * k + 4), ∃ i, x = fib (2 * i + 3) ∧ i ≤ k := by
  induction k with
  | zero =>
    intro x hx
    have h4 : stuecke 4 = [2] := rfl
    rw [h4] at hx
    rcases List.mem_cons.mp hx with hx1 | hx'
    · subst hx1
      exact ⟨0, by decide, by omega⟩
    · simp at hx'
  | succ k ih =>
    intro x hx
    have h : 2 * (k + 1) + 4 = 2 * k + 6 := by omega
    have hstep : stuecke (2 * k + 6) = fib (2 * k + 5) :: stuecke (2 * k + 4) := rfl
    rw [h, hstep] at hx
    rcases List.mem_cons.mp hx with rfl | hx'
    · exact ⟨k + 1, rfl, by omega⟩
    · obtain ⟨i, hi, hle⟩ := ih x hx'
      exact ⟨i, hi, Nat.le_trans hle (Nat.le_succ k)⟩

/- ===== Die Positionsformel =====
   Der linke Schatten des Platzes n zerlegt sich in k Bausteine mit kleinstem
   Baustein b, und umgekehrt liefert (k, b) den Platz zuruck:
   b = 1 ergibt n = 2k - 1, b = 2 ergibt n = 2k. -/

def schatten (n : Nat) : Nat := fib (n + 2) - 1

theorem GroPositionEindeutig (x y : Nat) (hx : 1 ≤ x) (hy : 1 ≤ y)
    (h : schatten x = schatten y) : x = y := by
  unfold schatten at h
  have hpx : 1 ≤ fib (x + 2) := GroKettePositiv _ (by omega)
  have hpy : 1 ≤ fib (y + 2) := GroKettePositiv _ (by omega)
  have h2 : fib (x + 2) = fib (y + 2) := by omega
  have h3 := GroKetteEindeutig (x + 2) (y + 2) (by omega) (by omega) h2
  omega

theorem GroPositionsformelUngerade (k : Nat) :
    schatten (2 * k + 1) = (stuecke (2 * k + 1 + 2)).sum
      ∧ (stuecke (2 * k + 1 + 2)).length = (2 * k + 1 + 1) / 2
      ∧ 2 * k + 1 = 2 * (stuecke (2 * k + 1 + 2)).length - 1 := by
  have h : 2 * k + 1 + 2 = 2 * k + 3 := by omega
  rw [h]
  refine ⟨?_, ?_, ?_⟩
  · unfold schatten
    rw [h]
    have hs := GroSummeUngerade k
    omega
  · rw [GroLaengeUngerade k]; omega
  · rw [GroLaengeUngerade k]; omega

theorem GroPositionsformelGerade (k : Nat) :
    schatten (2 * k + 2) = (stuecke (2 * k + 2 + 2)).sum
      ∧ (stuecke (2 * k + 2 + 2)).length = (2 * k + 2 + 1) / 2
      ∧ 2 * k + 2 = 2 * (stuecke (2 * k + 2 + 2)).length := by
  have h : 2 * k + 2 + 2 = 2 * k + 4 := by omega
  rw [h]
  refine ⟨?_, ?_, ?_⟩
  · unfold schatten
    rw [h]
    have hs := GroSummeGerade k
    omega
  · rw [GroLaengeGerade k]; omega
  · rw [GroLaengeGerade k]; omega

theorem GroPositionsformel (n : Nat) (h : 1 ≤ n) :
    schatten n = (stuecke (n + 2)).sum
      ∧ (stuecke (n + 2)).length = (n + 1) / 2
      ∧ (n % 2 = 1 → n = 2 * (stuecke (n + 2)).length - 1)
      ∧ (n % 2 = 0 → n = 2 * (stuecke (n + 2)).length) := by
  obtain ⟨k, hk⟩ : ∃ k, n = 2 * k + 1 ∨ n = 2 * k + 2 := by
    rcases Nat.mod_two_eq_zero_or_one n with hm | hm
    · exact ⟨n / 2 - 1, Or.inr (by omega)⟩
    · exact ⟨(n - 1) / 2, Or.inl (by omega)⟩
  rcases hk with rfl | rfl
  · have hp := GroPositionsformelUngerade k
    refine ⟨hp.1, hp.2.1, ?_, ?_⟩
    · intro _; exact hp.2.2
    · intro h0; omega
  · have hp := GroPositionsformelGerade k
    refine ⟨hp.1, hp.2.1, ?_, ?_⟩
    · intro h1; omega
    · intro _; exact hp.2.2

-- Der Umlauf-Takt: 24 Schritte weiter sind es genau zwoelf Bausteine mehr
theorem GroUmlauftakt (n : Nat) (h : 1 ≤ n) :
    (stuecke (n + 2 + 24)).length = (stuecke (n + 2)).length + 12 := by
  obtain ⟨k, hk⟩ : ∃ k, n = 2 * k + 1 ∨ n = 2 * k + 2 := by
    rcases Nat.mod_two_eq_zero_or_one n with hm | hm
    · exact ⟨n / 2 - 1, Or.inr (by omega)⟩
    · exact ⟨(n - 1) / 2, Or.inl (by omega)⟩
  rcases hk with rfl | rfl
  · rw [show 2 * k + 1 + 2 + 24 = 2 * (k + 12) + 1 + 2 from by omega,
      GroLaengeUngerade (k + 12), GroLaengeUngerade k]
  · rw [show 2 * k + 2 + 2 + 24 = 2 * (k + 12) + 2 + 2 from by omega,
      GroLaengeGerade (k + 12), GroLaengeGerade k]

/- ===== Die Gegenproben aus der Notiz ===== -/

-- 232 = 144 + 55 + 21 + 8 + 3 + 1: sechs Teile, kleinster Teil 1, also Platz 11
theorem GroProbe232 : stuecke 13 = [144, 55, 21, 8, 3, 1] := by decide

-- 376 = 233 + 89 + 34 + 13 + 5 + 2: sechs Teile, kleinster Teil 2, also Platz 12
theorem GroProbe376 : stuecke 14 = [233, 89, 34, 13, 5, 2] := by decide

-- Die Rundreise: aus jedem Schatten der ersten 24 Plätze kommt der Platz zurück
theorem GroProbeRundreise :
    (List.range 24).map (fun i =>
      if (i + 1) % 2 = 1 then 2 * (stuecke (i + 3)).length - 1
      else 2 * (stuecke (i + 3)).length) =
      (List.range 24).map (fun i => i + 1) := by decide

#print axioms GroDreier
#print axioms GroPositionEindeutig
#print axioms GroPositionsformelUngerade
#print axioms GroPositionsformelGerade
#print axioms GroPositionsformel
#print axioms GroUmlauftakt
#print axioms GroProbeRundreise

end Positionen

/- ================= Einheit: Ringpruefung ================= -/

namespace Ringpruefung

/- GroTeck Ring-Sätze: die Ringprüfung vom 14.12.2026 als Beweis.
   Kein Nachrechnen mehr, sondern maschinelle Prüfung in Lean:
   Ringschluss, vier Paare, Dreh-Tabelle, Spiegelachsen, Schattenprobe,
   und der 24er-Rhythmus der Kette, bewiesen über die Reste bei 9.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

-- Wiederholte Quersumme: Ziffern addieren, bis eine Ziffer übrig bleibt
-- (drei Durchläufe genügen für alle hier vorkommenden Zahlen)
def zsF : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => if n = 0 then 0 else n % 10 + zsF k (n / 10)

def q (n : Nat) : Nat := zsF 40 (zsF 40 (zsF 40 n))

-- Der Ring: Platz i (beginnend bei 0)
def ring : Nat → Nat
  | 0 => 2 | 1 => 3 | 2 => 5 | 3 => 8 | 4 => 4 | 5 => 3 | 6 => 7 | 7 => 1
  | 8 => 8 | 9 => 9 | 10 => 8 | 11 => 8 | 12 => 7 | 13 => 6 | 14 => 4 | 15 => 1
  | 16 => 5 | 17 => 6 | 18 => 2 | 19 => 8 | 20 => 1 | 21 => 9 | 22 => 1 | 23 => 1
  | _ => 0

-- RING-SCHLUSS: an allen 24 Plätzen gilt Q(Vorgänger + Vorvorheriger) = nächster Wert
theorem GroRing24 :
    (List.range 24).all (fun i =>
      ring ((i + 2) % 24) = q (ring i + ring ((i + 1) % 24))) = true := by rfl

-- VIER PAARE: genau (2,2), (3,6), (5,8), (9,9) haben Q(Addition) = Q(Multiplikation)
-- Platz k steht für das Paar (k / 8 + 2, k % 8 + 2); jedes Paar in beiden Reihenfolgen
theorem GroVierPaare :
    (List.range 64).filter (fun k =>
      q (k / 8 + 2 + (k % 8 + 2)) = q ((k / 8 + 2) * (k % 8 + 2))) = [0, 12, 30, 33, 51, 63] := by rfl

-- TREFFER bei Drehung um k Plätze: Anzahl der Plätze mit Q-Übereinstimmung
def treffer (k : Nat) : Nat :=
  ((List.range 24).filter (fun i =>
    q (ring i + ring ((i + k) % 24)) = q (ring i * ring ((i + k) % 24)))).length

-- DREH-TABELLE: alle 24 Drehstellungen stimmen mit der Prüfnote überein
theorem GroDrehTabelle :
    (List.range 24).map treffer =
      [4, 1, 0, 1, 0, 1, 3, 1, 4, 1, 0, 1, 6, 1, 0, 1, 4, 1, 3, 1, 0, 1, 0, 1] := by rfl

-- SPiegel-Achse: Platz +d gegen Platz −d am Pol p; 0 = gleich, 1 = Summe 9, 2 = sonst
def wert (p d : Nat) : Nat :=
  let l := ring ((p + d) % 24)
  let r := ring ((p + 24 - d) % 24)
  if l = r then 0 else if l + r = 9 then 1 else 2

def achse_ok (p : Nat) : Bool :=
  (List.range 11).all (fun d => wert p (d + 1) != 2)

-- ACHSEN: nur die Durchmesser durch die Pole 4 und 10 (Positionen 4/16 und 10/22)
theorem GroAchsen :
    (List.range 12).filter achse_ok = [3, 9] := by rfl

-- Die beiden Achsen haben entgegengesetzte Phase und liegen 90° auseinander
theorem GroAchsenPhase :
    (List.range 11).map (fun d => wert 3 (d + 1)) = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] := by rfl

-- Kettenwert k: A(k) = fib (k+3), B(k) = fib (k+4), Start (2,3)
-- (schrittweise Berechnung, wie das Zählen selbst: von Paar zu Paar)
def fibIt : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | k + 1, a, b => fibIt k b (a + b)

def fib (k : Nat) : Nat := fibIt k 0 1

theorem GroSchritt (k a b : Nat) : fibIt (k + 1) a b = fibIt k b (a + b) := rfl

theorem GroKette (k : Nat) : ∀ a b : Nat, fibIt (k + 2) a b = fibIt (k + 1) a b + fibIt k a b := by
  induction k with
  | zero =>
    intro a b
    simp only [fibIt, Nat.add_comm]
  | succ k ih =>
    intro a b
    have st1 : fibIt (k + 1 + 2) a b = fibIt (k + 2) b (a + b) := rfl
    rw [st1, ih b (a + b), GroSchritt (k + 1) a b, GroSchritt k a b]

-- SCHATTENPROBE: Q(A+1) = Q(B−1) genau bei Schritt 1, 19, 25 und 43
theorem GroSchattenProbe :
    (List.range 49).filter (fun k =>
      q (fib (k + 3) + 1) = q (fib (k + 4) - 1)) = [1, 19, 25, 43] := by rfl

/- ===== Der 24er-Rhythmus: der Beweis über die Reste =====
   Idee: Die Ziffernsumme ändert den Rest bei Division durch 9 nicht,
   und die Reste der Kette wiederholen sich nach 24 Schritten. -/

theorem GroZsFNull (k : Nat) : zsF k 0 = 0 := by cases k <;> simp [zsF]

theorem GroZsFSchritt (k n : Nat) : zsF (k + 1) n = if n = 0 then 0 else n % 10 + zsF k (n / 10) := rfl

-- Zehnfaches ändert den Rest bei 9 nicht (denn 10 ist nur 1 mehr als 9)
theorem GroZehnRest (t r : Nat) : (t % 9 + r) % 9 = (10 * t + r) % 9 := by
  simp [Nat.add_mod, Nat.mul_mod]

-- Die Zerlegung einer Zahl in letzten Schritt und Vorwert
theorem GroNeunZerlegung (n : Nat) : n % 9 = ((n / 10) % 9 + (n % 10) % 9) % 9 := by
  have h1 : n % 9 = (10 * (n / 10) + n % 10) % 9 := by
    congr 1
    omega
  rw [h1]
  simp [Nat.add_mod, Nat.mul_mod]

-- Die Ziffernsumme erhält den Rest bei 9
theorem GroZsRestNeun : ∀ (k n : Nat), n < 10 ^ k → (zsF k n) % 9 = n % 9 := by
  intro k
  induction k with
  | zero =>
    intro n h
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [GroZsFNull]
  | succ k ih =>
    intro n h
    rw [Nat.pow_succ] at h
    have hd : n / 10 < 10 ^ k := by omega
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroZsFNull]
    · rw [GroZsFSchritt, if_neg hn0, Nat.add_mod, ih _ hd, GroNeunZerlegung n]
      simp [Nat.add_comm]

-- Eine einstellige Zahl bleibt sich selbst
theorem GroZsFest (k n : Nat) (_h : 0 < k) (hy : n ≤ 9) : zsF k n = n := by
  cases k with
  | zero => omega
  | succ k =>
    cases n with
    | zero => rw [GroZsFNull]
    | succ m =>
      rw [GroZsFSchritt, if_neg (by omega : ¬(m + 1 = 0))]
      have h1 : (m + 1) % 10 = m + 1 := by omega
      have h2 : (m + 1) / 10 = 0 := by omega
      rw [h1, h2, GroZsFNull]

-- Die Ziffernsumme bleibt unter neun mal der Ziffernzahl
theorem GroZsHoechstens : ∀ (d k n : Nat), n < 10 ^ d → d ≤ k → zsF k n ≤ 9 * d := by
  intro d
  induction d with
  | zero =>
    intro k n h _
    have hn : n = 0 := by simp [Nat.pow_zero] at h; omega
    subst hn
    rw [GroZsFNull]
    omega
  | succ d ih =>
    intro k n h hk
    obtain ⟨m, hm⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    subst hm
    by_cases hn0 : n = 0
    · subst hn0
      rw [GroZsFNull]
      omega
    · rw [GroZsFSchritt, if_neg hn0]
      rw [Nat.pow_succ] at h
      have hd : n / 10 < 10 ^ d := by omega
      have hih := ih m (n / 10) hd (by omega)
      omega

-- Eine echte Zahl hat eine echte Ziffernsumme
theorem GroZsPositiv : ∀ (k n : Nat), 0 < n → n < 10 ^ k → 0 < zsF k n := by
  intro k
  induction k with
  | zero =>
    intro n h _
    omega
  | succ k ih =>
    intro n h1 h2
    rw [Nat.pow_succ] at h2
    by_cases hn0 : n = 0
    · omega
    · rw [GroZsFSchritt, if_neg hn0]
      by_cases hr : n % 10 = 0
      · have ha : 0 < n / 10 := by omega
        have hb := ih (n / 10) (by omega) (by omega)
        omega
      · omega

-- Dreimal Ziffernsumme ist die Einer-Quersumme: sie hängt nur am Rest bei 9
theorem GroNeunerprobe (n : Nat) (hn : 0 < n) (hb : n < 100000000000) :
    q n = (n - 1) % 9 + 1 := by
  unfold q
  have p11 : (10 : Nat) ^ 11 = 100000000000 := rfl
  have p40 : (10 : Nat) ^ 40 = 10000000000000000000000000000000000000000 := rfl
  have e1 : (zsF 40 n) % 9 = n % 9 := GroZsRestNeun 40 n (by omega)
  have b1 : zsF 40 n ≤ 99 := GroZsHoechstens 11 40 n (by omega) (by omega)
  have p1 : 0 < zsF 40 n := GroZsPositiv 40 n hn (by omega)
  have p2 : 0 < zsF 40 (zsF 40 n) := GroZsPositiv 40 _ p1 (by omega)
  have e2 : (zsF 40 (zsF 40 n)) % 9 = (zsF 40 n) % 9 := GroZsRestNeun 40 _ (by omega)
  have b2 : zsF 40 (zsF 40 n) ≤ 18 := by
    have hx : zsF 40 (zsF 40 n) = zsF (39 + 1) (zsF 40 n) := rfl
    rw [hx, GroZsFSchritt, if_neg (by omega : ¬(zsF 40 n = 0))]
    have hklein : zsF 39 ((zsF 40 n) / 10) = (zsF 40 n) / 10 :=
      GroZsFest 39 _ (by omega) (by omega)
    omega
  have e3 : (zsF 40 (zsF 40 (zsF 40 n))) % 9 = (zsF 40 (zsF 40 n)) % 9 :=
    GroZsRestNeun 40 _ (by omega)
  have b3 : zsF 40 (zsF 40 (zsF 40 n)) ≤ 9 := by
    have hx : zsF 40 (zsF 40 (zsF 40 n)) = zsF (39 + 1) (zsF 40 (zsF 40 n)) := rfl
    rw [hx, GroZsFSchritt, if_neg (by omega : ¬(zsF 40 (zsF 40 n) = 0))]
    have hklein : zsF 39 ((zsF 40 (zsF 40 n)) / 10) = (zsF 40 (zsF 40 n)) / 10 :=
      GroZsFest 39 _ (by omega) (by omega)
    omega
  have p3 : 0 < zsF 40 (zsF 40 (zsF 40 n)) :=
    GroZsPositiv 40 _ p2 (by omega)
  omega

-- Die Kette: nächstes Glied ist Summe der beiden vorherigen
theorem GroDreier (n : Nat) : fib (n + 2) = fib (n + 1) + fib n :=
  GroKette n 0 1

-- Die Kette ist nie Null (vom ersten Glied an)
theorem GroKettePositiv (n : Nat) (h : 0 < n) : 0 < fib n := by
  cases n with
  | zero => omega
  | succ m =>
    induction m with
    | zero =>
      show (0 : Nat) < 1
      omega
    | succ k ih =>
      have h2 : fib (k + 1 + 1) = fib (k + 1) + fib k := GroDreier k
      omega

-- Die Kette wächst stetig
theorem GroKetteMonoton (n : Nat) : fib n ≤ fib (n + 1) := by
  induction n with
  | zero => exact Nat.zero_le _
  | succ m ih =>
    have h2 : fib (m + 1 + 1) = fib (m + 1) + fib m := GroDreier m
    omega

theorem GroKetteWachsend (n : Nat) : ∀ m, n ≤ m → fib n ≤ fib m := by
  intro m
  induction m with
  | zero => intro h; exact Nat.le_of_eq (congrArg fib (by omega))
  | succ m ih =>
    intro h
    rcases Nat.eq_or_lt_of_le h with heq | hlt
    · exact Nat.le_of_eq (congrArg fib heq)
    · exact Nat.le_trans (ih (by omega)) (GroKetteMonoton m)

-- Die Kette bleibt unter der Hundert-Milliarden (bis Platz 52)
theorem GroKetteGrenze (n : Nat) (h : n ≤ 52) : fib n < 100000000000 := by
  have h52 : fib 52 < 100000000000 := by decide
  exact Nat.lt_of_le_of_lt (GroKetteWachsend n 52 (by omega)) h52

-- DER PISANO-SPRUNG: nach 24 Schritten kehren die Reste bei 9 zurück
theorem GroErhaltungssatz (n : Nat) :
    (fib (n + 24) % 9 = fib n % 9) ∧ (fib (n + 1 + 24) % 9 = fib (n + 1) % 9) := by
  induction n with
  | zero => constructor <;> decide
  | succ n ih =>
    obtain ⟨h1, h2⟩ := ih
    constructor
    · exact h2
    · have e1 : fib (n + 1 + 1 + 24) = fib (n + 1 + 24) + fib (n + 24) :=
        GroDreier (n + 24)
      have e2 : fib (n + 1 + 1) = fib (n + 1) + fib n := GroDreier n
      rw [e1, e2, Nat.add_mod (fib (n + 1 + 24)) (fib (n + 24)) 9,
        Nat.add_mod (fib (n + 1)) (fib n) 9, h2, h1]

theorem GroUnendlich (n : Nat) : fib (n + 24) % 9 = fib n % 9 := (GroErhaltungssatz n).1

-- DER 24ER-RHYTHMUS: 24 Schritte weiter, gleiche Quersummen
theorem GroRhythmus24 :
    (List.range 24).map (fun k => q (fib (k + 27))) =
      (List.range 24).map (fun k => q (fib (k + 3))) := by
  apply List.map_congr_left
  intro k hk
  have hkr : k < 24 := List.mem_range.mp hk
  have h27 : fib (k + 27) = fib (k + 3 + 24) := rfl
  have ha : 0 < fib (k + 3 + 24) := GroKettePositiv _ (by omega)
  have hb : 0 < fib (k + 3) := GroKettePositiv _ (by omega)
  have hp := GroUnendlich (k + 3)
  rw [h27, GroNeunerprobe _ ha (GroKetteGrenze _ (by omega)), GroNeunerprobe _ hb (GroKetteGrenze _ (by omega))]
  omega

#print axioms GroRing24
#print axioms GroVierPaare
#print axioms GroDrehTabelle
#print axioms GroAchsen
#print axioms GroAchsenPhase
#print axioms GroSchattenProbe
#print axioms GroNeunerprobe
#print axioms GroUnendlich
#print axioms GroRhythmus24

end Ringpruefung

/- ================= Einheit: Schattenkugel ================= -/

namespace Schattenkugel

/- GroTeck Schattenkugel-Sätze: die Negative Welt als Spiegelbild der Lichtwelt.
   Vierte Forschungseinheit: zwei Kugeln (+5 und -5), jede Welt spiegelnd in sich,
   und der Naht-Bruch: an der Grenze verlieren wir die Eindeutigkeit.
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def licht (x : Int) : Prop := 1 ≤ x ∧ x ≤ 9

def schatten (x : Int) : Prop := -9 ≤ x ∧ x ≤ -1

-- Lichtspiegelung und Schattenspiegelung
def Slicht (x : Int) : Int := 10 - x

def Sschatten (x : Int) : Int := -10 - x

-- GEGENSTÜCK: die Schattenwelt spiegelt überall das Entgegengesetzte
theorem GroGegenstueck (x : Int) : Sschatten (-x) = -Slicht x := by
  unfold Sschatten Slicht
  omega

-- Beide Kugeln ruhen
theorem GroKugelRuht : Slicht 5 = 5 := rfl

theorem GroSchattenkugelRuht : Sschatten (-5) = -5 := rfl

-- Jede Ruhestelle ist die einzige in ihrer Welt
theorem GroKugelEinzigeRuhestelle (x : Int) (_h : licht x) (h2 : Slicht x = x) :
    x = 5 := by
  unfold licht Slicht at *
  omega

theorem GroSchattenkugelEinzigeRuhestelle (x : Int) (_h : schatten x)
    (h2 : Sschatten x = x) : x = -5 := by
  unfold schatten Sschatten at *
  omega

-- Rückweg in beiden Welten
theorem GroRueckwegLicht (x : Int) (_h : licht x) : Slicht (Slicht x) = x := by
  unfold licht Slicht at *
  omega

theorem GroRueckwegSchatten (x : Int) (_h : schatten x) : Sschatten (Sschatten x) = x := by
  unfold schatten Sschatten at *
  omega

-- Erhaltung: die Summe ist je Welt plus oder minus zehn
theorem GroErhaltungLicht (x : Int) (_h : licht x) : Slicht x + x = 10 := by
  unfold licht Slicht at *
  omega

theorem GroErhaltungSchatten (x : Int) (_h : schatten x) : Sschatten x + x = -10 := by
  unfold schatten Sschatten at *
  omega

-- Kein Übergang: jede Zahl bleibt in ihrer Welt
theorem GroKeinUebergangLicht (x : Int) (h : licht x) : licht (Slicht x) := by
  unfold licht Slicht at *
  omega

theorem GroKeinUebergangSchatten (x : Int) (h : schatten x) : schatten (Sschatten x) := by
  unfold schatten Sschatten at *
  omega

-- NAHT-BRUCH: +10 und -10 spiegeln beide auf die Null
theorem GroNahtBruch : Slicht 10 = 0 ∧ Sschatten (-10) = 0 := by
  exact ⟨rfl, rfl⟩

-- DER BRUCH-SATZ: zwei verschiedene Zahlen, ein gemeinsames Spiegelbild
theorem GroEindeutigkeitBruch : Slicht 10 = Sschatten (-10) ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, by omega⟩

-- DOPPELTÜR: die Null hat zwei widersprüchliche Spiegelpartner
theorem GroNullZweideutig : Slicht 0 = 10 ∧ Sschatten 0 = -10 ∧ (10 : Int) ≠ -10 := by
  exact ⟨rfl, rfl, by omega⟩

#print axioms GroGegenstueck
#print axioms GroKugelRuht
#print axioms GroSchattenkugelRuht
#print axioms GroKugelEinzigeRuhestelle
#print axioms GroSchattenkugelEinzigeRuhestelle
#print axioms GroRueckwegLicht
#print axioms GroRueckwegSchatten
#print axioms GroErhaltungLicht
#print axioms GroErhaltungSchatten
#print axioms GroKeinUebergangLicht
#print axioms GroKeinUebergangSchatten
#print axioms GroNahtBruch
#print axioms GroEindeutigkeitBruch
#print axioms GroNullZweideutig

end Schattenkugel

/- ================= Einheit: Wegsaetze ================= -/

namespace Wegsaetze

/- GroTeck Weg-Sätze zu S(x) = 10 − x, Raum 1 bis 9.
   Die Mitte ist die 5: sie bleibt bei der Spiegelung stehen.
   Vollständige Fassung: alle Sätze sind bewiesen (kein sorry).
   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

def raum (x : Nat) : Prop := 1 ≤ x ∧ x ≤ 9

def S (x : Nat) : Nat := 10 - x

theorem GroGrenzen (x : Nat) (h : raum x) : 1 ≤ S x ∧ S x ≤ 9 := by
  unfold raum S at *
  omega

theorem GroRaumerhaltung (x : Nat) (h : raum x) : raum (S x) := by
  unfold raum S at *
  omega

theorem GroAktiverhaltung (x : Nat) (h : raum x) : S x + x = 10 := by
  unfold raum S at *
  omega

theorem GroRueckweg (x : Nat) (h : raum x) : S (S x) = x := by
  unfold raum S at *
  omega

theorem GroOrdnungsumkehr (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S y ≤ S x := by
  unfold raum S at *
  omega

-- ABSTAND: der Abstand bleibt bei der Spiegelung erhalten
theorem GroAbstand (x y : Nat) (_hx : raum x) (_hy : raum y) (h : x ≤ y) :
    S x - S y = y - x := by
  unfold raum S at *
  omega

-- MITTE: die 5 bleibt stehen, und sie ist die einzige
theorem GroFixpunkt : S 5 = 5 := by
  unfold S
  omega

theorem GroNurFixpunkt (x : Nat) (_h : raum x) (h : S x = x) : x = 5 := by
  unfold S at *
  omega

theorem GroEindeutigkeit (x y : Nat) (hx : raum x) (hy : raum y) (h : S x = S y) :
    x = y := by
  unfold raum S at *
  omega

theorem GroGeschlossenerWeg (x : Nat) (h : raum x) : S (S x) = x := GroRueckweg x h

theorem GroErhaltung (x : Nat) (h : raum x) : S x + x = 10 := GroAktiverhaltung x h

theorem GroRichtungswechsel (x d : Nat) (_hx : raum x) (hd : x + d ≤ 9) :
    S x - S (x + d) = d := by
  unfold raum S at *
  omega

theorem GroSchrittweite (x : Nat) (_hx : raum x) (_hd : x + 1 ≤ 9) :
    S (x + 1) = S x - 1 := by
  unfold raum S at *
  omega

theorem GroPosition (x d : Nat) (_hx : raum x) (hd : x + d ≤ 9) :
    x + d = 10 - S (x + d) := by
  unfold raum S at *
  omega

theorem GroRekonstruktion (x y d e : Nat) (hx : raum x) (hy : raum y)
    (hd : x + d ≤ 9) (he : y + e ≤ 9)
    (h1 : S x = S y) (h2 : S (x + d) = S (y + e)) :
    x = y ∧ d = e := by
  unfold raum S at *
  omega

#print axioms GroGrenzen
#print axioms GroRaumerhaltung
#print axioms GroAktiverhaltung
#print axioms GroRueckweg
#print axioms GroOrdnungsumkehr
#print axioms GroAbstand
#print axioms GroFixpunkt
#print axioms GroNurFixpunkt
#print axioms GroEindeutigkeit
#print axioms GroGeschlossenerWeg
#print axioms GroErhaltung
#print axioms GroRichtungswechsel
#print axioms GroSchrittweite
#print axioms GroPosition
#print axioms GroRekonstruktion

end Wegsaetze

/- ================= Einheit: Zwillinge ================= -/

namespace Zwillinge

/- ===== Die Primzahlzwillinge: die Lücke gehört der 6 =====
   Zwillinge sind Primzahlen mit der Lücke 2: (3,5), (5,7), (11,13), ...
   Die Vermutung, dass es unendlich viele gibt, ist offen (seit 1849).
   Hier steht NICHT der Beweis der Vermutung - hier steht ein bewiesener
   Satz über die Lücke selbst: Bei jedem Zwilling über (3,5) fällt die
   Zahl in der Mitte der Lücke in die 6. Genau die Beobachtung, die die
   Rechenprobe bis 1.000.000 bestätigt (alle 8169 Paare). -/

def prim (n : Nat) : Prop := 2 ≤ n ∧ ∀ d, 2 ≤ d → d < n → n % d ≠ 0

-- Die Lücken-Zahl: bei jedem Zwilling p, p+2 mit p > 3 ist (p+1) durch 6 teilbar
theorem GroZwillingMitteSechs (p : Nat) (hf : 5 ≤ p)
    (hp : prim p) (hp2 : prim (p + 2)) : (p + 1) % 6 = 0 := by
  have hodd : p % 2 = 1 := by
    rcases Nat.mod_two_eq_zero_or_one p with h | h
    · exact absurd h (hp.2 2 (by omega) (by omega))
    · exact h
  have hp3 : p % 3 ≠ 0 := hp.2 3 (by omega) (by omega)
  have hp23 : (p + 2) % 3 ≠ 0 := hp2.2 3 (by omega) (by omega)
  have h2m : (p + 1) % 2 = 0 := by omega
  have h3m : (p + 1) % 3 = 0 := by
    have hq : p % 3 < 3 := Nat.mod_lt p (by omega)
    rcases Nat.lt_or_ge (p % 3) 2 with h | h
    · have h01 : p % 3 = 0 ∨ p % 3 = 1 := by omega
      rcases h01 with h0 | h1
      · exact absurd h0 hp3
      · exfalso
        have hbad : (p + 2) % 3 = 0 := by omega
        exact hp23 hbad
    · have h2r : p % 3 = 2 := by omega
      omega
  have d2 : 2 ∣ p + 1 := Nat.dvd_of_mod_eq_zero h2m
  have d3 : 3 ∣ p + 1 := Nat.dvd_of_mod_eq_zero h3m
  have hcop : Nat.Coprime 2 3 := by decide
  have d6 : 2 * 3 ∣ p + 1 := Nat.Coprime.mul_dvd_of_dvd_of_dvd hcop d2 d3
  have d66 : 6 ∣ p + 1 := d6
  exact Nat.mod_eq_zero_of_dvd d66

-- Die Probe: die Zwillings-Anfänge unter 50
def teilerfrei : Nat → Nat → Bool
  | 0, _ => true
  | 1, _ => true
  | d + 1, n => if n % (d + 1) = 0 then false else teilerfrei d n

def primB (n : Nat) : Bool := if n < 2 then false else teilerfrei (n - 1) n

theorem GroProbeZwillinge50 :
    (List.range 50).filter (fun p => primB p && primB (p + 2)) = [3, 5, 11, 17, 29, 41] := by
  decide

#print axioms GroZwillingMitteSechs
#print axioms GroProbeZwillinge50

end Zwillinge

