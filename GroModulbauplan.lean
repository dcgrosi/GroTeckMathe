/- GroTeck – Kleinste sinnvollste Verbindung am Modulbauplan.
26.12.2026. Ursprünglicher Prüfentwurf; die unveränderte Quellfassung
(Git-Blob 2cd1af0e3b5af50bb53693026df4400ce9e30aef) wurde anschließend
unabhängig mit Lean 4.37.1 geprüft.
Originalkompilierung: Exit 0, drei Sätze und fünf Beispiele bestanden,
ohne Fehler oder Warnungen. Separate Gegenprobe per Import: Exit 0,
sieben zusätzliche Beispiele bestanden. Kein sorry und kein sorryAx.
Die Gegenprobe meldet bei GroMinimum und
GroKleinsteSinnvollsteVerbindung nur die Lean-Standardaxiome propext,
Classical.choice und Quot.sound.
Anschluss: GroUniversalformel.GroKleinsterExistiert.
Vier Bedingungen werden als Bool-Prüfer modelliert; ihre tatsächliche
Erfüllung in einem realen Dokument ist separat nachzuweisen.
Der Prüfvermerk dokumentiert die Ausführung auf der unveränderten
Quellfassung. Diese redaktionelle Notiz verändert keine Definition,
keinen Satz und kein Beispiel.
Keine universelle Kostenfunktion, keine eindeutige Minimallösung,
keine Aussage über Manipulationssicherheit. -/
namespace GroModulbauplan

def GroZulaessig (erhaltung vollstaendigkeit freigabe eindeutigkeit : Bool) : Bool :=
  erhaltung && vollstaendigkeit && freigabe && eindeutigkeit

theorem GroVierBedingungen (a b c d : Bool) :
    GroZulaessig a b c d = true ↔
      a = true ∧ b = true ∧ c = true ∧ d = true := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

-- Induktionskern nach GroKleinsterExistiert, auf beliebige Kandidaten erweitert.
theorem GroMinimum {α : Type} (kosten : α → Nat) :
    ∀ l : List α, l ≠ [] →
      ∃ m, m ∈ l ∧ ∀ x ∈ l, kosten m ≤ kosten x := by
  intro l
  induction l with
  | nil => intro h; exact absurd rfl h
  | cons a t ih =>
    intro _
    cases t with
    | nil =>
      refine ⟨a, by simp, ?_⟩
      intro x hx
      simp at hx
      subst x
      exact Nat.le_refl _
    | cons b t' =>
      obtain ⟨m, hm, hb⟩ := ih (by simp)
      by_cases g : kosten a ≤ kosten m
      · refine ⟨a, by simp, ?_⟩
        intro x hx
        rcases List.mem_cons.mp hx with rfl | hx
        · exact Nat.le_refl _
        · exact Nat.le_trans g (hb x hx)
      · refine ⟨m, List.mem_cons_of_mem _ hm, ?_⟩
        intro x hx
        rcases List.mem_cons.mp hx with rfl | hx
        · omega
        · exact hb x hx

theorem GroKleinsteSinnvollsteVerbindung {α : Type}
    (l : List α) (kosten : α → Nat) (e v z u : α → Bool)
    (h : l.filter (fun x => GroZulaessig (e x) (v x) (z x) (u x)) ≠ []) :
    ∃ m, m ∈ l ∧ (e m = true ∧ v m = true ∧ z m = true ∧ u m = true) ∧
      ∀ x ∈ l, GroZulaessig (e x) (v x) (z x) (u x) = true →
        kosten m ≤ kosten x := by
  obtain ⟨m, hm, hmin⟩ := GroMinimum kosten _ h
  have hp := List.mem_filter.mp hm
  refine ⟨m, hp.1, (GroVierBedingungen _ _ _ _).mp hp.2, ?_⟩
  intro x hx hz
  exact hmin x (List.mem_filter.mpr ⟨hx, hz⟩)

example : GroZulaessig true true true true = true := by decide
example : GroZulaessig true false true true = false := by decide
example : GroZulaessig false true true true = false := by decide
example : GroZulaessig true true false true = false := by decide
example : GroZulaessig true true true false = false := by decide

end GroModulbauplan
