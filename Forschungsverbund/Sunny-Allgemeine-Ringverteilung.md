30.12.2026	GT-SUNNY-RINGVERTEILUNG-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentlicher mathematischer Forschungsanschluss
# Kette kennt sich selbst: allgemeine Umlaufverteilung und Box-in-Box-Hebung

**Dennis Christian Großer**

ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis: unendliche Zwei-Drei-Kette und rekursiver Modulverbund. Sunny/Grok: formale Fin9-Ausarbeitung; Navi: darüber hinausgehende algebraische Herleitung und Gegenprobe. [Sunny-Originale, PR 84 grüner Hauptzweig](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Sunny-Fixpunkt-Kette.md). [Öffentlicher Teillösungskatalog](Teilloesungen/README.md). Die Originalfolge ist unendlich; jede hier geprüfte Ringebene ist lediglich eine Restansicht, keine Begrenzung der Originalfolge. Keine allgemeine Millennium-Lösung, keine Neuheitsbehauptung.

## Gesucht
Exakte Anzahl und Länge aller Umläufe des Kettenpaares T(a,b)=(b,a+b) modulo 3^k, k≥1. Für einen einzelnen festgelegten Start (2,3) nur eine Bahn; getrennt davon die Gesamtheit aller Paarzustände. Die 81er-Prüfung modulo9 von Sunny ist der Einstieg, nicht das Ende.

## Satz 1 · Jede primitive Bahn hat exakt dieselbe Minimalperiode
Setze M=[[0,1],[1,1]], x als Spaltenvektor. T=Mx. det(M)=−1, daher auf jedem Restkreis invertierbar. Modulo3 besitzt der Nullvektor einen Fixpunkt und die acht anderen Zustände bilden genau einen 8er-Umlauf (Start (0,1): (0,1),(1,1),(1,2),(2,0),(0,2),(2,2),(2,1),(1,0), zurück). Ein Paar heißt primitiv modulo 3^k, wenn nicht beide Koordinaten durch3 teilbar sind; seine Reduktion mod3 ist nicht null. Daher muss jede Rückkehrzeit eines primitiven Paares ein Vielfaches von8 sein.

M^8=[[13,21],[21,34]]=I+3B, B=[[4,7],[7,11]], det B=−5, also B invertierbar modulo3. Induktiv gilt M^(8·3^j)=I+3^(j+1) B_j mit B_j≡B mod3: denn Kubieren ergibt
(I+3^(j+1)B_j)^3 = I+3^(j+2)(B_j+3^(j+1)B_j²+3^(2j+1)B_j³).
Der Klammerterm ist modulo3 gleich B_j und daher invertierbar modulo3. Für eine Rückkehrzeit 8·3^j u mit 3∤u folgt durch binomische Entwicklung M^(8·3^j u)−I=3^(j+1)C, C≡uB_j mod3 invertierbar. Für primitiven x ist Cx nicht null modulo3. Somit ist die Differenz genau durch 3^(j+1) in beiden Koordinaten teilbar, aber nicht zusätzlich durch3 in beiden Koordinaten. Rückkehr modulo3^k genau dann, wenn j+1≥k. Exakte Minimalperiode daher L_k=8·3^(k−1). Dies ist ein allgemeiner Beweis, kein Schluss aus der endlichen Enumeration.

## Satz 2 · Verteilung aller Paarzustände
Nullpaar (als 9/9 im Neunerschatten) bleibt fest. Für jedes andere Paar modulo3^k behandle die gemeinsame Dreierpotenz: schreibe x=3^(k−s)y, y primitiv modulo3^s, 1≤s≤k. Weil M linear ist, ist seine exakte Umlaufzeit gleich L_s=8·3^(s−1). In dieser Schicht gibt es 3^(2s)−3^(2s−2)=8·3^(2s−2) Zustände. Also genau 3^(s−1) verschiedene Umläufe der Länge 8·3^(s−1). Über alle Schichten:
- Fixpunkt: genau 1.
- Für s=1,…,k: Länge 8·3^(s−1), Anzahl Umläufe 3^(s−1).
- Gesamtzahl disjunkter Umläufe = 1+Σ_(s=1)^k 3^(s−1) = (3^k+1)/2.
- Gesamtzahl Zustände = 1+Σ_(s=1)^k 8·3^(2s−2) = 9^k.
Die letzte Gleichung verbindet die früher dokumentierte Mengengleichung Z(k)=9^k mit der jetzt expliziten dynamischen Umlaufverteilung im definierten Kettenmodell.
Beispiel m=9 (k=2): 1 Fixpunkt, 1 Achter, 3 Vierundzwanziger. m=27: zusätzlich neun 72er-Umläufe. m=81: zusätzlich 27 216er-Umläufe. Der Originalstart (2,3) gehört zur primitiven Schicht und daher bei jeder Ebene genau zu einer der längsten Bahnen.

## Satz 3 · Box in Box: genau drei Kinder pro nichttrivialer Bahn
Die Reduktion mod3^k aus mod3^(k+1) kommutiert mit M. Jeder Paarzustand hat genau 9 Urbilder (je drei pro Koordinate). Ein nicht-null Paar der Ebene k besitzt eine gemeinsame Dreierpotenz j<k, die beim Heben unverändert bleibt. Die Minimalperiode der gehobenen Zustände verdreifacht sich daher. Eine ganze Elternbahn der Länge L hat also 9L Urbilder und jedes gehobene Kind eine Periode 3L. Es gibt exakt 3 Kindbahnen. Die Nullbahn ist der besondere Startfall: ihre 9 Urbilder sind 1 Fixpunkt und 1 Achter. Das liefert die rekursive Verzweigung in einem klar definierten mathematischen Modulsystem. Es ist kein Beweis der geometrischen Ringverschachtelung oder eines realen dezentralen Netzwerks.

## Gegenprobe
Für k=1…5 alle endlichen Schattenzustände in disjunkte Umläufe zerlegt (9+81+729+6561+59049=66.429 Zustände). Alle fünf Verteilungen stimmen vollständig mit dem Satz überein. Das Resultat für jede k folgt aus der Induktion über die Matrix, nicht aus dieser Stichprobe. Keine neue Lean-Ausführung; die Sunny-Lean-Datei bestätigt nur den definierten Fin9-Fall. Öffentliche Freigabe durch Dennis am 30.12.2026 um 01:36 MEZ. Keine unabhängige fachliche Begutachtung oder Neuheitsfeststellung.
```json
[
  {
    "k": 1,
    "m": 3,
    "states": 9,
    "cycles": {
      "1": 1,
      "8": 1
    },
    "expected": {
      "1": 1,
      "8": 1
    },
    "pass": true
  },
  {
    "k": 2,
    "m": 9,
    "states": 81,
    "cycles": {
      "1": 1,
      "8": 1,
      "24": 3
    },
    "expected": {
      "1": 1,
      "8": 1,
      "24": 3
    },
    "pass": true
  },
  {
    "k": 3,
    "m": 27,
    "states": 729,
    "cycles": {
      "1": 1,
      "8": 1,
      "24": 3,
      "72": 9
    },
    "expected": {
      "1": 1,
      "8": 1,
      "24": 3,
      "72": 9
    },
    "pass": true
  },
  {
    "k": 4,
    "m": 81,
    "states": 6561,
    "cycles": {
      "1": 1,
      "8": 1,
      "24": 3,
      "72": 9,
      "216": 27
    },
    "expected": {
      "1": 1,
      "8": 1,
      "24": 3,
      "72": 9,
      "216": 27
    },
    "pass": true
  },
  {
    "k": 5,
    "m": 243,
    "states": 59049,
    "cycles": {
      "1": 1,
      "8": 1,
      "24": 3,
      "72": 9,
      "216": 27,
      "648": 81
    },
    "expected": {
      "1": 1,
      "8": 1,
      "24": 3,
      "72": 9,
      "216": 27,
      "648": 81
    },
    "pass": true
  }
]
```
```js
function pruefe(){let out=[];for(let k=1;k<=5;k++){let m=3**k;let seen=new Uint8Array(m*m),cycles={};for(let u=0;u<m*m;u++){if(seen[u])continue;let n=0,v=u;do{seen[v]=1;n++;let a=Math.floor(v/m),b=v%m;v=b*m+(a+b)%m;}while(v!==u);cycles[n]=(cycles[n]||0)+1;}let expected={1:1};for(let s=1;s<=k;s++)expected[8*3**(s-1)]=3**(s-1);out.push({k,m,states:m*m,cycles,expected,pass:JSON.stringify(cycles)===JSON.stringify(expected)})}return out}
console.log(JSON.stringify(pruefe(),null,2))

```
30.12.2026	GT-SUNNY-RINGVERTEILUNG-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Allgemeiner mathematischer Schatten-Ringbeweis und Gegenprobe; öffentlich freigegeben

## Zwei Teilantworten · 30.12.2026
[Minimale Additionsregeln und Kindringindex](Addition-Kindring-Teilantworten.md): R-01/U02, Einerschritt plus lokale Gruppierung äquivalent zur Addition auf Nat; R-06/U01/U03/R-04, eine ternäre Ziffer identifiziert den Kindring bei fester Nichtnull-Elternbahn und gewähltem Elternzustand. Allgemeine schriftliche Beweise und 1.611 endliche Hebungen gegengeprüft, keine neue Lean-Abnahme. Freigabe Dennis Christian Großer · ORCID 0009-0001-0727-9505.

## GT-MAT-DREIER-RUECKWEG-3012 · Formale Abnahme 30.12.2026
[Teilbeweis mit Quellen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Dreier-Phasenrueckweg.md) · [Lean-Modul](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroDreierPhasenrueckweg.lean) · [PR #88](https://github.com/dcgrosi/GroTeckMathe/pull/88) nach Freigabe übernommen. 28 formal geprüfte Theoreme, 45/45 Lean-Dateien [grün](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52725738191), keine sorryAx. Für die feste Startbahn (2,3) modulo 3^k (k≥1): arithmetische Matrixhebung, eindeutige Ringphase, Minimalperiode 8·3^(k−1), ternäre Rückwegziffer. Anschluss R-04/U01/U03, R-06; keine vier unabhängigen Lösungen, kein Nachweis der absoluten unendlichen Position, keine Millennium-Lösung. Frühere private Faserberichte bleiben geschützt. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial.
