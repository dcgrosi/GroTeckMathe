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
