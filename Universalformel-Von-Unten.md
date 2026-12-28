# Universalformel von unten nach oben

**Stand:** 29.12.2026  
**Arbeitszweig:** `addon/universalformel-von-unten`

## Ziel

Die Universalformel wird nicht nur von oben geprüft, sondern aus kleinen Schichten neu zusammengesetzt. Jede Schicht verwendet nur bereits eingeführte Bausteine. Die Lean-Datei `UniversalformelVonUnten.lean` ist unabhängig von `GroUniversalformel.lean`.

## Schichten

| Stufe | Baustein | Technische Arbeitsfassung |
|---:|---|---|
| 0 | Anfang | natürliche Zahlen, 0, Nachfolger |
| 1 | Unterschied | Verschiedenheit zweier Zahlen und gerichtete Subtraktion |
| 2 | Bezug | geordnetes Paar zweier Zahlen |
| 3 | Änderung | Übergang/Funktion von einem Zustand zu einem neuen |
| 4 | Ordnung | kleiner-gleich auf natürlichen Zahlen |
| 5 | Regel/Ergebnis | Regel (F : Nat → Nat → Nat), Ergebnis (F(A,B)) |
| 6 | Zulässigkeit/Kosten | endliche Liste zulässiger Regeln und Kostenfunktion |
| 7 | Minimum | Minimum einer endlichen, nichtleeren Kandidatenliste |
| 8 | Zusammensetzung | Auswahl einer kostenminimalen zulässigen Regel und ihr Ergebnis |
| 9 | Beispiel | Auswahl zwischen Addition und Multiplikation mit ausdrücklich festgelegter Beispielkostenfunktion |

## Vorläufige Übersetzungen

Die Begriffe Unterschied, Bezug, Änderung und Ordnung sind hier technische Arbeitsübersetzungen. Insbesondere bedeutet `Bezug` in dieser Datei ein geordnetes Zahlenpaar. Das ist eine prüfbare Modellentscheidung, aber noch keine Behauptung, dass damit Dennis' vollständiger Begriff des Bezugs getroffen ist.

Ebenso ist `Abstand a b = a - b` gerichtet und nicht symmetrisch. Das bleibt bei späteren Verallgemeinerungen sichtbar.

## Was die obere Schicht zeigt

Für eine endliche, nichtleere Liste vorgegebener Regeln und eine natürliche Kostenfunktion existiert eine Regel mit minimalen Kosten. Das ausgewählte Ergebnis ist anschließend die Anwendung dieser Regel auf die Eingaben.

Nicht gezeigt wird:
- wie zulässige Regeln automatisch gefunden werden;
- wie eine universelle Kostenfunktion entsteht;
- dass die Auswahl unabhängig von der gewählten Kostenfunktion ist;
- dass die technischen Arbeitsübersetzungen die endgültige Begriffsordnung abbilden;
- eine Lösung offener mathematischer Probleme.

## Prüfreihenfolge

1. Jede Stufe einzeln mit Lean kompilieren.
2. Voraussetzungen und Definitionen kontrollieren.
3. Erst danach die nächste Stufe aufbauen.
4. Anschließend die untere Konstruktion mit `GroUniversalformel.lean` vergleichen.
5. Unterschiede dokumentieren; Originaldateien nicht überschreiben.

Ein grüner Lean-Lauf bestätigt nur die konkret formalisierten Aussagen dieser Datei. Die mathematische und begriffliche Einordnung bleibt eine eigene Prüfung.
