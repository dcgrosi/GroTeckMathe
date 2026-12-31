import GroUniversalformel
import GroMengenerhaltung

/- GT-ATG-01 | GroTeck | 31.12.2026
Drei markierte Punkte, nur die drei Seiten erlaubt. Kosten in ganzen
Einheiten. Verdopplung vermeidet Rundung des Halbumfangs.
Kein Satz über die Realisierbarkeit von Tensornetzwerken. -/
namespace GroATG01

def baum (a b c : Nat) := min (a+b) (min (a+c) (b+c))

theorem minimumSeiten (a b c : Nat) (hab : a ≤ b) (hbc : b ≤ c) :
    baum a b c = a+b := by
  unfold baum
  omega

theorem vergleich (a b c : Nat) (hab : a ≤ b) (hbc : b ≤ c)
    (hd : c ≤ a+b) :
    a+b+c ≤ 2 * baum a b c ∧
    2 * baum a b c - (a+b+c) = a+b-c ∧
    (2 * baum a b c = a+b+c ↔ c = a+b) ∧
    3 * baum a b c ≤ 2 * (a+b+c) := by
  rw [minimumSeiten a b c hab hbc]
  omega

theorem gleichstand : baum 2 2 2 = 4 ∧ 2 * baum 2 2 2 > 2+2+2 := by decide
theorem grenzfall : 2 * baum 2 3 5 = 2+3+5 := by decide
theorem gleicheSumme : 3+4+5 = 4+4+4 ∧ baum 3 4 5 ≠ baum 4 4 4 := by decide

#print axioms minimumSeiten
#print axioms vergleich
#print axioms gleichstand
#print axioms grenzfall
#print axioms gleicheSumme
#print axioms GroUniversalformel.GroKleinsterExistiert
#print axioms GroUniversalformel.GroZerlegung
#print axioms GroUniversalformel.GroVerlustbehaftet
#print axioms GroMengenerhaltung.gro_mengenerhaltung_disjunkt
end GroATG01
