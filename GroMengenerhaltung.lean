/- GroTeck – GroMengenerhaltung als schlanke Fassung nur mit dem Lean-4-Kern.
   Entwurf von Sunny, 28.12.2026. Noch nicht abgenommen, noch nicht im Repository.


   Zweck: dieselbe Aussage wie der Lean-Web-Lauf vom 28.12.2026, aber ohne Mathlib,
   damit die Datei zur bisherigen Repo-Prüfung passt (lean-toolchain
   leanprover/lean4:v4.37.1, nur Kern, keine Zusatzpakete).


   Modell: Eine endliche Menge wird hier als Liste dargestellt.
   GroOhneDoppel sagt, dass kein Element doppelt vorkommt (dann zählt die Länge
   die verschiedenen Elemente). GroDisjunkt sagt, dass zwei Listen kein
   gemeinsames Element haben.


   Belegt wird:
   1. Die Länge zweier aneinandergehängter Listen ist die Summe der Längen.
      Unter GroOhneDoppel und GroDisjunkt bleibt das Ergebnis ohne Doppelte,
      und die Länge ist wieder die Summe. Das ist der disjunkte Sonderfall
      von UP-P-005: |A ∪ B| = |A| + |B|.
   2. Die Gesamtanzahl bleibt beim Vertauschen der beiden Listen gleich.
   3. Gegenmodell „Anzahl zum Quadrat“: [1] und [2] sind ohne Doppelte und
      disjunkt, aber 2^2 = 4 ist nicht 1^2 + 1^2 = 2. Erhaltung der Elemente
      allein legt die Bewertung „Anzahl“ also noch nicht gegen andere
      Bewertungen fest, solange die Additivität nicht selbst gefordert wird.


   Nicht belegt: die allgemeine Vereinigungsformel mit Schnitt,
   die Ableitung der Addition aus U-B-U und dem Minimalprinzip,
   und UP-O-09 (Ableitung der Erhaltungsbedingung selbst).
   Kein sorry. -/


namespace GroMengenerhaltung


-- Zwei Listen teilen kein gemeinsames Element.
def GroDisjunkt {α : Type} (a b : List α) : Prop :=
  ∀ x, x ∈ a → x ∉ b


-- Kein Element kommt doppelt vor. Das ist List.Nodup aus dem Lean-4-Kern.
abbrev GroOhneDoppel {α : Type} (a : List α) : Prop :=
  a.Nodup


-- 1a. Die Länge der Aneinanderreihung ist immer die Summe der Längen.
-- Das gilt auch mit Doppelten; dann ist die Länge aber nicht die Anzahl
-- der verschiedenen Elemente.
theorem gro_mengenerhaltung_laenge {α : Type} (a b : List α) :
    (a ++ b).length = a.length + b.length :=
  List.length_append


-- Hilfssatz: Ohne Doppelte in beiden Listen und ohne gemeinsames Element
-- hat auch die Aneinanderreihung keine Doppelten.
theorem gro_ohne_doppel_append {α : Type} (a b : List α)
    (ha : GroOhneDoppel a) (hb : GroOhneDoppel b) (hd : GroDisjunkt a b) :
    GroOhneDoppel (a ++ b) := by
  induction a with
  | nil =>
    simpa [GroOhneDoppel] using hb
  | cons x xs ih =>
    have hxs : GroOhneDoppel xs := (List.nodup_cons.mp ha).2
    have hx : x ∉ xs := (List.nodup_cons.mp ha).1
    have hd' : GroDisjunkt xs b := fun y hy => hd y (List.mem_cons_of_mem x hy)
    have htail : GroOhneDoppel (xs ++ b) := ih hxs hd'
    have hxnot : x ∉ xs ++ b := by
      intro hmem
      rcases List.mem_append.mp hmem with hleft | hright
      · exact hx hleft
      · exact hd x List.mem_cons_self hright
    exact List.nodup_cons.mpr ⟨hxnot, htail⟩


-- 1b. Disjunkter Sonderfall: Sind beide Listen ohne Doppelte und disjunkt,
-- dann ist die Aneinanderreihung ohne Doppelte, und ihre Länge ist die Summe.
theorem gro_mengenerhaltung_disjunkt {α : Type} (a b : List α)
    (ha : GroOhneDoppel a) (hb : GroOhneDoppel b) (hd : GroDisjunkt a b) :
    GroOhneDoppel (a ++ b) ∧ (a ++ b).length = a.length + b.length :=
  ⟨gro_ohne_doppel_append a b ha hb hd, List.length_append⟩


-- 2. Die Gesamtanzahl bleibt beim Vertauschen gleich.
theorem gro_mengenerhaltung_symm {α : Type} (a b : List α) :
    (a ++ b).length = (b ++ a).length := by
  rw [List.length_append, List.length_append, Nat.add_comm]


-- 3. Konkretes Gegenmodell „Anzahl zum Quadrat“.
-- a = [1], b = [2]: beide ohne Doppelte, disjunkt,
-- aber (Länge der Aneinanderreihung)^2 = 4 und 1^2 + 1^2 = 2.
theorem gro_gegenmodell_quadrat :
    GroDisjunkt [1] [2] ∧
    GroOhneDoppel [1] ∧
    GroOhneDoppel [2] ∧
    ([1] ++ [2]).length ^ 2 ≠ [1].length ^ 2 + [2].length ^ 2 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro x hx hxb
    have hx1 : x = 1 := List.mem_singleton.mp hx
    have hx2 : x = 2 := List.mem_singleton.mp hxb
    omega
  · decide
  · decide
  · decide


#print axioms gro_mengenerhaltung_laenge
#print axioms gro_ohne_doppel_append
#print axioms gro_mengenerhaltung_disjunkt
#print axioms gro_mengenerhaltung_symm
#print axioms gro_gegenmodell_quadrat


end GroMengenerhaltung


/-
Status-Nachtrag 28.12.2026, Vibe:
Die obige Zeile "Noch nicht abgenommen, noch nicht im Repository" bleibt als historischer Originaltext erhalten.
Dennis hat Option 1 und die begrenzte Teilantwort zu R-01/U02 freigegeben.
PR #64 wurde am 28.12.2026 gemergt. Main steht bei 497fc9b0a5382824ae50cd23377c6db5ee162e46.
R-01 und U02 bleiben als Ganzes offen. UP-O-09 bleibt ausdrücklich offen.
-/
