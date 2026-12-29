import GroRaetselAbnahme
import GroEigeneRaetsel
/- Dennis Christian Großer · ORCID 0009-0001-0727-9505
   GT-EIGEN-2912-NEU · Anschluss an unveränderte Originaldefinitionen. -/
namespace GroOriginalAnschluss

theorem GroTOriginal : ∀ x : Fin 8,
    (GroEigeneRaetsel.T x).val+2 = GroRaetselAbnahme.T (x.val+2) := by decide

theorem GroSOriginal : ∀ x : Fin 8,
    (GroEigeneRaetsel.S x).val+2 = GroRaetselAbnahme.S (x.val+2) := by decide

theorem GroWortOriginal (w : List Bool) (x : Fin 8) :
    (GroEigeneRaetsel.wort w x).val+2 = GroRaetselAbnahme.anwenden w.reverse (x.val+2) := by
  induction w with
  | nil => rfl
  | cons b w ih =>
    cases b
    · simp [GroEigeneRaetsel.wort, GroRaetselAbnahme.anwenden, List.reverse_cons, List.foldl_append, GroSOriginal] at ih ⊢
      rw [ih]
    · simp [GroEigeneRaetsel.wort, GroRaetselAbnahme.anwenden, List.reverse_cons, List.foldl_append, GroTOriginal] at ih ⊢
      rw [ih]

theorem GroOriginalZielwert : ∀ x y : Fin 8,
    GroRaetselAbnahme.T (y.val+2) = x.val+2 ↔ y = GroEigeneRaetsel.normal 5 false x := by decide

theorem GroOriginalGut (w : List Bool) :
    GroRaetselAbnahme.gut w.reverse = true ↔ GroEigeneRaetsel.Ziel w := by
  unfold GroRaetselAbnahme.gut GroEigeneRaetsel.Ziel
  rw [List.all_eq_true]
  constructor
  · intro h x
    have hx : x.val+2 ∈ ([2,3,4,5,6,7,8,9] : List Nat) := by simp; omega
    have he : GroRaetselAbnahme.T (GroRaetselAbnahme.anwenden w.reverse (x.val+2)) = x.val+2 := by
      simpa using h (x.val+2) hx
    rw [← GroWortOriginal w x] at he
    exact (GroOriginalZielwert x (GroEigeneRaetsel.wort w x)).mp he
  · intro h x hx
    have hr : 2 ≤ x ∧ x ≤ 9 := by simp at hx; omega
    let y : Fin 8 := ⟨x-2, by omega⟩
    have hy : y.val+2 = x := by dsimp [y]; omega
    have he := (GroOriginalZielwert y (GroEigeneRaetsel.wort w y)).mpr (h y)
    rw [GroWortOriginal w y, hy] at he
    simpa using he

theorem GroTAppend (u v : List Bool) :
    GroEigeneRaetsel.anzahlT (u ++ v) = GroEigeneRaetsel.anzahlT u + GroEigeneRaetsel.anzahlT v := by
  induction u with
  | nil => simp [GroEigeneRaetsel.anzahlT]
  | cons b u ih => cases b <;> simp [GroEigeneRaetsel.anzahlT, ih] <;> omega

theorem GroSAppend (u v : List Bool) :
    GroEigeneRaetsel.anzahlS (u ++ v) = GroEigeneRaetsel.anzahlS u + GroEigeneRaetsel.anzahlS v := by
  induction u with
  | nil => simp [GroEigeneRaetsel.anzahlS]
  | cons b u ih => cases b <;> simp [GroEigeneRaetsel.anzahlS, ih] <;> omega

theorem GroKostenReverse (w : List Bool) (t s : Nat) :
    GroEigeneRaetsel.kostet w.reverse t s = GroEigeneRaetsel.kostet w t s := by
  have ht : GroEigeneRaetsel.anzahlT w.reverse = GroEigeneRaetsel.anzahlT w := by
    induction w with
    | nil => rfl
    | cons b w ih => cases b <;> simp [List.reverse_cons, GroTAppend, GroEigeneRaetsel.anzahlT, ih]
  have hs : GroEigeneRaetsel.anzahlS w.reverse = GroEigeneRaetsel.anzahlS w := by
    clear ht
    induction w with
    | nil => rfl
    | cons b w ih => cases b <;> simp [List.reverse_cons, GroSAppend, GroEigeneRaetsel.anzahlS, ih]
  simp [GroEigeneRaetsel.kostet,ht,hs]

theorem GroOriginalGewichtetesMinimum (t s : Nat) :
    (∃ w, GroRaetselAbnahme.gut w = true ∧ GroEigeneRaetsel.kostet w t s = min (5*t) (t+2*s)) ∧
    (∀ w, GroRaetselAbnahme.gut w = true → min (5*t) (t+2*s) ≤ GroEigeneRaetsel.kostet w t s) := by
  obtain ⟨⟨w, hw, hk⟩, hmin⟩ := GroEigeneRaetsel.GroGewichtetesMinimum t s
  constructor
  · exact ⟨w.reverse, (GroOriginalGut w).mpr hw, (GroKostenReverse w t s).trans hk⟩
  · intro w hw
    have h' : GroEigeneRaetsel.Ziel w.reverse := (GroOriginalGut w.reverse).mp (by simpa using hw)
    simpa [GroKostenReverse] using hmin w.reverse h'

#print axioms GroTOriginal
#print axioms GroSOriginal
#print axioms GroWortOriginal
#print axioms GroOriginalZielwert
#print axioms GroOriginalGut
#print axioms GroTAppend
#print axioms GroSAppend
#print axioms GroKostenReverse
#print axioms GroOriginalGewichtetesMinimum
end GroOriginalAnschluss

/- Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GT-EIGEN-2912-NEU · Intern, fachliche Abnahme offen. -/
