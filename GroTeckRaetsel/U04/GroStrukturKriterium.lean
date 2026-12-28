/- GroTeck – GroStrukturKriterium als schlanke Fassung nur mit dem Lean-4-Kern.
   Entwurf von Sunny, 28.12.2026. Noch nicht abgenommen, noch nicht im Repository.


   Zweck: das endliche Struktur-Kriterium zu U04 (BG-P-007) ohne Mathlib
   formal festhalten, damit die Datei zur bisherigen Repo-Prüfung passt
   (lean-toolchain leanprover/lean4:v4.37.1, nur Kern, keine Zusatzpakete).


   BG-P-007: Zwei gerichtete Relationen R auf A und S auf B heißen
   strukturgleich, wenn es eine Bijektion f : A → B mit Umkehrabbildung
   g : B → A gibt, sodass R x y genau dann gilt, wenn S (f x) (f y) gilt.
   Gerichtete Kanten bleiben also in beide Richtungen erhalten.


   Beispiel:
   - sechserRing: ein gerichteter Ring 0 → 1 → 2 → 3 → 4 → 5 → 0.
   - zweiDreierringe: auf {0,1,2} der Ring 0 → 1 → 2 → 0,
     auf {3,4,5} der getrennte Ring 3 → 4 → 5 → 3.


   Belegt wird:
   1. In zweiDreierringe kehrt jeder Knoten nach genau 3 gerichteten
      Schritten zu sich selbst zurück.
   2. In sechserRing kehrt kein Knoten nach 3 gerichteten Schritten
      zu sich selbst zurück; jeder kehrt erst nach 6 Schritten zurück.
   3. Es gibt keine Strukturgleichheit im Sinne von BG-P-007 zwischen
      sechserRing und zweiDreierringe.


   Nicht belegt: die fachübergreifende Eignung dieses Kriteriums
   außerhalb endlicher gerichteter Strukturen, und jede fachliche
   Bedeutung der Beziehungen. U04 bleibt als Kernfrage offen.
   Kein sorry. -/


namespace GroStrukturKriterium


def GroStrukturgleich {A B : Type} (R : A → A → Prop) (S : B → B → Prop) : Prop :=
  ∃ (f : A → B) (g : B → A),
    (∀ x, g (f x) = x) ∧
    (∀ y, f (g y) = y) ∧
    (∀ x y, R x y ↔ S (f x) (f y))


def sechserRing (x y : Fin 6) : Prop :=
  y.val = (x.val + 1) % 6


def zweiDreierringe (x y : Fin 6) : Prop :=
  (x.val < 3 ∧ y.val = (x.val + 1) % 3) ∨
  (3 ≤ x.val ∧ y.val = 3 + ((x.val - 3 + 1) % 3))


def GroErreicht {α : Type} (R : α → α → Prop) : Nat → α → α → Prop
  | 0, x, y => x = y
  | n + 1, x, y => ∃ z, GroErreicht R n x z ∧ R z y


def next6 (x : Fin 6) : Fin 6 :=
  ⟨(x.val + 1) % 6, Nat.mod_lt _ (by decide)⟩


def next3 (x : Fin 6) : Fin 6 :=
  if h : x.val < 3 then
    ⟨(x.val + 1) % 3, Nat.lt_trans (Nat.mod_lt _ (by decide)) (by decide)⟩
  else
    ⟨3 + ((x.val - 3 + 1) % 3), by
      have hx : x.val < 6 := x.isLt
      have hm : (x.val - 3 + 1) % 3 < 3 := Nat.mod_lt _ (by decide)
      omega⟩


def iter {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n + 1, x => f (iter f n x)


theorem sechserRing_iff_next (x y : Fin 6) : sechserRing x y ↔ y = next6 x := by
  constructor
  · intro h
    apply Fin.ext
    exact h
  · intro h
    subst h
    rfl


theorem zweiDreierringe_iff_next (x y : Fin 6) : zweiDreierringe x y ↔ y = next3 x := by
  constructor
  · intro h
    apply Fin.ext
    rcases h with ⟨hx, hy⟩ | ⟨hx, hy⟩
    · simp [next3, hx, hy]
    · have hn : ¬ x.val < 3 := Nat.not_lt.mpr hx
      simp [next3, hn, hy]
  · intro h
    subst h
    by_cases hx : x.val < 3
    · left
      exact ⟨hx, by simp [next3, hx]⟩
    · right
      have hx' : 3 ≤ x.val := Nat.le_of_not_lt hx
      exact ⟨hx', by simp [next3, hx]⟩


theorem erreicht_next_iff {α : Type} (R : α → α → Prop) (nxt : α → α)
    (hstep : ∀ x y, R x y ↔ y = nxt x) (n : Nat) (x y : α) :
    GroErreicht R n x y ↔ y = iter nxt n x := by
  induction n generalizing y with
  | zero =>
    constructor
    · intro h
      exact h.symm
    · intro h
      exact h.symm
  | succ n ih =>
    constructor
    · intro h
      rcases h with ⟨z, hz, hedge⟩
      have hz' : z = iter nxt n x := (ih z).mp hz
      have hy : y = nxt z := (hstep z y).mp hedge
      subst hz'
      subst hy
      rfl
    · intro h
      refine ⟨iter nxt n x, (ih _).mpr rfl, ?_⟩
      apply (hstep _ _).mpr
      exact h


theorem iter_next6_val (n : Nat) (x : Fin 6) :
    (iter next6 n x).val = (x.val + n) % 6 := by
  induction n with
  | zero =>
    simp [iter, Nat.mod_eq_of_lt x.isLt]
  | succ n ih =>
    simp [iter, next6, ih, Nat.mod_add_mod, Nat.add_assoc]


theorem zwei_drei_iter (x : Fin 6) : iter next3 3 x = x := by
  exact (by decide : ∀ x : Fin 6, iter next3 3 x = x) x


theorem sechs_drei_iter (x : Fin 6) : iter next6 3 x ≠ x := by
  exact (by decide : ∀ x : Fin 6, iter next6 3 x ≠ x) x


theorem sechs_sechs_iter (x : Fin 6) : iter next6 6 x = x := by
  exact (by decide : ∀ x : Fin 6, iter next6 6 x = x) x


theorem gro_zwei_dreierringe_drei_schritte (x : Fin 6) :
    GroErreicht zweiDreierringe 3 x x := by
  apply (erreicht_next_iff zweiDreierringe next3 zweiDreierringe_iff_next 3 x x).mpr
  exact (zwei_drei_iter x).symm


theorem gro_sechserring_nicht_drei_schritte (x : Fin 6) :
    ¬ GroErreicht sechserRing 3 x x := by
  intro h
  have hy : x = iter next6 3 x :=
    (erreicht_next_iff sechserRing next6 sechserRing_iff_next 3 x x).mp h
  exact sechs_drei_iter x hy.symm


theorem gro_sechserring_sechs_schritte (x : Fin 6) :
    GroErreicht sechserRing 6 x x := by
  apply (erreicht_next_iff sechserRing next6 sechserRing_iff_next 6 x x).mpr
  exact (sechs_sechs_iter x).symm


theorem erreicht_struktur {A B : Type} {R : A → A → Prop} {S : B → B → Prop}
    {f : A → B} {g : B → A}
    (hgf : ∀ x, g (f x) = x)
    (hfg : ∀ y, f (g y) = y)
    (hkante : ∀ x y, R x y ↔ S (f x) (f y))
    (n : Nat) (x y : A) :
    GroErreicht R n x y ↔ GroErreicht S n (f x) (f y) := by
  induction n generalizing y with
  | zero =>
    constructor
    · intro h
      subst h
      rfl
    · intro h
      have : g (f x) = g (f y) := congrArg g h
      simpa [GroErreicht, hgf] using this
  | succ n ih =>
    constructor
    · intro h
      rcases h with ⟨z, hz, hedge⟩
      exact ⟨f z, (ih z).mp hz, (hkante z y).mp hedge⟩
    · intro h
      rcases h with ⟨w, hw, hedge⟩
      refine ⟨g w, ?_, ?_⟩
      · have hfw : f (g w) = w := hfg w
        have : GroErreicht S n (f x) (f (g w)) := by
          simpa [hfw] using hw
        exact (ih (g w)).mpr this
      · have hfw : f (g w) = w := hfg w
        have : S (f (g w)) (f y) := by
          simpa [hfw] using hedge
        exact (hkante (g w) y).mpr this


theorem gro_sechserring_nicht_zwei_dreierringe :
    ¬ GroStrukturgleich sechserRing zweiDreierringe := by
  intro h
  rcases h with ⟨f, g, hgf, hfg, hkante⟩
  let x : Fin 6 := ⟨0, by decide⟩
  have hzwei : GroErreicht zweiDreierringe 3 (f x) (f x) :=
    gro_zwei_dreierringe_drei_schritte (f x)
  have hsechs : GroErreicht sechserRing 3 x x :=
    (erreicht_struktur hgf hfg hkante 3 x x).mpr hzwei
  exact gro_sechserring_nicht_drei_schritte x hsechs




#print axioms sechserRing_iff_next
#print axioms zweiDreierringe_iff_next
#print axioms erreicht_next_iff
#print axioms iter_next6_val
#print axioms zwei_drei_iter
#print axioms sechs_drei_iter
#print axioms sechs_sechs_iter
#print axioms erreicht_struktur


#print axioms gro_zwei_dreierringe_drei_schritte
#print axioms gro_sechserring_nicht_drei_schritte
#print axioms gro_sechserring_sechs_schritte
#print axioms gro_sechserring_nicht_zwei_dreierringe


end GroStrukturKriterium

/-
Status-Nachtrag 28.12.2026, Vibe:
Die obige Entwurfszeile bleibt als Originaltext erhalten.
Dennis hat die Veröffentlichung in dcgrosi/GroTeckRaetsel ausdrücklich gewählt.
Diese Datei ist ein öffentlicher Entwurf und keine fachliche Abnahme.
U04 bleibt als Kernfrage offen.
-/
