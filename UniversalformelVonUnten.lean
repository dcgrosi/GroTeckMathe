/-!
GroTeckMathe – Aufbau von unten nach oben
Arbeitsstand 29.12.2026

Diese Datei ist bewusst unabhängig von GroUniversalformel.lean.
Die Begriffe Unterschied, Bezug, Änderung und Ordnung erhalten hier
vorläufige technische Übersetzungen. Diese Definitionen sind keine
Festlegung der philosophischen oder mathematischen Originalbedeutung.
-/

namespace GroVonUnten

/- =========================================================
   STUFE 0 – Grundmenge und Anfang
   ========================================================= -/

abbrev Zahl := Nat

def Anfang : Zahl := 0
def Nachfolger (n : Zahl) : Zahl := Nat.succ n

theorem AnfangIstNull : Anfang = 0 := rfl
theorem ErsterNachfolger : Nachfolger Anfang = 1 := rfl
theorem NachfolgerIstNichtAnfang (n : Zahl) : Nachfolger n ≠ Anfang := by
  simp [Nachfolger, Anfang]

/- =========================================================
   STUFE 1 – Unterschied
   Technische Übersetzung: Verschiedenheit und gerichteter Abstand.
   ========================================================= -/

def Unterschied (a b : Zahl) : Prop := a ≠ b
def Abstand (a b : Zahl) : Zahl := a - b

theorem UnterschiedIstGegenseitig (a b : Zahl) :
    Unterschied a b ↔ a ≠ b := Iff.rfl

theorem BeispielAbstand : Abstand 5 3 = 2 := by decide
theorem BeispielUnterschied : Unterschied 5 3 := by decide

/- =========================================================
   STUFE 2 – Bezug
   Technische Übersetzung: geordnetes Paar zweier Zahlen.
   ========================================================= -/

def Bezug (a b : Zahl) : Zahl × Zahl := (a, b)

theorem BezugEnthaeltLinks (a b : Zahl) : (Bezug a b).1 = a := rfl
theorem BezugEnthaeltRechts (a b : Zahl) : (Bezug a b).2 = b := rfl
theorem BezugIstEindeutig (a b c d : Zahl)
    (h : Bezug a b = Bezug c d) : a = c ∧ b = d := by
  cases h
  exact ⟨rfl, rfl⟩

/- =========================================================
   STUFE 3 – Änderung
   Technische Übersetzung: Übergang/Funktion von einem Zustand
   zu einem neuen Zustand.
   ========================================================= -/

abbrev Uebergang := Zahl → Zahl

def Aenderung (schritt : Uebergang) (zustand : Zahl) : Zahl :=
  schritt zustand

def Einerschritt : Uebergang := fun n => Nachfolger n

theorem AenderungAmAnfang : Aenderung Einerschritt Anfang = 1 := rfl
theorem AenderungIstAnwendbar (schritt : Uebergang) (n : Zahl) :
    Aenderung schritt n = schritt n := rfl

/- =========================================================
   STUFE 4 – Ordnung
   Technische Übersetzung: natürliche Zahlen mit kleiner-gleich.
   ========================================================= -/

def Ordnung (a b : Zahl) : Prop := a ≤ b

theorem OrdnungIstReflexiv (a : Zahl) : Ordnung a a :=
  Nat.le_refl a

theorem OrdnungIstTransitiv (a b c : Zahl)
    (hab : Ordnung a b) (hbc : Ordnung b c) : Ordnung a c :=
  Nat.le_trans hab hbc

theorem BeispielOrdnung : Ordnung 3 5 := by decide

/- =========================================================
   STUFE 5 – Regel und Ergebnis
   C = F(A,B): erst jetzt werden zwei Eingaben durch eine
   ausdrücklich gewählte Regel zu einem Ergebnis verbunden.
   ========================================================= -/

abbrev Regel := Zahl → Zahl → Zahl

def Ergebnis (F : Regel) (A B : Zahl) : Zahl := F A B

def Additionsregel : Regel := fun A B => A + B
def Multiplikationsregel : Regel := fun A B => A * B

theorem AdditionAlsErgebnis (A B : Zahl) :
    Ergebnis Additionsregel A B = A + B := rfl

theorem MultiplikationAlsErgebnis (A B : Zahl) :
    Ergebnis Multiplikationsregel A B = A * B := rfl

theorem BeispielErgebnis : Ergebnis Additionsregel 2 3 = 5 := by decide

/- =========================================================
   STUFE 6 – Zulässigkeit und Kosten
   Die Menge der Regeln und die Kosten werden für eine Aufgabe
   angegeben. Sie werden hier NICHT automatisch erfunden.
   ========================================================= -/

def Zulaessig (regeln : List Regel) (F : Regel) : Prop :=
  F ∈ regeln

abbrev Kosten := Regel → Zahl → Zahl → Zahl

def Bewertung (K : Kosten) (F : Regel) (A B : Zahl) : Zahl :=
  K F A B

/- =========================================================
   STUFE 7 – Endliche Auswahl eines Minimums
   Allgemeiner Satz: Auf einer endlichen, nichtleeren Liste
   gibt es für jede natürliche Kostenfunktion ein Minimum.
   ========================================================= -/

theorem MinimumExistiert {α : Type} (kosten : α → Nat) :
    ∀ kandidaten : List α, kandidaten ≠ [] →
      ∃ bester, bester ∈ kandidaten ∧
        ∀ kandidat, kandidat ∈ kandidaten →
          kosten bester ≤ kosten kandidat := by
  intro kandidaten
  induction kandidaten with
  | nil =>
      intro h
      exact False.elim (h rfl)
  | cons erster rest ih =>
      intro _
      cases rest with
      | nil =>
          refine ⟨erster, by simp, ?_⟩
          intro kandidat hmem
          simp at hmem
          subst kandidat
          exact Nat.le_refl _
      | cons zweiter weitere =>
          obtain ⟨bisher, hbisher, hminimum⟩ := ih (by simp)
          rcases Nat.le_total (kosten bisher) (kosten erster) with hbe | heb
          · refine ⟨bisher, List.mem_cons_of_mem _ hbisher, ?_⟩
            intro kandidat hmem
            rcases List.mem_cons.mp hmem with rfl | hrest
            · exact hbe
            · exact hminimum kandidat hrest
          · refine ⟨erster, by simp, ?_⟩
            intro kandidat hmem
            rcases List.mem_cons.mp hmem with rfl | hrest
            · exact Nat.le_refl _
            · exact Nat.le_trans heb (hminimum kandidat hrest)

/- =========================================================
   STUFE 8 – Zusammensetzen: beste zulässige Regel
   Damit entsteht eine präzise, aber begrenzte Form der
   Universalformel: Unter endlich vielen vorgegebenen Regeln
   kann eine kostenminimale Regel ausgewählt werden.
   ========================================================= -/

theorem BesteZulaessigeRegelExistiert
    (regeln : List Regel) (K : Kosten) (A B : Zahl)
    (hnichtleer : regeln ≠ []) :
    ∃ F, Zulaessig regeln F ∧
      ∀ G, Zulaessig regeln G →
        Bewertung K F A B ≤ Bewertung K G A B := by
  obtain ⟨F, hF, hmin⟩ :=
    MinimumExistiert (fun G : Regel => Bewertung K G A B) regeln hnichtleer
  exact ⟨F, hF, hmin⟩

theorem BesteRegelLiefertErgebnis
    (regeln : List Regel) (K : Kosten) (A B : Zahl)
    (hnichtleer : regeln ≠ []) :
    ∃ F C, Zulaessig regeln F ∧
      C = Ergebnis F A B ∧
      ∀ G, Zulaessig regeln G →
        Bewertung K F A B ≤ Bewertung K G A B := by
  obtain ⟨F, hF, hmin⟩ :=
    BesteZulaessigeRegelExistiert regeln K A B hnichtleer
  exact ⟨F, Ergebnis F A B, hF, rfl, hmin⟩

/- =========================================================
   STUFE 9 – Endliche Beispielprobe
   Zwei Regeln stehen zur Auswahl. Die Kostenfunktion ist
   ausdrücklich für diese Probe definiert.
   ========================================================= -/

def BeispielRegeln : List Regel := [Additionsregel, Multiplikationsregel]

def BeispielKosten : Kosten :=
  fun F A B => if F A B = A + B then 0 else 1

theorem BeispielBesteRegel :
    Zulaessig BeispielRegeln Additionsregel ∧
    Bewertung BeispielKosten Additionsregel 2 3 ≤
      Bewertung BeispielKosten Multiplikationsregel 2 3 := by
  decide

theorem BeispielAusgabe :
    Ergebnis Additionsregel 2 3 = 5 := by decide

end GroVonUnten
