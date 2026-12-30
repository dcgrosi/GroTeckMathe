# Sieben Millennium-Fragen · Ergänzung und Grenzen der Modellbeweise
30.12.2026 · GT-MILL-VIER-3012 · Dennis Christian Großer · GroTeck KiBi Spezial · öffentlich

Forschungsauftrag Dennis, Ausarbeitung und lokale Gegenprobe ChatGPT. Anschluss an [M02](GT-M02-LEAN-3012.md), [M01, M04 und M06](GT-MILL-DREI-3012.md) und die [zweite Prüfrunde](../Millennium-Zweite-Pruefsatzrunde.md).

[Clay-Übersicht](https://www.claymath.org/millennium-problems/) am 30.12.2026. Als ungelöst geführt werden M01, M04 und M06. Aktiv sind M02, M03 und M05. Siehe [Riemann und BSD](https://www.claymath.org/news/millennium-prize-problems-update-2/) sowie [Navier–Stokes](https://www.claymath.org/news/navier-stokes-announcement/). Poincaré ist gelöst. Der folgende Stand betrifft ausschließlich die eigenen Ableitungen.

## M02 · Riemann
Für nichtreelle Punkte in einem vollständigen symmetrischen Höhenfenster seien a die Zahl der Zweierbahnen auf der Geraden und b die Zahl der Viererbahnen außerhalb. Gezählt werden verschiedene Punkte. Lean bestätigt 2a+4b=2a genau für b=0. Python prüft 10.201 Zahlenpaare. Dies beweist die Zählregel. Offen bleibt im eigenen Ansatz eine unabhängige Herleitung der Gleichheit für sämtliche Höhen bei den tatsächlichen nichttrivialen Zeta-Nullstellen. Die Gleichheit vorauszusetzen wäre zirkulär.

## M03 · Navier–Stokes
Im Scherfall u=(f(y,z),0,0) verschwindet die Advektion. Lean prüft die algebraische Einsetzung. Für u=(y,x,0) ist die Divergenz ebenfalls null, aber die erste Komponente der Advektion am Punkt (1,1,0) ist 1. Für lineare ebene Felder mit Matrix ((a,b),(c,−a)), ergänzt um eine Nullkomponente, ist die Advektion durch das Matrixquadrat gegeben. Für 1.282 von 1.331 Tripeln aus −5 bis 5 ist es ungleich null. Hier ist der Term sogar ein Gradient und kann durch Druck ausgeglichen werden. Diese linearen Felder sind lokale Rechenbeispiele, keine periodischen oder auf dem ganzen Raum energieendlichen Anfangsdaten. Kein Singularitätsnachweis. Zur allgemeinen Frage fehlen globale Regularitätskontrolle für die geforderte Datenklasse oder ein zulässiger Zusammenbruch.

## M05 · Birch und Swinnerton-Dyer
Für beliebiges n≥1 haben die Polynome (s−1)^n und (s−1)^(n+1) dieselben ersten n Taylor-Koeffizienten um 1. Ihre Ordnungen unterscheiden sich. Lean prüft die Koeffizientenfolgen, Python 512 Beispiele. Ein endlicher Abschnitt aus lauter Nullen liefert nur eine Untergrenze. Das sind keine L-Funktionen elliptischer Kurven. Der Vergleich der tatsächlichen Verschwindungsordnung mit dem Rang der rationalen Punkte für jede elliptische Kurve über Q fehlt.

## M-K01 · Poincaré
Die Zellzahlen (1,0,0,1) und (1,1,1,1) für S³ und S¹×S² liefern beide Eulerzahl null. Lean zeigt, dass keine Funktion dieser Zahl allein beide Fälle verschieden klassifiziert. Die topologischen Tatsachen über Zellzerlegungen und Fundamentalgruppen sind vorausgesetzt. Perelmans Beweis ist der externe Kontrollfall.

## Drei weitere offene Übergänge
- M01 · P versus NP. Ein Minimum auf einer gegebenen Liste liefert keine polynomielle Laufzeit für das Entscheidungsproblem. Weder Gleichheit noch Trennung der Klassen ist gezeigt.
- M04 · Hodge. Die Indexrechnung für Produkte projektiver Räume liefert keine Darstellung aller rationalen Hodge-Klassen durch rationale Linearkombinationen algebraischer Zyklen auf allgemeinen glatten komplexen projektiven Varietäten.
- M06 · Yang–Mills. Ein Kreisoperator liefert weder eine rigorose nichttriviale Quantenfeldtheorie auf dem vierdimensionalen euklidischen Raum für jede kompakte einfache Eichgruppe noch die geforderte positive Massenlücke.

## Reproduktion
Lean 4.37.1. Probe.lean und Drei.lean aus den verlinkten Protokollen sowie Vier.lean lokal erneut bzw. neu kompiliert. Alle drei Python-Prüfungen liefen durch. Die 5+7+7 Aussagen betreffen Modelle. Die Zahl der Testfälle misst keinen Anteil eines Millennium-Beweises.

Im [Originalstand](https://github.com/dcgrosi/GroTeckMathe/tree/7eb75746ea9c2d7af084f856abcebc6079ac027e) die folgenden Blöcke als Vier.lean und Vier.py speichern. Für diese Ergänzung genügen die Befehle am Ende.

```lean
import GroMengenerhaltung
namespace Vier
-- M02
theorem vierer (a b : Nat) : 2*a+4*b=2*a ↔ b=0 := by omega
-- M03: (u,0,0) und Ableitung nach x gleich null
def adv (u v w dx dy dz : Int) := u*dx+v*dy+w*dz
theorem scher (u dy dz : Int) : adv u 0 0 0 dy dz = 0 := by simp [adv]
-- u=(y,x,0) am Punkt (1,1,0)
theorem kreuz : adv 1 1 0 0 1 0 = 1 := by decide
-- M05: endliche Praefixe
def term (n i : Nat) := if i=n then 1 else 0
theorem praefix (n i : Nat) (h : i<n) :
    term n i = term (n+1) i := by
  simp [term, Nat.ne_of_lt h, Nat.ne_of_lt (show i<n+1 by omega)]
theorem trennung (n : Nat) : term n n ≠ term (n+1) n := by simp [term]
-- M-K01
def chi (a b c d : Int) := a-b+c-d
theorem zellen : chi 1 0 0 1 = chi 1 1 1 1 := by decide
theorem verlust : ¬ ∃ f : Int → Bool,
    f (chi 1 0 0 1) = true ∧ f (chi 1 1 1 1) = false := by
  rintro ⟨f,h,g⟩
  rw [zellen, g] at h
  contradiction
#print axioms vierer
#print axioms scher
#print axioms kreuz
#print axioms praefix
#print axioms trennung
#print axioms zellen
#print axioms verlust
end Vier
```

```python
from itertools import product
for a,b in product(range(101),repeat=2):
    assert (2*a+4*b==2*a)==(b==0)
print("M02",101**2)
# A = [[a,b],[c,-a]], u(x)=Ax. Advektion ist A²x.
count=0
for a,b,c in product(range(-5,6),repeat=3):
    A=((a,b),(c,-a))
    B=[[sum(A[i][k]*A[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert B==[[a*a+b*c,0],[0,a*a+b*c]]
    count+=B[0][0]!=0
print("M03",11**3,count)
for n in range(1,513):
    p=[0]*n+[1,0]
    q=[0]*(n+1)+[1]
    assert p[:n]==q[:n] and p.index(1)==n and q.index(1)==n+1
print("M05",512)
def chi(v): return sum((-1)**i*x for i,x in enumerate(v))
assert chi([1,0,0,1])==chi([1,1,1,1])==0
print("M-K01",0,0)
```

```bash
set -e
export LEAN_PATH="$PWD"
lean -o GroMengenerhaltung.olean GroMengenerhaltung.lean
lean Vier.lean
python3 Vier.py
```

Ausgabe der Ergänzung

```text
'Vier.vierer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Vier.scher' depends on axioms: [propext]
'Vier.kreuz' does not depend on any axioms
'Vier.praefix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Vier.trennung' depends on axioms: [propext, Classical.choice, Quot.sound]
'Vier.zellen' does not depend on any axioms
'Vier.verlust' does not depend on any axioms
M02 10201
M03 1331 1282
M05 512
M-K01 0 0
```

GT-MILL-VIER-3012 · Ende
