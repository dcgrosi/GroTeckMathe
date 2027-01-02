/- GT-BLITZ-ABSCHLUSS-0201-1307 | Dennis Christian Großer / Navi (KI)
   Endliches Modell, begrenzte formale Abnahme: 28 aktive Zustände.
   Keine mathematische Aussage über räumliche Doppelhelix oder Millennium-Probleme. -/
import Std

set_option maxRecDepth 100000
set_option maxHeartbeats 0

namespace GroBlitzAbschluss

-- Nichtabsteigende positive Zykluslängen.
def geordnet : Nat → List Nat → Prop
  | _, [] => True
  | lo, x :: xs => 0 < x ∧ lo ≤ x ∧ geordnet x xs

def partitionen : Nat → Nat → Nat → List (List Nat)
  | 0, n, _ => if n = 0 then [[]] else []
  | fuel + 1, n, lo => if n = 0 then [[]] else
      ((List.range (n+1)).filter (fun k => decide (0 < k ∧ lo ≤ k))).flatMap
        (fun k => (partitionen fuel (n-k) k).map (fun xs => k :: xs))

-- Jede nichtabsteigende positive Partition wird von der Aufzählung erfasst.
theorem GroPartitionVollstaendig (xs : List Nat) (fuel lo : Nat)
    (hlen : xs.length ≤ fuel) (h : geordnet lo xs) :
    xs ∈ partitionen fuel xs.sum lo := by
  induction xs generalizing fuel lo with
  | nil => cases fuel <;> simp [partitionen]
  | cons x xs ih =>
    have hp : 0 < x ∧ lo ≤ x ∧ geordnet x xs := h
    cases fuel with
    | zero => simp at hlen
    | succ fuel =>
      have hf : xs.length ≤ fuel := by simp at hlen; omega
      have hs : x + xs.sum ≠ 0 := by omega
      change x :: xs ∈ partitionen (fuel+1) (x+xs.sum) lo
      rw [partitionen, ite_eq_right hs]
      apply List.mem_flatMap.mpr
      refine ⟨x, ?_, ?_⟩
      · rw [List.mem_filter]
        exact ⟨List.mem_range.mpr (by omega), decide_eq_true ⟨hp.1, hp.2.1⟩⟩
      · apply List.mem_map.mpr
        refine ⟨xs, ?_, rfl⟩
        have ht : x + xs.sum - x = xs.sum := by omega
        rw [ht]
        exact ih fuel x hf hp.2.2

-- Positive Teile: die Länge überschreitet die Summe nicht.
theorem GroLaengeHoechstensSumme (xs : List Nat) (lo : Nat)
    (h : geordnet lo xs) : xs.length ≤ xs.sum := by
  induction xs generalizing lo with
  | nil => simp
  | cons x xs ih =>
    have hp : 0 < x ∧ lo ≤ x ∧ geordnet x xs := h
    have hs := ih x hp.2.2
    simp only [List.length_cons, List.sum_cons]
    omega

-- Ungerade Längen müssen paarweise vorkommen.
def ungeradeGepaart (xs : List Nat) : Bool :=
  xs.all (fun k => k % 2 == 0 || (xs.count k) % 2 == 0)

def kgv (xs : List Nat) : Nat := xs.foldl Nat.lcm 1

-- Bei einer ungeraden Zykluslänge besitzt jede affine Spiegelung einen Fixpunkt:
-- 2 i ≡ c (mod n) ist lösbar. In einem fixpunktfreien Spiegelmodell kann
-- ein derartiger Zyklus daher nicht auf sich selbst gespiegelt werden.
theorem GroUngeradeSpiegelFixpunkt (n c : Nat) (hn : n % 2 = 1)
    (hc : c < n) : ∃ i : Nat, i < n ∧ (2*i) % n = c := by
  by_cases h : c % 2 = 0
  · refine ⟨c/2, by omega, ?_⟩
    have he : 2*(c/2) = c := by omega
    rw [he, Nat.mod_eq_of_lt hc]
  · refine ⟨(c+n)/2, by omega, ?_⟩
    have he : 2*((c+n)/2) = c+n := by omega
    rw [he, Nat.add_mod, Nat.mod_self, Nat.add_zero, Nat.mod_mod, Nat.mod_eq_of_lt hc]

-- Prüfe alle 3718 Partitionen und alle 1040 zulässigen Fälle.
theorem GroAnzahlPartitionen : (partitionen 28 28 1).length = 3718 := by decide

theorem GroAnzahlSpiegelPartitionen :
    ((partitionen 28 28 1).filter ungeradeGepaart).length = 1040 := by decide

theorem GroMaxTabelle : (partitionen 28 28 1).all
    (fun xs => !ungeradeGepaart xs || decide (kgv xs ≤ 168)) = true := by decide

-- Die Schranke folgt für jede geordnete positive Partition, nicht bloß ein Beispiel.
theorem GroMax168 (xs : List Nat) (h : geordnet 1 xs)
    (hs : xs.sum = 28) (hu : ungeradeGepaart xs = true) : kgv xs ≤ 168 := by
  have hl := GroLaengeHoechstensSumme xs 1 h
  have hm := GroPartitionVollstaendig xs 28 1 (by omega) h
  rw [hs] at hm
  have he := List.all_eq_true.mp GroMaxTabelle xs hm
  simpa [hu] using he

-- Konkrete maximale Partition.
theorem GroScharf168 : geordnet 1 [6,8,14] ∧
    ([6,8,14] : List Nat).sum = 28 ∧ ungeradeGepaart [6,8,14] = true ∧
    kgv [6,8,14] = 168 := by
  constructor
  · simp [geordnet]
  · decide

-- Abstrakte aktive Doppelumlauf-Koordinaten x_i und y_i = Jx_i.
def f (x : Nat) : Nat := if x < 14 then (x+1)%14 else 14 + (x-14+13)%14

def s (x : Nat) : Nat := if x < 14 then 14 + (x+13)%14 else (x-14+1)%14

def schnitt (x : Nat) : Bool := x == 0 || x == 3 || x == 7

def tau (x : Nat) : Nat := if x < 14 then
    if schnitt x then x+14 else x
  else if schnitt (x-14) then x-14 else x

def schritt (x : Nat) : Nat := f (tau x)

def lauf : Nat → Nat → Nat
  | 0, x => x
  | n+1, x => schritt (lauf n x)

theorem GroSchrittImBereich : (List.range 28).all (fun x => decide (schritt x < 28)) = true := by decide

theorem GroSchrittBijektiv : ((List.range 28).map schritt).Nodup := by decide

theorem GroSpiegelInvolution : (List.range 28).all (fun x => s (s x) == x) = true := by decide

theorem GroSpiegelHinRueck : (List.range 28).all
    (fun x => s (schritt (s (schritt x))) == x) = true := by decide

theorem GroUmlauf168 : (List.range 28).all (fun x => lauf 168 x == x) = true := by decide

theorem GroKeinKuerzererUmlauf : ((List.range 168).filter (fun n => decide (0 < n))).all
    (fun n => (List.range 28).any (fun x => lauf n x != x)) = true := by decide

-- Rekurrenz für die vollständige Klasse spiegelverträglicher disjunkter Kreuzkopplungen.
def anzahlPaar : Nat → Nat × Nat
  | 0 => (1,2)
  | n+1 => let (a,b) := anzahlPaar n; (b, 2*b + (n+1)*a)

def anzahl (n : Nat) : Nat := (anzahlPaar n).1

theorem GroKopplungszahl : anzahl 14 = 54229907 := by decide

#print axioms GroPartitionVollstaendig
#print axioms GroLaengeHoechstensSumme
#print axioms GroUngeradeSpiegelFixpunkt
#print axioms GroAnzahlPartitionen
#print axioms GroAnzahlSpiegelPartitionen
#print axioms GroMaxTabelle
#print axioms GroMax168
#print axioms GroScharf168
#print axioms GroSchrittImBereich
#print axioms GroSchrittBijektiv
#print axioms GroSpiegelInvolution
#print axioms GroSpiegelHinRueck
#print axioms GroUmlauf168
#print axioms GroKeinKuerzererUmlauf
#print axioms GroKopplungszahl

end GroBlitzAbschluss
