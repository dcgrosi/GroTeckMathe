import GroAllesPro
import GroModulbauplan
import GroRaetselAbnahme

/- 27.12.2026	GroRaetselVerbund	Navi	GroTeckMathe	GT-MAT-RAETSEL-VERBUND-01
   Isolierte Anschlussprobe: Originale importiert, nicht umgeschrieben. -/
namespace GroRaetselVerbund

-- R03: allgemeine innere Spiegelung passt exakt zu den alten Weg-Saetzen.
theorem GroSpiegelAnschluss (k x : Nat) (h : GroWegsaetze.raum k x) :
    (GroWegsaetze.S k x : Int) = (k : Int) - (x : Int) ∧
    (0 : Int) < (GroWegsaetze.S k x : Int) ∧
    GroWegsaetze.S k (GroWegsaetze.S k x) = x := by
  have h1 : (0 : Int) < (x : Int) := by unfold GroWegsaetze.raum at h; omega
  have h2 : (x : Int) < (k : Int) := by unfold GroWegsaetze.raum at h; omega
  have hn := GroRaetselAbnahme.GroZwischenSpiegel 0 (k : Int) (x : Int) h1 h2
  have ho := GroWegsaetze.GroAktiverhaltung k x h
  have he : (GroWegsaetze.S k x : Int) = (k : Int) - (x : Int) := by omega
  refine ⟨he, ?_, GroWegsaetze.GroRueckweg k x h⟩
  rw [he]
  simpa using hn.1

-- R04: alte Quersummen-Kollision schliesst einen eindeutigen Rueckweg aus.
theorem GroQuersummeKeinRueckweg :
    ¬ (∃ R : Nat → Option Nat, ∀ x, R (GroUniversalformel.qZ x) = some x) := by
  intro h
  obtain ⟨a,b,hab,heq⟩ := GroUniversalformel.GroVerlustbehaftet
  exact hab ((GroRaetselAbnahme.GroRueckweg GroUniversalformel.qZ).mp h a b heq)

-- U01: dieselbe alte Kollision liefert eine Zielfrage, die nicht erhalten bleibt.
theorem GroQuersummeFrageVerlust :
    ∃ Q : Nat → Bool, ¬ (∃ g : Nat → Bool, ∀ x, Q x = g (GroUniversalformel.qZ x)) := by
  obtain ⟨a,b,hab,heq⟩ := GroUniversalformel.GroVerlustbehaftet
  refine ⟨fun x => decide (x=a), ?_⟩
  intro hg
  have hv := (GroRaetselAbnahme.GroHinreichend GroUniversalformel.qZ (fun x => decide (x=a))).mp hg a b heq
  simp [hab.symm] at hv

-- R04: die alte Schattenpositionsformel ist auf positiven Positionen injektiv.
def Pos := { n : Nat // 1 ≤ n }

theorem GroSchattenRueckweg :
    ∃ R : Nat → Option Pos, ∀ x : Pos, R (GroPositionen.schatten x.val) = some x := by
  apply (GroRaetselAbnahme.GroRueckweg (fun x : Pos => GroPositionen.schatten x.val)).mpr
  intro a b h
  exact Subtype.ext (GroPositionen.GroPositionEindeutig a.val b.val a.property b.property h)

-- U01: jede boolesche Zielfrage auf positiven Positionswerten faktorisiert.
theorem GroSchattenHinreichend (Q : Pos → Bool) :
    ∃ g : Nat → Bool, ∀ x : Pos, Q x = g (GroPositionen.schatten x.val) := by
  apply (GroRaetselAbnahme.GroHinreichend (fun x : Pos => GroPositionen.schatten x.val) Q).mpr
  intro a b h
  exact congrArg Q (Subtype.ext (GroPositionen.GroPositionEindeutig a.val b.val a.property b.property h))

-- U03: exakte Summe/Differenz bestimmen das alte ungekürzte Kettenpaar.
theorem GroKettenpaarAnschluss (a b c d : Nat)
    (hs : a+b=c+d) (hd : (b : Int)-a = (d : Int)-c) :
    a=c ∧ b=d ∧ ∀ k, GroPositionen.fibIt (k+1) a b = GroPositionen.fibIt k d (c+d) := by
  have hi := GroRaetselAbnahme.GroPaarEindeutig (a : Int) (b : Int) (c : Int) (d : Int) (by omega) hd
  have ha : a=c := by omega
  have hb : b=d := by omega
  refine ⟨ha,hb,?_⟩
  intro k
  rw [ha,hb]
  exact GroPositionen.GroSchritt k c d

-- R05: alte Modulo-9-Regel, unter dokumentiertem Überspringen der Eins.
def Talt (x : Nat) : Nat :=
  let y := GroRingentfaltung.D (x+6)
  if y=1 then GroRingentfaltung.D (y+6) else y

theorem GroAchtTAnschluss :
    ([2,3,4,5,6,7,8,9] : List Nat).all
      (fun x => Talt x == GroRaetselAbnahme.T x) = true := by decide

theorem GroAchtSAnschluss (x : Nat) :
    GroWegsaetze.S 11 x = GroRaetselAbnahme.S x := rfl

-- GroModulbauplan: Kostenminimum in der expliziten Kandidatenmenge.
def Kandidaten := (GroRaetselAbnahme.kurz ++ GroRaetselAbnahme.dreier).filter GroRaetselAbnahme.gut

theorem GroKandidatenFest : Kandidaten = [[false,true,false]] := by decide

theorem GroMinimumAnschluss : ∃ w : List Bool, w ∈ Kandidaten ∧
    ∀ x ∈ Kandidaten, w.length ≤ x.length := by
  apply GroModulbauplan.GroMinimum List.length
  rw [GroKandidatenFest]
  decide

theorem GroSTSAnschluss : GroRaetselAbnahme.gut [false,true,false] = true ∧
    GroRaetselAbnahme.kurz.all (fun w => !GroRaetselAbnahme.gut w) = true ∧
    Kandidaten = [[false,true,false]] :=
  ⟨GroRaetselAbnahme.GroSTS, GroRaetselAbnahme.GroKeinKuerzerer, GroKandidatenFest⟩

#print axioms GroSpiegelAnschluss
#print axioms GroQuersummeKeinRueckweg
#print axioms GroQuersummeFrageVerlust
#print axioms GroSchattenRueckweg
#print axioms GroSchattenHinreichend
#print axioms GroKettenpaarAnschluss
#print axioms GroAchtTAnschluss
#print axioms GroAchtSAnschluss
#print axioms GroKandidatenFest
#print axioms GroMinimumAnschluss
#print axioms GroSTSAnschluss
end GroRaetselVerbund
/- 27.12.2026	Lean 4.37.1 geprüft; Abnahme offen	Navi	GroTeckMathe	GT-MAT-RAETSEL-VERBUND-01 -/
