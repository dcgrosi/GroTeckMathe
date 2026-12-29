30.12.2026	GT-MILL-LINEAR-3012	ChatGPT	GroTeckMathe	Linearer Anschlusssatz

# Linearer Anschlusssatz – Beweis und Gegenprüfung

Forschungsimpuls: Dennis C. Großer. Originalbeleg: https://github.com/dcgrosi/GroTeckMathe/blob/0e1fc99564a23090a6f1bc02878412799c2d4df8/Forschungsverbund/Millennium-Pruefsatzverbund.md

Gesucht: Wann ist eine lineare Frage aus vorhandenen Beziehungen bestimmbar?
Gegeben: Körper k, H:k^n→k^m linear, Q:k^n→k linear mit Zeilenvektor q.
Satz: Q=g∘H für eine Auswertung g genau dann, wenn ker H ⊆ ker Q, genau dann, wenn q im Zeilenraum von H liegt.

Beweis:
1. Aus Q=g∘H folgt bei H(x)=0, dass Q(x)=g(0)=Q(0)=0. Also ker H ⊆ ker Q.
2. Unter der Kerneinschließung ist g(Hx)=Q(x) auf im H wohldefiniert: Hx=Hy impliziert H(x−y)=0 und damit Q(x−y)=0. Die Auswertung ist linear auf im H. Ergänze eine Basis von im H zu einer Basis von k^m und setze g auf den zusätzlichen Basisvektoren gleich null. Die lineare Erweiterung besitzt einen Zeilenvektor λᵀ. Damit Q(x)=λᵀHx und q=λᵀH.
3. Ist q=λᵀH, so liefert g(z)=λᵀz unmittelbar Q=g∘H. QED.

Beispiel: A+B=8, B+C=5 ⇒ A−C=3. Die Einzelwerte sind nicht erforderlich und nicht eindeutig bestimmt.

Gegenprüfung am 30.12.2026: tatsächlich erneut in JavaScript ausgeführt, alle 2×3-Matrizen und Zielfragen über F2 und F3. Kernbedingung und Zeilenraum getrennt berechnet. F2: 512/512, 211 hinreichend. F3: 19683/19683, 5929 hinreichend. Gesamt 20195/20195, null Abweichungen. Die frühere Chat-Angabe eines Python-Laufs ist nicht durch ein Ausführungsprotokoll belegt; dieser JavaScript-Lauf ist die bestätigte Gegenprobe.

Prüfstatus: schriftlicher allgemeiner Beweis; endliche Gegenprobe bestanden; Lean-Formalisierung offen. Bekannte lineare Algebra, keine Neuheitsbehauptung und kein Millennium-Beweis. Originalformel unverändert. Rückweg: Originalbeleg oben.

30.12.2026	Beweis und Gegenprobe bestätigt; Lean offen	ChatGPT	GroTeckMathe	GT-MILL-LINEAR-3012
