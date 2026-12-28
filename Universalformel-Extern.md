# Addon: Universalformel – externer Gegencheck

**Stand:** 29.12.2026  
**Zweck:** unabhängiger, kleiner Prüfpfad neben dem bestehenden Bestand.

## Was bleibt unverändert?

Die vorhandene Datei `GroUniversalformel.lean` und die bisherigen Forschungsnotizen werden nicht verändert. Das Addon importiert den vorhandenen Lean-Kern und ergänzt eine getrennte Vergleichsdatei: `UniversalformelExtern.lean`.

## Erste Vergleichsfrage: mathematische Optimierung

Die dokumentierte Form der Universalformel enthält unter anderem:

- `C = F(A,B)`: ein Ergebnis entsteht aus Eingaben und einer Regel.
- `C* = argmin K(C|A,B)` unter `C ∈ Z(A,B)`: unter zulässigen Kandidaten wird ein Kandidat mit minimalen Kosten gesucht.

In der Sprache endlicher Optimierung entspricht das strukturell einer zulässigen Kandidatenmenge und einer Zielfunktion, die auf dieser Menge minimiert wird.

Der vorhandene Lean-Kern enthält bereits den Satz `GroKleinsterExistiert`: Für eine endliche, nichtleere Liste von Kandidaten und eine natürliche Kostenfunktion existiert ein Kandidat mit minimalen Kosten.

## Was prüft das Addon?

1. Es importiert den vorhandenen Existenzsatz und stellt ihn in einem getrennten Namespace bereit.
2. Es prüft ein kleines endliches Beispiel mit den Kandidaten 5, 6 und 8.
3. Es zeigt formal, dass ein Minimum nicht eindeutig sein muss: Bei gleicher Kostenfunktion können 5 und 6 zugleich minimierende Kandidaten sein.

## Was ist damit ausdrücklich nicht bewiesen?

- keine automatische Auswahl der Regel `F`;
- keine universelle Definition der zulässigen Menge `Z`;
- keine universelle Kostenfunktion `K`;
- keine Eindeutigkeit des Ergebnisses;
- keine Lösung eines offenen Millennium-Problems;
- keine Behauptung, dass die strukturelle Ähnlichkeit mit Optimierung bereits mathematische Neuheit darstellt.

## Reproduzierbare Prüfung

Die Datei verwendet Lean 4.37.1 gemäß `lean-toolchain` und nur den Lean-Kern. Der vorhandene GitHub-Actions-Workflow prüft bei einem Pull Request die Lean-Dateien. Der tatsächliche Status ist erst nach Ausführung des Workflows bekannt.

## Nächster sinnvoller Schritt

Nach erfolgreichem Lauf kann ein weiterer externer Vergleich ergänzt werden – zum Beispiel Rekursion/Fibonacci oder Quersumme und Restklassen. Jeder Vergleich bekommt eine eigene Aussage und einen klaren Status: bewiesen, nur getestet oder offen.
