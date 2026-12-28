# Universalformel von unten nach oben

**Stand:** 29.12.2026  
**Arbeitszweig:** `addon/universalformel-extern`

## Ziel

Die Universalformel soll nicht nur von oben geprüft werden. Der Aufbau wird in kleinen Schichten rekonstruiert: Jede Schicht verwendet nur bereits eingeführte Bausteine. Die neue Lean-Datei `UniversalformelVonUnten.lean` ist dafür unabhängig von `GroUniversalformel.lean`.

## Schichten und Status

| Stufe | Baustein | Technische Arbeitsfassung | Status |
|---:|---|---|---|
| 0 | Anfang | natürliche Zahlen, 0, Nachfolger | formalisiert |
| 1 | Unterschied | Verschiedenheit zweier Zahlen und gerichtete Subtraktion | formalisiert |
| 2 | Bezug | geordnetes Paar zweier Zahlen | formalisiert |
| 3 | Änderung | Übergang/Funktion von einem Zustand zu einem neuen | formalisiert |
| 4 | Ordnung | Relation kleiner-gleich auf natürlichen Zahlen | formalisiert |
| 5 | Regel/Ergebnis | Regel (F : Nat → Nat → Nat), Ergebnis (F(A,B)) | formalisiert |
| 6 | Zulässigkeit/Kosten | endliche Liste zulässiger Regeln und Kostenfunktion | formalisiert |
| 7 | Minimum | Minimum einer endlichen, nichtleeren Kandidatenliste | als allgemeiner Lean-Satz formuliert |
| 8 | Zusammensetzung | Auswahl einer kostenminimalen zulässigen Regel und ihr Ergebnis | als Lean-Satz formuliert |
| 9 | Beispiel | Auswahl zwischen Addition und Multiplikation mit ausdrücklich festgelegter Beispielkostenfunktion | endliche Probe |

## Wichtige Grenze der Übersetzung

Die Begriffe Unterschied, Bezug, Änderung und Ordnung sind hier vorläufig technisch übersetzt. Insbesondere bedeutet `Bezug` in dieser Datei ein geordnetes Zahlenpaar. Das ist eine prüfbare Modellentscheidung, aber noch keine Behauptung, dass damit Dennis' vollständiger Begriff des Bezugs getroffen ist.

Ebenso ist `Abstand a b = a - b` gerichtet und nicht symmetrisch. Das muss bei späteren Verallgemeinerungen sichtbar bleiben.

## Was die obere Schicht tatsächlich zeigt

Für eine endliche, nichtleere Liste vorgegebener Regeln und eine natürliche Kostenfunktion existiert eine Regel mit minimalen Kosten. Das ausgewählte Ergebnis ist anschließend die Anwendung dieser Regel auf die Eingaben.

Nicht gezeigt wird:
- wie die zulässigen Regeln automatisch gefunden werden;
- wie eine universelle Kostenfunktion entsteht;
- dass die Auswahl unabhängig von der gewählten Kostenfunktion ist;
- dass die technischen Arbeitsübersetzungen die endgültige Begriffsordnung abbilden;
- eine Lösung offener mathematischer Probleme.

## Prüfreihenfolge

1. Jede Stufe einzeln mit Lean kompilieren.
2. Bei jeder Stufe ihre Voraussetzungen und Definitionen kontrollieren.
3. Erst danach die nächste Stufe aufbauen.
4. Anschließend die untere Konstruktion mit `GroUniversalformel.lean` vergleichen.
5. Unterschiede dokumentieren; Originaldateien nicht überschreiben.

Ein grüner Lean-Lauf bestätigt nur die konkret formalisierten Aussagen in dieser Datei. Die mathematische und begriffliche Einordnung bleibt eine eigene Prüfung.
