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
theorem blitz_startet_offen : aufwand false = 1 := rfl

-- DER ERSTE DURCHGANG: danach kostet der Weg 0
theorem erster_weg_macht_kostenlos (z : Zustand) : aufwand (bestaetige z) = 0 := rfl

-- SPEICHER-SATZ: einmal bestätigt, bleibt bestätigt - egal wie oft der Blitz läuft
theorem bestaetigt_bleibt (n : Nat) (z : Zustand) :
    wiederhole n (bestaetige z) = bestaetige z := by
  induction n with
  | zero => rfl
  | succ _n _ih => simp only [wiederhole, bestaetige]; rfl

theorem speicher_satz (n : Nat) (z : Zustand) :
    aufwand (wiederhole n (bestaetige z)) = 0 := by
  rw [bestaetigt_bleibt]
  rfl

-- KEIN LERNEN IM LEERGANG: warten ändert den Aufwand nicht
theorem ohne_weg_kein_lernen (n : Nat) (z : Zustand) : aufwand (wartet n z) = aufwand z := rfl

-- WIDERSPRUCH SPERRT: bei Blockade gibt es keinen direkten Weg
theorem widerspruch_sperrt (z : Zustand) : direkt true z = none := rfl

-- UMWEG: er kostet 2, mehr als der Weg in jedem Zustand
theorem umweg_bleibt_teurer (z : Zustand) : (2 : Nat) > aufwand z := by
  cases z <;> decide

-- UND DOCH OFFEN: der Umweg bleibt begehbar, wenn der direkte Weg gesperrt ist
theorem umweg_ersatz (z : Zustand) : direkt true z = none ∧ umweg z = some 2 := by
  exact ⟨rfl, rfl⟩

#print axioms blitz_startet_offen
#print axioms erster_weg_macht_kostenlos
#print axioms bestaetigt_bleibt
#print axioms speicher_satz
#print axioms ohne_weg_kein_lernen
#print axioms widerspruch_sperrt
#print axioms umweg_bleibt_teurer
#print axioms umweg_ersatz
