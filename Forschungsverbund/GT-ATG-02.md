# GT-ATG-02 · Exaktes Ergebnis trotz lokalem Informationsverlust

31.12.2026 · Dennis Christian Großer · GroTeck KiBi Spezial · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)  
Forschungsimpuls Dennis, Formalisierung und Gegenprobe mit ChatGPT. Anschluss an [GT-ATG-01](GT-ATG-01.md).

## Was soll erhalten bleiben?

Für zwei unabhängige Kanten AB und BC steht an A der Index x, an C der Index z und an B das Paar (i,j). In der Standardbasis hat das Kantenprodukt den Koeffizienten [x=i]·[j=z]. Die Klammer gibt eins für wahr und null für falsch. B liest für den Ausgang y den Eintrag (y,y). Die Endpunkte bleiben unverändert.

| Eingangsindizes an B | Beitrag am Ausgang |
|---|---|
| 00 | 000 |
| 01 | Nullvektor |
| 10 | Nullvektor |
| 11 | 111 |

Das Resultat ist die Summe der beiden Basisvektoren 000 und 111. Die Tabelle beschreibt lineare Beiträge, keine Wahrscheinlichkeiten. Für beliebige endliche Indexmengen ergibt sich entsprechend der gemeinsame Diagonaltensor. Bei d möglichen Werten liefert die Konstruktion mit den beiden kürzesten Seiten den Aufwand (a+b)·log₂(d). Diese Kosteninterpretation folgt aus der [Definition der gewichteten Drahtlänge](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex).

## Fünf Prüfaussagen in [GroATG02.lean](../GroATG02.lean)

| Satz | Reichweite |
|---|---|
| linear | Die Diagonalentnahme respektiert ganzzahlige Linearkombinationen. |
| exakt | [x=y]·[y=z] ist der gewünschte Koeffizient für jede Indexmenge mit entscheidbarer Gleichheit. |
| andereMitte | Auch die beiden anderen Wahlen der Mitte liefern dasselbe Ziel. |
| verlust | Die Nullmatrix und eine Matrix mit Einsen nur außerhalb der Diagonale liefern für zwei Indexwerte dasselbe Ergebnis. |
| rueckweg | Bei sortierten natürlichen Seiten ist das Minimum der drei Paarsummen gleich Umfang minus längste Seite. Die obere Schranke von GT-ATG-01 wird genau bei drei gleichen Seiten erreicht. |

Der Rückweg betrifft zwei verschiedene Aufgaben. Für die Kosten genügt zusätzlich zum Umfang die längste Seite. Für die ursprüngliche lokale Matrix fehlen nach der Abbildung die Einträge außerhalb der Diagonale. Zieltreue und Wiederherstellbarkeit müssen deshalb getrennt geprüft werden.

## Prüfnachweis

[GitHub Actions 158](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52960647760) erfolgreich, Commit 39976480e710a573fb02a5928d62d85f0546e201. Job 163972429918 protokolliert alle fünf Aussagen ohne sorryAx. linear ist axiomfrei, exakt und andereMitte verwenden propext, verlust zusätzlich Quot.sound, rueckweg zudem Classical.choice.

Unabhängige Kontrolle mit expliziter Matrixmultiplikation für d=1 bis 8. Alle 1 296 Ausgangskoeffizienten stimmten. Die letzte Spalte zählt die vollständig verworfenen Eingangskoordinaten.

```python
from itertools import product
for d in range(1, 9):
    I = range(d)
    pairs = list(product(I, repeat=2))
    M = [[int(i == j == y) for i,j in pairs] for y in I]
    for x,z in pairs:
        edges = [int(x == i)*int(j == z) for i,j in pairs]
        for y in I:
            v = sum(a*b for a,b in zip(M[y], edges))
            assert v == int(x == y == z)
    assert sum(any(col) for col in zip(*M)) == d
    print(d, d**3, d*d-d)
```

## Grenze

Lean prüft hier die ganzzahligen Koordinatenformeln und die Kostenidentität. Die Zuordnung zum Tensorprodukt erfolgt oben in Standardbasen. Weder die asymptotische Untergrenze noch die Optimalität über beliebige Netzwerke wurde formalisiert. Kein Fehlernachweis gegen OpenAI und kein Anspruch auf Neuheit.
