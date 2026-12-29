29.12.2026	GT-R02-23-DREHUNG-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Zwei-Drei-Kette → Goldener Schnitt → konstruiertes Fünfeck

Dennis Christian Großer  
ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

Originalimpuls 29.12.2026 23:43 MEZ: „ohne zwei keine drei oder drei keine zwei … rechne einfach weiter“. Anknüpfung [R-02-Originalentwurf](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/R-02/ENTWURF.md), [Original-Lean-Datei](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/R-02/GroFuenfeckModellB.lean) (ganzzahlige Teile, nicht reeller Grenzwert/Geometrie) und [Universalformel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/Universalformel.md). Neue Ausarbeitung durch Navi. Klassische Fibonacci-/Algebra-/Geometriemathematik; keine Neuheit gegenüber Fachliteratur behauptet.

## 1. Gegeben – gesucht – Formel
Gegeben: positive ganzzahlige Kette 2,3,5,8,13,… mit a_(n+2)=a_(n+1)+a_n. Gesucht: Verhältnis benachbarter Glieder und ob daraus **ein** regelmäßiges Fünfeck mathematisch konstruiert werden kann, ohne n=5 oder Winkel 72° vorauszusetzen. Nicht dass jede denkbare geometrische Anordnung automatisch ein Fünfeck wird.

Vorwärts T(a,b)=(b,a+b), rückwärts T⁻¹(a,b)=(b−a,a); in ℤ erhalten sich beide Glieder. Das lässt die paarweise Grundrelation explizit werden. Definiere r_n=b/a. Dann r_(n+1)=1+1/r_n. Der positive Fixpunkt löst φ²=φ+1, also φ=(1+√5)/2. Für r_n≥1 gilt |r_(n+1)−φ|=|r_n−φ|/(φ r_n)≤|r_n−φ|/φ. Der Start 3/2≥1; alle folgenden Verhältnisse sind ≥1. Da 1/φ<1, konvergieren sie gegen φ. Kein Grenzwert durch Festsetzen angenommen.

Direkt aus T ergibt sich die vorzeichenwechselnde Invariante:
I(a,b)=b²−ab−a²;
I(b,a+b)=(a+b)²−b(a+b)−b²=−I(a,b).
I(2,3)=−1, daher I(T^k(2,3))=(−1)^(k+1). Das ist Cassini in dieser Paarform. 13 Paare, Hin- und Rückweg sowie Vorzeichenwechsel exakt gegengeprüft; allgemeine Rechnung gilt ohne Aufzählung.

## 2. Die fehlende Brücke: eine reversible, normerhaltende Darstellung konstruieren

**Gewählter Konstruktionsschritt:** Nutze den aus der Kette erhaltenen Koeffizienten φ in einer neuen Zweier-Rekursion, deren Determinante 1 ist:
R(x,y)=(y,φy−x), R⁻¹(u,v)=(φu−v,u).
Das ist nicht mehr dieselbe Fibonacci-Addition T, sondern ein abgeleitetes, ausdrücklich gewähltes algebraisches Drehmodell.
Matrix R=[[0,1],[-1,φ]]. det R=1, Spur φ. Die charakteristische Gleichung lautet R²−φR+I=0; direkt durch Multiplikation nachprüfbar.

Setze ausschließlich φ²=φ+1 und R²=φR−I ein:
- R³=φR−φI.
- R⁴=R−φI.
- R⁵=−I.
- R¹⁰=I.

Hier wird **keine Zahl 5 oder Winkelgröße als Ziel eingesetzt**. Sie erscheint bei der algebraischen Potenzrechnung. Die Exaktprobe mit Koeffizienten u+vφ bestätigt, dass R¹…R⁹ ≠ I; Ordnung 10. Für v≠0 ist damit R⁵v=−v. R² besitzt Ordnung 5. Auf dem reellen Paarraum kann für v≠0 keine echte positive Teilperiode von 5 auftreten: Teiler der Primzahl 5 sind 1 und 5; die Matrix R²−I hat Determinante 4−φ²>0 (da φ<2), also keinen von null verschiedenen Fixpunkt.

Die quadratische Form Q(x,y)=x²−φxy+y² ist positiv definit, weil Q=(x−φy/2)²+(1−φ²/4)y² und 0<φ<2. Einsetzen ergibt Q(R(x,y))=Q(x,y). Sie erzeugt eine euklidische Darstellung per linearer Koordinatentransformation (x−φy/2, √(1−φ²/4)y). In dieser Darstellung ist R eine orientierungserhaltende Isometrie, mithin eine Drehung. R² ist eine Drehung der Ordnung 5. Die Bahn jedes vom Ursprung verschiedenen Punktes unter R² besteht aus fünf gleichmäßig auf einem Kreis verteilten Punkten: regelmäßiges Fünfeck (in ursprünglichen Koordinaten allgemein Ellipse/linear verzerrtes Fünfeck).

Die beiden komplexen Eigenwerte z lösen z²−φz+1=0 und haben Betrag 1. Aus φ=z+z⁻¹ und φ²−φ−1=0 folgt
z⁴−z³+z²−z+1=0;
Multiplikation mit z+1 ergibt z⁵+1=0. z≠−1; daher z Ordnung 10, z² Ordnung 5. Die Winkel ergeben sich danach aus der Drehung: Spur φ>0, somit ±36° und bei Doppelschritt ±72°. Innenwinkel des regelmäßigen Fünfecks 108°, nicht 72°.

**Ergebnis [P/M]:** Eine algebraische Konstruktion eines regelmäßigen Fünfecks aus dem Ketten-Grenzwert unter explizit gewählter reeller/komplexer Drehdarstellung ist hergeleitet, ohne eine Fünfeck-Winkelgleichung vorzugeben. Die Auswahl des neuen Schritts R und der euklidischen Darstellung bleibt der zusätzliche Modellbezug. Die Zahlenkette allein erzwingt nicht jede physische räumliche Anordnung; keine abschließende fachliche Abnahme der allgemeinen Frage UP-O-10/Modell B behauptet.

## 3. Tatsächlicher Prüfstand
[Exaktprogramm](ZweiDrei-Drehung.mjs) · [Ergebnisse](ZweiDrei-Drehung-Ergebnisse.json). JS-Ausführung erfolgreich. Die Koeffizienten u+vφ sind kleine ganze Zahlpaare; Multiplikation reduziert exakt mit φ²=φ+1, kein numerisches Runden in den Matrixbeweisen. Acht Assertions/Kontrollgruppen, darunter R^5, R^10, minimale Ordnung, quadratische Form, fünf verschiedene Bahnvektoren, Determinante und Paarinverse/Cassini. Verhältniswerte nur illustrative Dezimalzahlen. Keine neue Lean-Ausführung; algebraische Herleitung mit vollständigen Schritten oben. Original-R-02-Datei bleibt unangetastet.

29.12.2026	GT-R02-23-DREHUNG-2912	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Algebraisch konstruiert, lokal exakt geprüft; öffentlich freigegebene Teillösung

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.
