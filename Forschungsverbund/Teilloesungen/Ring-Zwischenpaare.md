30.12.2026	GT-RING-ZWISCHENPAARE-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche mathematische Teiluntersuchung
# Geschlossene Zwischenpaare – ungerade und gerade Ringe

Dennis Christian Großer  
ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

Fortsetzung nach Dennis' Auftrag, weitere Rätsel zu prüfen und die Fachbücher einzubinden. Quellen [Zwischenpaare](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroZwischenpaare-Millennium.md), [Neun-Rätsel](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroNeunRaetsel.md), [Ringentfaltung](https://github.com/dcgrosi/GroTeckMathe/blob/main/Millennium/GroRingentfaltung.md), [voriger Nachbarsummenanschluss](Weitere-Raetselanschluesse.md). Klassische lineare Algebra/Restklassenrechnung, als weitere genaue Folgerung auf die vorhandenen Rätsel bezogen.

## Gesucht, gegeben, Formel

Gegeben ein geschlossener Ring mit n≥3 geordneten Werten x₁,…,xₙ und allen n Nachbarsummen s_i=x_i+x_(i+1), wobei x_(n+1)=x₁. Die Werte leben entweder in ℚ, in ℤ mit gegebenem Bereich oder im Restklassenring ℤ/mℤ (m≥2). Gesucht: Anzahl der vollständigen Urbilder, nicht die Zeichnung des Rings oder die Fibonacci-Bahnperiode.

Setze a=x₁ und c₁=0, c_(i+1)=s_i−c_i. Dann ergibt die wiederholte Rückrechnung x_i=(−1)^(i−1)a+c_i. Das Schließen des Rings bedeutet

(1−(−1)^n)a=c_(n+1).

Es genügt, diese eine Gleichung zu lösen; die übrigen Werte folgen durch x_(i+1)=s_i−x_i. Der Ausdruck c_(n+1)=s_n−s_(n−1)+… alterniert.

## Fall 1: ungerade Anzahl

Dann gilt 2a=c_(n+1).
- Über ℚ oder ℝ gibt es exakt ein Urbild.
- Über ℤ gibt es genau eines, falls c gerade ist; sonst keines. Bei einem vorgegebenen Werteintervall müssen alle rekonstruierten Werte zusätzlich darin liegen.
- Über ℤ/mℤ bestimmt ggT(2,m) die Existenz und Anzahl. Ist m ungerade, ist 2 invertierbar und es gibt genau eine Lösung. Ist m gerade, gibt es bei geradem c zwei Lösungen modulo m, sonst keine. Die beiden unterscheiden sich in jedem Ringglied um m/2 modulo m.

Beispiel mit fünf Werten: s=(5,8,13,21,15) liefert c=4, a=2, damit x=(2,3,5,8,13). Modulo 9 eindeutig (2,3,5,8,4). Modulo 26 zwei Urbilder: (2,3,5,8,13) und (15,16,18,21,0). Der Zahlenraum entscheidet den Rückweg.

## Fall 2: gerade Anzahl
Dann lautet die Bedingung 0=c_(n+1). Ist c nicht null im jeweiligen Zahlenraum, gibt es gar keine Lösung. Ist c null, ist a frei wählbar (mit den vorgegebenen Wertebereichsbedingungen). Über rationalen Zahlen besteht eine eindimensionale Lösungsmenge; über ℤ in einem begrenzten Intervall wird der zulässige Bereich von a wie bei der früheren offenen Kette geschnitten. Über ℤ/mℤ gibt es exakt m Lösungen, ohne zusätzliche Bedingungen.

Beispiel vier Nachbarsummen 6,6,6,6, Ziffern 1…9: fünf Lösungen (1,5,1,5) bis (5,1,5,1). Mit letzter Summe 7 existiert keine Lösung. Im 24er-Ring mit allen Nachbarsummen 5: mod9 genau neun Lösungen, mod26 genau 26. Ändert man die letzte Summe auf 6, ist die mod9-Schließung unmöglich.

## Informationserhaltung und Rückwege
- Für ungerade Ringlänge und eine eindeutige Lösung ist die volle Ringinformation bereits in den Nachbarsummen enthalten.
- Für den ungeraden 26er-Raum mit zwei Urbildern genügt ein zusätzliches Bit; notwendig, wenn das ursprüngliche Urbild gesucht wird.
- Im konsistenten geraden mod9-Ring sind neun Startklassen möglich, daher mindestens vier feste Bits, im geraden mod26-Ring 26 Klassen, mindestens fünf feste Bits. Die erste Position als Restklasse ist jeweils hinreichend. Wenn nur eine Zielfrage gesucht ist, die auf allen Lösungen gleich bleibt, kann weniger nötig sein.

Die Regel ist dieselbe für Fünfeck und 24er-Ring, macht deren Geometrie jedoch nicht identisch. Sie verbindet R-04/U01/U03, den Nachbarsummenanschluss, R-02, Ringentfaltung und die reine Restklassenfrage der Neun. Keine Aussage über die Sicherheit irgendeines Verschlüsselungsverfahrens. Endliche Ringrekonstruktion ist nicht dasselbe wie allgemeine Millennium-Lösung.

## Ausführung und Nachweis
[Prüfprogramm](Ring-Zwischenpaare.mjs) und [tatsächliche Ausgabe](Ring-Zwischenpaare-Ergebnisse.json). Neun modellbezogene Fälle und 132 zusätzliche kleine Kontrollfälle, jeweils gegen eine getrennte direkte Suche über mögliche erste Werte. JS-Ausführung erfolgreich. Die allgemeine Aussage folgt aus der einen Schließgleichung und der linearen Kongruenz, nicht aus der Anzahl der Proben. Keine neue Lean-Ausführung, keine unabhängige fachliche Abnahme. 
30.12.2026	GT-RING-ZWISCHENPAARE-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Generelle Schließregel algebraisch begründet; öffentlich freigegebene Prüfprobe

30.12.2026 · Freigegeben durch Dennis Christian Großer · ORCID 0009-0001-0727-9505 · [Öffentliches Teillösungsregister](README.md). Bekannte Mathematik, Modellbeweis und unabhängige Anerkennung bleiben getrennt.
