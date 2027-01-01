# R-02 – Zweischritt, Gegenbeispiel und Auswahlbedingungen

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · 01.01.2027. Idee und Forschungsfrage Dennis, mathematische Ausarbeitung und Tests mit ChatGPT/Navi. Prüfzweig, keine unabhängige fachliche Begutachtung oder allgemeine Rätsellösung. Klassische Fibonacci-, Drehungs- und Optimierungsmathematik; keine Neuheit gegenüber der Fachliteratur behauptet.

## Gesucht, gegeben, Formel

**Gesucht:** Warum liefert der Zweischritt im gewählten Drehmodell fünf statt zehn Punkte? Lässt sich die Auswahl des Zweischritts prüfen, ohne die Eckenzahl als Ziel einzusetzen?

**Gegeben:** Kette 2,3,5,8,… mit T(a,b)=(b,a+b). Aus r=b/a folgt r'=1+1/r; das Intervall [3/2,5/3] bleibt invariant, der positive Fixpunkt p=φ erfüllt p²=p+1. Wegen |r'−p|=|r−p|/(p r)≤4/9·|r−p| konvergiert r gegen p. Die **zusätzlich gewählte** Drehregel R(x,y)=(y,py−x) und die Form Q=x²+y²−p xy stehen im [öffentlichen Lean-Quelltext](GroFuenfeckWachstum.lean): `isometry`, `half`, `closure` zeigen Q-Erhaltung, R⁵=−I und R¹⁰=I. Die neue reelle Interpretation und die Auswahlprüfung sind nicht bereits in Lean formalisiert.

**Formel:** [Universalformel](../../Millennium/Universalformel.md): Wähle C* aus argmin K(C|A,B) unter zulässigen C∈Z(A,B). Kandidaten C=R^k, 1≤k≤9, sind nichttriviale Umläufe. Die Regeln für Z und K müssen vorab festgelegt werden; im Beispiel K(k)=k.

## 1. Gegenbeispiel zur allgemeinen Notwendigkeit

Q=(x−py/2)²+(1−p²/4)y² ist positiv definit. L(x,y)=(x−py/2, √(1−p²/4)y) realisiert Q als Normquadrat. R hat Determinante 1; L R L⁻¹ ist eine euklidische Drehung mit Spur p. Aus R⁵=−I, R¹⁰=I und R²≠I folgt Ordnung 10 (die echten Teiler 1,2,5 sind ausgeschlossen). Eine nichttriviale ebene Drehung fixiert keinen Nichtnullvektor. Für jeden v≠0 haben daher R^k und sein Orbit Ordnung 10/gcd(10,k).

Alle R^k bewahren Q, haben explizite Inverse R^(10−k), kehren zyklisch zurück und sind deterministisch. Ohne weitere Anforderung ist der billigste nichttriviale Weg k=1 mit zehn Punkten. k=2 gibt fünf, k=5 zwei. Die goldene Kette und Radius-/Rückwegerhaltung allein erzwingen keine fünf Ecken. Das widerlegt die starke Notwendigkeitsbehauptung, **nicht** das allgemeine, korrekt eingeschränkte Optimierungsschema.

## 2. Zwei getrennte Auswahlbedingungen (modellabhängig)

**A – Phasenbedingung.** Δ(a,b)=b²−ab−a². Durch Ausmultiplizieren gilt Δ(b,a+b)=−Δ(a,b). Für positive ganze a,b ist Δ≠0, da die positive Nullstelle des Verhältnisses irrational ist. Das Vorzeichen zeigt, ob b/a unter oder über φ liegt. Ein Schritt wechselt die Phase. Zwei Schritte erhalten sie. Die Kopplung an R wird ausdrücklich definiert: (v,s)→(Rv,−s), s=±1. Wenn gleicher Phasenwert gefordert wird, sind nur gerade k zulässig; K(k)=k liefert eindeutig den kleinsten nichttrivialen k=2. Das ist eine begründete Modellbedingung, keine Gleichsetzung von T und R.

**B – Sehnenbedingung.** Für v≠0, U=R^k, 1≤k≤9, setze e=Q(Uv−v)>0 und d=Q(U²v−v). Weil U in Q-Koordinaten eine ebene Drehung ist und U+U⁻¹=tr(U)I, ergibt sich durch Ausmultiplizieren Q((U+I)w)=(2+tr(U))Q(w) für w=Uv−v. Also d/e=2+tr(U).

Verlange als eigene geometrische Lesart, dass das Verhältnis der zweiten zur ersten Sehnenlänge φ ist, also d/e=φ². Aus φ²=φ+1 ergeben sich die exakten Faktoren:

| k | d/e | Periode | gleiche Phase |
|---:|---|---:|---|
| 1 | 2+φ | 10 | nein |
| 2 | 1+φ | 5 | ja |
| 3 | 3−φ | 10 | nein |
| 4 | 2−φ | 5 | ja |
| 5 | 0 | 2 | nein |
| 6 | 2−φ | 5 | ja |
| 7 | 3−φ | 10 | nein |
| 8 | 1+φ | 5 | ja |
| 9 | 2+φ | 10 | nein |

Nur k=2 oder k=8 erfüllen die goldene Sehnenbedingung; sie sind inverse Umläufe. Vorwärtskosten k wählen 2; bei richtungssymmetrischen Kosten K(k)=min(k,10−k) bleibt der Gleichstand erhalten. R² ist die Drehung mit Winkel ±72° (Spur p−1>0, Ordnung 5); R⁴ hat Winkel ±144° und durchläuft die fünf Punkte sternförmig. Die Winkel und Eckenzahl sind Ergebnisse, nicht Eingaben für die Auswahl. Die goldene Sehnenforderung selbst ist allerdings ein zusätzlicher geometrischer Modellbezug.

## 3. Reproduzierbarkeit und Prüferkontrolle

```sh
node GroTeckRaetsel/R-02/ZweiDrei-Drehung-Gegenprobe.mjs
```

[Prüfprogramm](ZweiDrei-Drehung-Gegenprobe.mjs) · [Ergebnisse](ZweiDrei-Drehung-Gegenprobe-Ergebnisse.json). Exakte Paararithmetik u+vφ mit ganzzahligen Koeffizienten und φ²=φ+1; kein Gleitkomma-Toleranztest.

In JavaScript/V8 tatsächlich ausgeführt und erneut nachgerechnet: 117.936 Einzelprüfungen für Abschluss, frühere Rückkehr, Radius und Inverse (624 Nichtnull-Startvektoren, k=1…10); 38.464 Ketten-, Phasen-, Verhältnis- und Identitätsprüfungen (u.a. 400 Kettenstartpaare × 40 Schritte). Acht weitere Auswahlfälle: ohne Bedingung 10 Punkte, mit Phase bzw. Sehnenbedingung 5, bei symmetrischen Kosten GLEICHSTAND, unpassende Kandidaten/fehlende Bedingung/negative Kosten LUECKE. Sieben absichtlich falsche Sollwerte wurden derselben Assertion vorgelegt und tatsächlich abgewiesen. Insgesamt 156.415 einzelne reproduzierte Prüfungen einschließlich sieben erwarteter Ablehnungen, **null unerwartete Abweichungen**. Die algebraischen Aussagen oben sind von diesen endlichen Stichproben zu unterscheiden.

Grenze: Der Testadapter ist keine nachgewiesene allgemeine KI- oder vollständige Modulwerkstatt-Implementierung, kein neuer Lean-Prüflauf, keine unabhängige Begutachtung und keine allgemeine Lösung der ursprünglichen R-02-Frage ohne Modellwahl. Das Verfahren zeigt vielmehr nachprüfbar, unter welcher zusätzlichen Bedingung eine konkrete Auswahl funktioniert und wann es ausdrücklich keine eindeutige oder zulässige Antwort liefern darf.

## Öffentliche Rückwege

- [R-02-Register](README.md)
- [R-02 Lean-Wachstum und Umlauf](GroFuenfeckWachstum.lean)
- [R-02 ursprünglicher Entwurf](ENTWURF.md)
- [Universalformel](../../Millennium/Universalformel.md)
- [Rätsel-Gesamtregister](../Raetselregister.md)
