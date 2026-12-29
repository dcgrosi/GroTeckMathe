# GroTeck | GT-2912-BB | Rückwegmodul Gegenprüfung | 29.12.2026

T(a,b)=(a+b,b-a). Ganzzahliger Rückweg genau dann wenn s und d gleiche Parität haben; dann eindeutig ((s-d)/2,(s+d)/2). Bei begrenztem Raum zusätzliche Bereichsprüfung. Unabhängige Referenztabelle aus 40401 Paaren [-100,100]^2; alle 160801 (s,d) in [-200,200]^2 verglichen: 40401 gültig, 120400 im begrenzten Raum ungültig, 0 Abweichungen. Allgemeine Herleitung durch Addition/Subtraktion der Gleichungen. Lean-Entwurf: import Lean; theorem GroParitaet (s d : Int) : (∃ a b : Int, a+b=s ∧ b-a=d) ↔ s%2=d%2 := by constructor; · rintro ⟨a,b,hs,hd⟩; omega; · intro h; exact ⟨(s-d)/2,(s+d)/2,by omega,by omega⟩. Entwurf nicht kompiliert. Originalmodule unverändert; kein neuer Lean-Lauf. Rückweg AA: Beweismodul-Anschluss-AA.md.

29.12.2026 | GT-2912-BB | GroTeck
