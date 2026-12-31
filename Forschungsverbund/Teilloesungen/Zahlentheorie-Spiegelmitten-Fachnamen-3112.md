# Zahlentheorie und Spiegelmitten – Fachnamen und geprüfte Teilresultate

31.12.2026 · Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“. Forschungsimpuls Dennis; KI-gestützte Formalisierung und technische Gegenprüfung.

**Prüfstatus:** Zwei getrennte private GitLab-Läufe mit Lean 4.37.1 am 31.12.2026: 4/4 korrigierte zahlentheoretische Aussagen (59,90 s; fünf Hinweise auf veraltete Taktiknamen, keine Fehler) und 8/8 Spiegelmitten-Aussagen (52,07 s, ohne Fehler oder Warnungen). Alle zwölf Deklarationen ohne `sorryAx`. Die öffentlichen Hauptzweig-Dateien wurden hierfür nicht erneut geprüft oder verändert; hier steht ausschließlich die fachliche Zuordnung, nicht der private Prüfquelltext oder dessen Jobprotokoll. Kein Peer Review, keine Neuheits- oder allgemeine Lösungsbehauptung. Vier Korrekturen + acht Aussagen sind **zwölf formal geprüfte Deklarationen**, nicht zwölf unabhängige Entdeckungen oder zwölf gelöste Rätsel.

## 1. Zahlentheorie – die vier korrigierten Deklarationen

Setze T(n)=n/2 für gerade natürliche n, T(n)=3n+1 für ungerade n.

| Fachname | Gegeben und tatsächlich nachgewiesen | Zugeordnetes Rätsel und Grenze |
|---|---|---|
| Collatz-Abbildung, Restklasse 1 modulo 4 – strikter Abstieg | Für k∈ℕ, k>0, T³(4k+1)=3k+1<4k+1. | [Collatz-Vermutung](../../Millennium/Collatz-Vermutung.md). Ein örtlicher Abstieg; keine Konvergenz für alle Startwerte. |
| Collatz-Abbildung, Restklasse 3 modulo 4 – strikter Anstieg | Für k∈ℕ gilt T²(4k+3)=6k+5>4k+3. | [Collatz-Vermutung](../../Millennium/Collatz-Vermutung.md). Anstieg ist möglich; weder Widerspruch zur Vermutung noch globaler Beweis. |
| Primzahlzwillinge – notwendige Mittelpunktsbedingung modulo 6 | Für m∈ℕ, m≥1, m−1 ungerade und m−1 sowie m+1 nicht durch 3 teilbar, gilt m≡0 (mod 6). Bei Primzahlzwillingen p,p+2 mit p>3 erfüllen die beiden Primzahlen diese Voraussetzungen. | [Primzahlzwillings-Vermutung](../../Millennium/Primzahlzwillinge.md) und [R-07](../../GroTeckRaetsel/R-07/README.md). Notwendig, nicht hinreichend; keine Unendlichkeitsaussage (Sonderpaar 3,5 ausgenommen). |
| Binomische Identität – Differenz von Quadraten | Für a,b∈ℤ gilt (a+b)²−(b−a)²=4ab. | [R-07](../../GroTeckRaetsel/R-07/README.md); algebraischer Suchanschluss an [ABC-Vermutung](../../Millennium/ABC-Vermutung.md), **kein** Nachweis ihrer Radikalschranke. |

Zusätzlich wurden schon neun Originaldeklarationen ohne `sorryAx` geprüft; vier fehlerhafte Deklarationen wurden separat korrigiert (also 9+4 über zwei Fassungen, nicht zwei unveränderte vollständige Dateien). Diese historische Prüfzahl wird nicht erneut als zwölf oder dreizehn neue Rätsellösungen gezählt.

## 2. Spiegelmitten – acht formal geprüfte Deklarationen

Für d₀=2, d₁=3, dₙ₊₂=dₙ+dₙ₊₁ und den ganzzahligen doppelten Mittelpunkt m=2M werden die positiven/negativen Zweige x₊(n)=m+2dₙ, x₋(n)=m−2dₙ betrachtet. Die skalierte Darstellung umfasst damit ganze und halbe Mitten. Die Raumteil-Aussagen nutzen c,v∈ℤ³ mit Punktspiegelung S_c(v)=2c−v.

| Fachname | Geprüfte Aussage | Anschluss |
|---|---|---|
| Positivität einer Fibonacci-artigen Folge | dₙ>0 für alle n∈ℕ | [R-03](../../GroTeckRaetsel/R-03/README.md) |
| Zentrierte lineare Rekursion zweiter Ordnung | x±(n+2)=x±(n)+x±(n+1)−m | [R-03](../../GroTeckRaetsel/R-03/README.md) |
| Algebraische Umkehrung einer affinen Addition | c=a+b−m ⇒ a=c−b+m; der andere Summand und m müssen gegeben sein | [R-04](../../GroTeckRaetsel/R-04/README.md), [U03](../../GroTeckRaetsel/U03/README.md); kein allgemeiner eindeutiger Rückweg oder Nachweis der kürzesten Weglänge |
| Spiegelpaar: Summen-, Differenz- und Produktidentität | x₊+x₋=2m; x₊−x₋=4dₙ; x₊x₋=m²−4dₙ² | [R-03](../../GroTeckRaetsel/R-03/README.md), [R-07](../../GroTeckRaetsel/R-07/README.md) |
| Proportionalität der zentrierten Kettenglieder | x±(n)≠m und (x±(n+1)−m)dₙ=(x±(n)−m)dₙ₊₁ | [R-03](../../GroTeckRaetsel/R-03/README.md) |
| Cassini-artige Fibonacci-Identität | dₙ₊₁²−dₙ₊₁dₙ−dₙ²=(−1)ⁿ⁺¹ | Fibonacci-/Goldener-Schnitt-Bezug; der allgemeine Grenzwert des Quotienten steht nicht als eigener formaler Lean-Satz im Prüfpaket |
| Fixpunkt einer Punktspiegelung | S_c(v)=v ⇔ v=c | [R-06](../../GroTeckRaetsel/R-06/README.md); keine Aussage zur tatsächlichen Kugel-Kopplung |
| Isometrie zum Spiegelzentrum (Erhaltung des quadrierten euklidischen Abstands) | ∑ᵢ(S_c(v)ᵢ−cᵢ)²=∑ᵢ(vᵢ−cᵢ)² | [R-06](../../GroTeckRaetsel/R-06/README.md). Bestimmte geometrische Invariante, keine komplette 3D-Netzwerk- oder Doppelhelix-Lösung. |

## 3. Einordnung in das bestehende Register

Die Originalfragen und die 101 überlappenden Registerpositionen bleiben unverändert. Kein neuer Rätselidentifikator wird erfunden. Der [Fachnamen-Katalog](Fachnamen/README.md), [Spiegelungs-Teilbeweise](Spiegelungs-Teilbeweise.md), [Rätselregister](../../GroTeckRaetsel/Raetselregister.md) und das [Forschungsregister](../../Forschungsregister.md) sind die öffentlichen Einstiege. Die vorhandenen offenen Fragen, einschließlich der allgemeinen Collatz-, Primzahlzwillings- und ABC-Vermutung, werden nicht als gelöst umgestellt. Die internen Originalquelltexte und Prüfprotokolle verbleiben in der Forschungsmappe; keine privaten Repositorys werden veröffentlicht.

