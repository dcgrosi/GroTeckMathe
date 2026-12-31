/-
31.12.2026	GroZwischenketten	Sunny (KI-Unterstützung)	GroTeckMathe	GT-ZWISCHENKETTEN-3112

Zwischenketten: die Paare der reduzierten Kette 2, 3, 5, 8, 4, 3, 7, 1, ...
Dennis, 31.12.2026: „2,3 3,5 5,8 8,4 4,3 usw.“
und „die Kette zwischen eins und vier, vier und sechs, sieben“.

Der Schritt ist (a, b) ↦ (b, D(a + b)).
D ist die wiederholte Quersumme auf 1 bis 9, die 0 gehört zur 9.
Dieselbe Regel steht in GroRingentfaltung.lean und GroRingpruefung.lean.
Hier steht sie als Paarschritt, damit die Zwischenketten als Paare sichtbar sind.

Keine neuen Axiome, kein sorry. Die Originale bleiben unverändert.
-/

import GroKugelbuendel

namespace GroZwischenketten

-- Wiederholte Quersumme, reduziert auf 1 bis 9; die 0 gehört zur 9.
def D (x : Nat) : Nat := (x + 8) % 9 + 1

-- Ein Paar der Kette
abbrev Paar := Nat × Nat

-- Der Schritt: (a, b) ↦ (b, D(a + b))
def schritt (p : Paar) : Paar := (p.2, D (p.1 + p.2))

def lauf : Nat → Paar → Paar
  | 0, p => p
  | n + 1, p => schritt (lauf n p)

def start : Paar := (2, 3)

-- Die 24 Paare des Umlaufs, beginnend bei (2, 3)
def paare : List Paar := (List.range 24).map (fun i => lauf i start)

theorem GroStartpaar : start = (2, 3) := rfl

-- Die von Dennis genannten Schritte
theorem GroSchritt23 : schritt (2, 3) = (3, 5) := by decide
theorem GroSchritt35 : schritt (3, 5) = (5, 8) := by decide
theorem GroSchritt58 : schritt (5, 8) = (8, 4) := by decide
theorem GroSchritt84 : schritt (8, 4) = (4, 3) := by decide

-- 5 + 8 = 13, Quersumme 4. 8 + 4 = 12, Quersumme 3.
theorem GroQuersumme58 : D (5 + 8) = 4 := by decide
theorem GroQuersumme84 : D (8 + 4) = 3 := by decide

-- Der ganze Umlauf als Paare
theorem GroPaare24 :
    paare =
      [(2, 3), (3, 5), (5, 8), (8, 4), (4, 3), (3, 7), (7, 1), (1, 8),
       (8, 9), (9, 8), (8, 8), (8, 7), (7, 6), (6, 4), (4, 1), (1, 5),
       (5, 6), (6, 2), (2, 8), (8, 1), (1, 9), (9, 1), (1, 1), (1, 2)] := by
  decide

-- Nach 24 Schritten ist das Startpaar (2, 3) wieder da, vorher nicht.
theorem GroUmlauf24 : lauf 24 start = start := by decide

theorem GroKeinFruehererUmlauf :
    (List.range 23).all (fun i => lauf (i + 1) start != start) = true := by
  decide

-- Die Kette geht durch die 5: (3, 5) und (5, 8), und später (1, 5) und (5, 6).
theorem GroKetteDurchFuenf :
    lauf 1 start = (3, 5) ∧ lauf 2 start = (5, 8) ∧
    lauf 15 start = (1, 5) ∧ lauf 16 start = (5, 6) := by
  decide

-- Die 5 steht an den Stellen, an denen sie im Ring steht.
theorem GroFuenfImUmlauf :
    (List.range 24).filter (fun i => (lauf i start).1 = 5) = [2, 16] := by
  decide

-- Zweiter Strang, Vier Stränge 10.12.2026: (1, 4) und (6, 7).
-- (6, 7) ist das Schattenpaar von (5, 8): rechter Schatten 5 + 1 = 6, linker Schatten 8 − 1 = 7.
-- Für (1, 4) ist in dieser Notiz keine solche Schattenregel angegeben.
def schattenpaar (p : Paar) : Paar := (p.1 + 1, p.2 - 1)

theorem GroSchattenVonFuenfAcht : schattenpaar (5, 8) = (6, 7) := by decide

theorem GroZweiterStrangSummen :
    (1 + 4 = 5 ∧ 2 + 3 = 5) ∧ (6 + 7 = 13 ∧ 5 + 8 = 13) := by
  decide

-- (1, 4) und (6, 7) sind keine aufeinanderfolgenden Paare des 24er-Umlaufs.
theorem GroZweiterStrangNichtImUmlauf :
    paare.contains (1, 4) = false ∧ paare.contains (6, 7) = false := by
  decide

-- 72 = 3 × 24. Der 72er-Umlauf in GroUniversalRingverbund.lean ist die Bahn modulo 27.
theorem GroDreiMalVierundzwanzig : 3 * 24 = 72 := by decide

-- Verbindung zur Kugel: die Spiegelung durch die 5 ist S(x) = 10 − x.
-- Gegenüber im Ring, zwölf Plätze weiter, steht zur 5 jeweils die 4.
theorem GroFuenfGegenueberVier :
    (lauf 2 start).1 = 5 ∧ (lauf 14 start).1 = 4 ∧
    (lauf 16 start).1 = 5 ∧ (lauf 4 start).1 = 4 := by
  decide

theorem GroKugelSpiegelFuenf : GroKugel.S 5 = 5 := GroKugel.GroKugelRuht

#print axioms GroSchritt23
#print axioms GroSchritt58
#print axioms GroSchritt84
#print axioms GroPaare24
#print axioms GroUmlauf24
#print axioms GroKeinFruehererUmlauf
#print axioms GroKetteDurchFuenf
#print axioms GroSchattenVonFuenfAcht
#print axioms GroZweiterStrangSummen
#print axioms GroZweiterStrangNichtImUmlauf
#print axioms GroDreiMalVierundzwanzig
#print axioms GroFuenfGegenueberVier
#print axioms GroKugelSpiegelFuenf

end GroZwischenketten
