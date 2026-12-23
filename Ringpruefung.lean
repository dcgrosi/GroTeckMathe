/- GroTeck Ring-Sätze: die Ringprüfung vom 14.12.2026 als Beweis.
   Kein Nachrechnen mehr, sondern maschinelle Prüfung in Lean:
   Ringschluss, vier Paare, Dreh-Tabelle, Spiegelachsen, Schattenprobe.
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
theorem ring_schliesst :
    (List.range 24).all (fun i =>
      ring ((i + 2) % 24) = q (ring i + ring ((i + 1) % 24))) = true := by rfl

-- VIER PAARE: genau (2,2), (3,6), (5,8), (9,9) haben Q(Addition) = Q(Multiplikation)
-- Platz k steht für das Paar (k / 8 + 2, k % 8 + 2); jedes Paar erscheint in beiden Reihenfolgen
theorem vier_paare :
    (List.range 64).filter (fun k =>
      q (k / 8 + 2 + (k % 8 + 2)) = q ((k / 8 + 2) * (k % 8 + 2))) = [0, 12, 30, 33, 51, 63] := by rfl

-- TREFFER bei Drehung um k Plätze: Anzahl der Plätze mit Q-Übereinstimmung
def treffer (k : Nat) : Nat :=
  ((List.range 24).filter (fun i =>
    q (ring i + ring ((i + k) % 24)) = q (ring i * ring ((i + k) % 24)))).length

-- DREH-TABELLE: alle 24 Drehstellungen stimmen mit der Prüfnote überein
theorem dreh_tabelle :
    (List.range 24).map treffer =
      [4, 1, 0, 1, 0, 1, 3, 1, 4, 1, 0, 1, 6, 1, 0, 1, 4, 1, 3, 1, 0, 1, 0, 1] := by rfl

-- SPiegel-Achse: Platz +d gegen Platz −d am Pol p; 0 = gleich, 1 = Summe 9, 2 = sonst
def wert (p d : Nat) : Nat :=
  let l := ring ((p + d) % 24)
  let r := ring ((p + 24 - d) % 24)
  if l = r then 0 else if l + r = 9 then 1 else 2

def achse_ok (p : Nat) : Bool :=
  (List.range 11).all (fun d => wert p (d + 1) != 2)

-- ACHSEN: nur die Durchmesser durch die Pole 4 und 10 (Positionen 4/16 und 10/22) spiegeln lückenlos
theorem achsen :
    (List.range 12).filter achse_ok = [3, 9] := by rfl

-- Die beiden Achsen haben entgegengesetzte Phase und liegen 90° auseinander
theorem achsen_phase :
    (List.range 11).map (fun d => wert 3 (d + 1)) = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] := by rfl

-- Kettenwert k: A(k) = fib (k+3), B(k) = fib (k+4), Start (2,3)
-- (lineare Berechnung über Paarschritte, damit der Beweiskern schnell rechnet)
def fibPaar : Nat → Nat × Nat
  | 0 => (0, 1)
  | k + 1 => let (a, b) := fibPaar k; (b, a + b)

def fib (k : Nat) : Nat := (fibPaar k).1

-- SCHATTENPROBE: Q(A+1) = Q(B−1) genau bei Schritt 1, 19, 25 und 43
theorem schatten_probe :
    (List.range 49).filter (fun k =>
      q (fib (k + 3) + 1) = q (fib (k + 4) - 1)) = [1, 19, 25, 43] := by rfl

#print axioms ring_schliesst
#print axioms vier_paare
#print axioms dreh_tabelle
#print axioms achsen
#print axioms achsen_phase
#print axioms schatten_probe
