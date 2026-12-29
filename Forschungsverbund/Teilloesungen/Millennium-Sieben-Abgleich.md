30.12.2026	GT-MILLENNIUM-TREFFPUNKT-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Sieben Millennium-Arbeitsmodule – erneuter Abgleich mit den neuen Bausteinen

Dennis Christian Großer  
ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).

Auftrag 00:08 MEZ: alle Ergebnisse erneut über die eigenen Millennium-Module laufen lassen. Ausgang [sieben Originalübersetzungen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Sieben-Uebersetzungen.md), [Universalformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/README.md), [Ring-Zwischenpaare](Ring-Zwischenpaare.md), [Zwei-Drei-Drehung](ZweiDrei-Drehung.md), [Acht/Ring](Acht-Ring-Drehung.md), [weitere Rätselanschlüsse](Weitere-Raetselanschluesse.md). Die Originalform C=F(A,B) bleibt unverändert. Gesucht, gegeben, Zahlenraum, Quantor und genaue Bedingung zuerst. Künstliche Modelle und Fachbeweise unterscheiden.

Externer Stand geprüft: [Clay Mathematics Institute, 23.12.2026](https://www.claymath.org/news/millennium-prize-problems-update-2/), [Preisregeln](https://www.claymath.org/millennium-problems/rules/). Das Institut berichtet über angekündigte bzw. formal verifizierte Riemann-/BSD-Ergebnisse und die frühere Navier–Stokes-Behauptung, deren fachliches Verständnis/Evaluation weiter verfolgt wird. Keine eigene Lösung und keine neue Anerkennung des GroTeck-Projekts daraus ableiten. Poincaré ist der extern gelöste Kontrollfall. Bei allen anderen Karten sind die eigenen allgemeinen Beweisbrücken weiterhin nicht geschlossen.

## M01 · P versus NP – neuer konkreter Anschluss: beliebige Nachbarsummen-Graphen

Gegeben ein beliebiger endlicher ungerichteter Graph mit Kantenlabels s_uv∈ℤ, Variablen x_v∈[L,U]∩ℤ. Gesucht Existenz und Eindeutigkeit einer Belegung mit x_u+x_v=s_uv. Dies ist eine neue **Klasse** von Aufgaben im bestehenden Nachbarsummen-Modell, keine Behauptung über alle NP-Probleme.

Pro Zusammenhangskomponente wähle einen Wurzelwert a und einen Spannbaum. Jeder Wert bekommt entlang des Baums die Form x_v=σ_v a+c_v, σ_v∈{−1,1}. Bei einer Kante folgt σ_v=−σ_u und c_v=s_uv−c_u. Nichtbaumkanten liefern (σ_u+σ_v)a=s_uv−c_u−c_v. Koeffizient ist nur 0 oder ±2. Ist er null, muss die rechte Seite null sein. Andernfalls bestimmt die Kante a, falls die Teilung ganzzahlig ist. Alle solchen Festlegungen müssen übereinstimmen. Schneide zusätzlich die Intervalle aus L≤σ_va+c_v≤U. Für jede Komponente ergibt sich 0, eine oder die Anzahl ganzzahliger Werte im verbleibenden Intervall; die Komponenten verbinden sich durch Multiplikation der Anzahlen. Ein zulässiger a pro Komponente liefert unmittelbar die ganze Belegung.

Der Algorithmus besucht jede Kante und jeden Knoten nur konstant oft: O(V+E) arithmetische Operationen für Existenz/Rekonstruktion; Bitlängen wachsen bei ganzzahligen Labels höchstens um O(log V) zuzüglich Eingabebitlänge. Auch die Ausgabe einer Lösung ist polynomial; das vollständige Auflisten aller Lösungen kann exponentiell sein. Bei zusammenhängendem Graphen über ℚ erzwingt ein ungerader Zyklus einen einzigen Kandidaten, bipartiter Graph hat einen freien Parameter, sofern konsistent.

Sieben kleine Graphmodelle unabhängig mit vollständiger Referenzsuche verglichen: Dreieck 1, Fünfeck 1, Viererring 7, widersprüchlicher Viererring 0, zwei getrennte Kanten 36, K4 1, Halbzahl-Dreieck über ℤ 0. Das schließt die konkrete Nachbarsummen-Aufgabenklasse über den angegebenen Bereich. Kein P=NP-Beweis. [Originalfrage](https://www.claymath.org/millennium/p-vs-np/).

## M02 · Riemann – Spiegelung genügt nachweislich nicht

Gegeben die in Dennis' Übersetzung betrachteten Symmetrien um die kritische Gerade und komplexe Konjugation; gesucht Re(s)=1/2 für alle nichttrivialen Zeta-Nullstellen. Die Symmetrien allein erzeugen nicht die Beschränkung.

Setze w=s−1/2 und P(w)=(16w²+15)²+64. Dieses ganze Polynom ist gerade und hat reelle Koeffizienten, besitzt also dieselben elementaren Reflexionssymmetrien. Seine vier Nullstellen sind s=1/4±i und 3/4±i. Setze w=±1/4±i ein: 16w²+15=±8i, das Quadrat ist −64; jeweils exakt null. Auf der kritischen Geraden (w=it) ist P=(15−16t²)²+64>0. Damit ist der Rückschluss aus diesen zwei Symmetrien allein widerlegt. **P ist nicht die Zetafunktion** und keine Widerlegung der Riemann-Hypothese. Fehlender Fachbezug: die besonderen analytischen und arithmetischen Eigenschaften von ζ beziehungsweise ξ, nicht nur deren Spiegelungen. Vier exakte Einsetzungen geprüft. [Clay-Originalfrage](https://www.claymath.org/millennium/riemann-hypothesis/).

## M03 · Navier–Stokes – ein tatsächlich lösbares Strömungsmodell, und fehlende Kontrolle

Gegeben glatte periodische inkompressible Strömung auf dem 2π-periodischen dreidimensionalen Torus, ν>0, keine äußere Kraft. Gesucht ausdrücklich Lösung für Anfangsdaten u₀=(A sin(ky),0,0), k positive ganze Zahl, nicht für beliebige Anfangsdaten.
Setze u(t)=(A e^(−νk²t) sin(ky),0,0) und konstanten Druck. Divergenz null, u·∇u=0, da nur x-Komponente vorhanden, aber x-unabhängig; ∂ₜu=νΔu. Damit ist dieses Anfangswertproblem für alle t≥0 explizit glatt gelöst. Dieser bekannte Scherfluss ist eine konkrete Teilklasse, keine allgemeine Lösung.
Bei A=ν=1 ist normiertes mittleres |u₀|²=1/2 unabhängig von k; normiertes mittleres |∇u₀|²=k²/2 wächst beliebig. Der Energie-Erhaltungs-/Abnahmebezug allein kontrolliert die Ableitungen nicht uniform. Vier Zahlenbeispiele; Beweis ist direkte Einsetzung. [Clay-Originalfrage](https://www.claymath.org/millennium/Navier-Stokes-Equation/).

## M04 · Hodge – Erkennen/Darstellen in einer bekannten vollständigen Spezialklasse

Gegeben X=ℂP^n, 0≤k≤n. Gesucht algebraische Darstellung rationaler Hodge-Klassen in H^(2k)(X,ℚ). Der bekannte Kohomologiering ist ℚ[h]/(h^(n+1)), h vom Grad 2 (Hyperflächenklasse). Deshalb ist H^(2k) eindimensional, erzeugt von h^k. Die Schnittmenge k generischer linearer Hyperebenen ist eine algebraische Untervarietät der Kodimension k und repräsentiert h^k. Jeder rationale Vielfache ist folglich rationale Kombination algebraischer Klassen. Hier ist die Darstellung vollständig; für allgemeine glatte projektive Varietäten fehlt die allgemeine Darstellung.
Kein Zahlenlauf als Ersatz für den Kohomologiesatz behauptet. [Hatcher, Kohomologiering](https://pi.math.cornell.edu/~hatcher/AT/AT-doublepage.pdf#page=111), [Deligne/Clay](https://www.claymath.org/millennium/hodge-conjecture/).

## M05 · Birch–Swinnerton-Dyer – exakte neue Grenze am Frobenius-Drehbezug

Das [BSD-Wörterbuch](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/BSD-Uebersetzungswoerterbuch.md) nennt bereits die Zweier-Rekursion U_(i+2)=2cosθ_p U_(i+1)−U_i; bei Spur null den Viererumlauf. Die neue Drehkonstruktion R_t(x,y)=(y,t·y−x) hat genau diese Rekursionsform. Für die elliptische Kurve E über 𝔽_p bei Primzahl p≥5 und guter Reduktion gilt a_p=p+1−#E(𝔽_p), |a_p|≤2√p; normierte Eigenwerte z,z⁻¹ mit z+z⁻¹=t=a_p/√p.
**Gesucht:** Wann hat R_t endliche Ordnung? Falls z eine Einheitswurzel ist, sind z+z⁻¹ und dessen Quadrat algebraische ganze Zahlen. t²=a_p²/p ist rational, somit eine ganze Zahl. Daraus p|a_p²⇒p|a_p. Wegen |a_p|≤2√p<p bei p≥5 folgt a_p=0. Umgekehrt bei a_p=0 gilt R_0(x,y)=(y,−x), Ordnung genau 4. Damit ist die endliche normierte Frobenius-Drehphase für p≥5 exakt durch Spur null gekennzeichnet.
Insbesondere kann t nicht gleich φ sein (t² rational, φ²=φ+1 irrational). Die zuvor konstruierte goldene Ordnung 10 darf man daher nicht direkt auf diesen Frobenius-Typ übertragen. Diese Klassifikation ist ein lokaler zahlentheoretischer Anschluss, keine Rang-/Nullstellenordnungsbrücke bei s=1. (Der fachliche Zusammenhang mit supersingulären Kurven bei p>3 ist bekannt; keine Neuheit behauptet.)
18 exakte Punktzählungen für E:y²=x³−x und E:y²=x³+1 bei 9 Primzahlen p≥5: zehn Spur-null-Fälle, acht andere. Der Test zählt lokale Punkte, beweist nicht BSD.
[MIT Sutherland, Hasse und Spur-null](https://math.mit.edu/classes/18.783/2013/LectureNotes15.pdf), [Charakteristisches Polynom](https://math.mit.edu/classes/18.783/2023/LectureNotes13.pdf), [Clay-BSD](https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/). Globale Originalfrage rank E(ℚ)=ordₛ₌₁L(E,s) bleibt für dieses Projekt unbeantwortet.

## M06 · Yang–Mills – positive endliche Lücke ist nicht uniforme Kontinuumslücke

Gegeben als **Gegenmodell**, nicht Yang–Mills: diskreter Kreis mit N Stellen und der gewöhnliche Graph-Laplacian Lf(j)=2f(j)−f(j−1)−f(j+1). Die Fourier-Moden exp(2πikj/N) liefern Eigenwerte 2−2cos(2πk/N)=4sin²(πk/N). Kleinster positiver Eigenwert für N≥3 ist 4sin²(π/N)>0. Mit N→∞ geht er gegen null, obwohl jedes einzelne endliche System eine positive Lücke hat. Mit der ausdrücklich anderen Skalierung N² liegt der Grenzwert bei 4π². Die Frage nach einer Lücke benötigt also einen fest definierten Operator, Skalierung und uniformen Grenzübergang. Sechs Ringgrößen nachgerechnet; dies ist keine Konstruktion einer vierdimensionalen Quanten-Yang–Mills-Theorie. Fehlend bleibt gerade diese Fachbrücke. [Clay-Originalfrage](https://www.claymath.org/millennium/yang-mills-the-maths-gap/).

## M-K01 · Poincaré – die Verbindung ist mehr als ein Bild

Gegeben zwei Zellkomplexe: C₅ mit fünf Knoten und fünf Kanten und dieselbe Randstruktur mit gefüllter 2-Zelle. Gesucht ob die Schleife allein aus dem Rand als zusammenziehbar folgt. Beim Kreis ist H₁≅ℤ; beim gefüllten Diskus wird durch die zusätzliche 2-Zelle der Randgenerator zur Zellgrenze und H₁=0. Der Kreis ist nicht einfach zusammenhängend, die Scheibe schon. Gleiche Kanten-/Knotenansicht, unterschiedliche Topologie. Kontrollrechnung Eulerzahlen 0 und 1. Keine Übertragung dieses zweidimensionalen Modells auf geschlossene 3-Mannigfaltigkeiten ohne Fachbeweis. Poincaré extern durch Perelman gelöst. [Clay](https://www.claymath.org/millennium/poincare-conjecture/).

## Prüfstand / Rückführung
[Rechenprogramm](Millennium-Sieben-Gegenprobe.mjs) und [tatsächliche Ausgabe](Millennium-Sieben-Ergebnisse.json). JS-Ausführung erfolgreich: 7 Nachbarsummen-Graphen gegen Vollsuche, 4 exakte Polynomnullstellen, 18 endliche elliptische Kurven-Punktzählungen, 4 Scherflusswerte, 6 Kreis-Lückenwerte, 2 einfache Zellmodelle; Hodge-Spezialfall analytisch aus bekanntem Kohomologiesatz. Keine Addition dieser Prüfzahlen zu einer Lösungszahl. Keine neue Lean-Ausführung. Die allgemeine Aussage zu Nachbarsummen-Graphen und Frobeniusphase wurde algebraisch hergeleitet, nicht aus kleinen Stichproben geschlossen; bekannte Fachmathematik ausdrücklich kenntlich. Keine unabhängige Begutachtung oder externe fachliche Abnahme.

30.12.2026	GT-MILLENNIUM-TREFFPUNKT-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Sieben Module geprüft; begrenzte Fachanschlüsse; kein eigener Millennium-Beweis


## Anschluss 30.12.2026 · GT-MILL-PRUEFSATZ-3012
[Sieben Übersetzungen mit Original-Prüfsätzen und fünf Bedingungen](../Millennium-Pruefsatzverbund.md): exakter linearer Anschluss, Kernkriterium ↔ Zeilenraum; 20.195/20.195 Gegenproben. Kein neuer allgemeiner Millennium-Beweis.

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.
