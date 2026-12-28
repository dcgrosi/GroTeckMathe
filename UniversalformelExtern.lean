import GroUniversalformel

/-!
GroTeckMathe – Externer Gegencheck zur Universalformel
Addon, 29.12.2026

Diese Datei importiert den vorhandenen Kern, ohne ihn zu verändern.
Sie stellt einen kleinen Vergleich mit endlicher mathematischer
Optimierung bereit.

Geprüft werden:
1. Übernahme des bereits formalisierten Existenzsatzes für endliche,
   nichtleere Kandidatenmengen.
2. Ein konkretes endliches Minimum.
3. Ein Gegenbeispiel zur stillschweigenden Annahme, ein Minimum müsse
   eindeutig sein: Zwei verschiedene Kandidaten können gleich gut sein.

Dies ist ein begrenzter Lean-Test, kein Beweis einer universellen
Formelauswahl und keine Behauptung mathematischer Neuheit.
-/

namespace GroUniversalformelExtern

/-- Externer Zugriff auf den vorhandenen Minimalitätssatz. -/
theorem externMinimumExistiert
    (kosten : Nat → Nat)
    (kandidaten : List Nat)
    (hnichtleer : kandidaten ≠ []) :
    ∃ m, m ∈ kandidaten ∧ ∀ x ∈ kandidaten, kosten m ≤ kosten x :=
  GroUniversalformel.GroKleinsterExistiert kosten kandidaten hnichtleer

/-- Ein kleiner endlicher Vergleichsfall mit den Kandidaten 5, 6 und 8. -/
def kandidatenBeispiel : List Nat := [5, 6, 8]

/-- Die Kosten messen hier den Abstand nach unten zu 5.
    Für diesen Beispielbereich ist 5 ein minimierender Kandidat. -/
def kostenBeispiel (c : Nat) : Nat := c - 5

theorem externMinimumIst5 :
    5 ∈ kandidatenBeispiel ∧
    ∀ c ∈ kandidatenBeispiel, kostenBeispiel 5 ≤ kostenBeispiel c := by
  decide

/-- Ein absichtlich flaches Kostenmodell: Jeder Kandidat kostet gleich viel. -/
def gleicheKosten (_c : Nat) : Nat := 0

/-- Zwei verschiedene Kandidaten können gleichzeitig Minima sein.
    Ein argmin muss daher nicht aus genau einem Element bestehen. -/
theorem externMinimumMussNichtEindeutigSein :
    5 ∈ [5, 6] ∧
    6 ∈ [5, 6] ∧
    5 ≠ 6 ∧
    (∀ x ∈ [5, 6], gleicheKosten 5 ≤ gleicheKosten x) ∧
    (∀ x ∈ [5, 6], gleicheKosten 6 ≤ gleicheKosten x) := by
  decide

end GroUniversalformelExtern
