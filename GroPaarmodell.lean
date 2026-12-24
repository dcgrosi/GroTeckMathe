/- GroTeck — GroPaarmodell: das korrigierte Paar-Modell (Korrektur vom 22.12.2026)
   Anwendung auf die Millenniumsrätsel als Prüfsatz-Einheit.

   Herkunft [B]: Dennis C. Großer (GroTeck). Die Ursprungsidee ist die Paar-Kette
   (2,3) → (3,5) → (5,8) → …, jede Zahl auf 1 bis 9 reduziert (0 heißt 9).
   Der ältere Satz „schattenweg“ (spiegel ∘ vor ∘ spiegel = schatten ∘ rueck
   für alle Paare) wurde am 22.12.2026 von decide widerlegt (Gegenbeispiel).
   Diese Einheit enthält die korrigierten, wahren Sätze — das falsche Modell
   steht hier nicht drin.

   Modell ohne Mathlib: ein Paar (a, b) aus Ziffern 0..8 wird als Zahl
   n = 9*a + b codiert; die 81 Paare sind genau die Zahlen n < 81.
   Die 0 in einer Ziffer heißt im Alltag die 9.

   Grenze, ehrlich gesagt: Das ist ein Prüfmodell der Kette selbst.
   Es beweist keine Lösung eines Millenniumsrätsels. Es zeigt, welche Wege
   im Paar-Raum stimmen und wo die Spiegelung bricht.

   Kompiliert mit Lean 4.37.1, nur Kern, keine Zusatzpakete. -/

set_option maxRecDepth 10000

namespace GroPaarmodell

-- Ein Paar (a, b) ist die Zahl 9*a + b; Ziffer 0 heißt im Alltag 9.
def paar (a b : Nat) : Nat := 9 * a + b

-- T: der Kettenschritt (a, b) ↦ (b, a + b), jede Ziffer auf 0..8 gehalten.
def T (n : Nat) : Nat := (n % 9) * 9 + ((n / 9 + n % 9) % 9)

-- R: der Rückweg, die Umkehrung von T (a, b) ↦ (b − a, a).
def R (n : Nat) : Nat := ((n % 9 + 9 - n / 9) % 9) * 9 + (n / 9)

-- S: die Spiegelung (Vertauschung beider Ziffern).
def S (n : Nat) : Nat := (n % 9) * 9 + (n / 9)

-- 24 Schritte von Hand gelegt (die Schreibweise f^[24] gehört zu Mathlib).
def kette : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => T (kette k n)

def alle : List Nat := List.range 81

-- Hinweg und Rückweg heben sich auf: T ∘ R = R ∘ T = Ursprung (alle 81 Paare).
theorem groHinRueckHin : (alle.all fun n => T (R n) == n) = true := by decide

theorem groRueckHinRueck : (alle.all fun n => R (T n) == n) = true := by decide

-- Die Spiegelung kehrt sich selbst um: S ∘ S = Ursprung (alle 81 Paare).
theorem groSpiegelDoppelt : (alle.all fun n => S (S n) == n) = true := by decide

-- Der Kettenschritt hat Periode 24 auf allen 81 Paaren.
theorem groPeriode24 : (alle.all fun n => kette 24 n == n) = true := by decide

-- Das Anfangspaar (2,3) geht den ersten Schritt zur (3,5).
theorem groErsterSchritt : T (paar 2 3) = paar 3 5 := rfl

-- Fixpunkt-Zahlen: 1 Paar bleibt nach einem Schritt, 9 nach acht, alle 81 nach 24.
theorem groFixpunkte1 : (alle.filter (fun n => T n == n)).length = 1 := by decide

theorem groFixpunkte8 : (alle.filter (fun n => kette 8 n == n)).length = 9 := by decide

theorem groFixpunkte24 : (alle.filter (fun n => kette 24 n == n)).length = 81 := by decide

-- Spiegelgrenze (die korrigierte Stelle): am Anfangspaar kehrt die Spiegelung
-- den Kettenschritt NICHT um. Genau hier war der alte Satz falsch.
theorem groSpiegelgrenze : S (T (S (paar 2 3))) ≠ R (S (paar 2 3)) := by decide

-- Ziffern-Modell: Spiegelung s(x) = 11 − x und Kettenschritt t(x) = x + 6
-- (jeweils auf 0..8; 0 heißt 9). Hier gilt die Spiegelregel wirklich.
def s (x : Nat) : Nat := (11 - x) % 9
def t (x : Nat) : Nat := (x + 6) % 9
def tInv (x : Nat) : Nat := (x + 3) % 9

theorem groSpiegelRegelZiffern : (List.range 9).all (fun x => s (t (s x)) == tInv x) = true := by decide

theorem groSpiegelRuecklauf : (List.range 9).all (fun x => t (tInv x) == x) = true := by decide

end GroPaarmodell
