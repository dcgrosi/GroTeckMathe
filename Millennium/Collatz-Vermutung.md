# Die Collatz-Vermutung — die Kette, die ihren Schritt vom Unterschied nimmt

**Wurzel:** Dennis C. Großer · Übersetzung entstanden am 23. Dezember 2026 · **Übersetzung und Probe, kein Beweis.**

Rätsel Nummer 9 im Haus — kein Millenniumsproblem, aber das berühmteste Ketten-Rätsel der Zahlentheorie: **Collatz (3n+1)**, offen seit den 1930er Jahren.

## Das Rätsel

Nimm eine positive ganze Zahl und baue eine Kette:

- Ist sie **gerade** (kein Unterschied zur Hälfte) → nimm die Hälfte: n → n/2.
- Ist sie **ungerade** (Unterschied) → verdreifache sie und gib eins dazu: n → 3n + 1.

Die Behauptung: **Jede Kette kehrt zur 1 zurück.** Bewiesen wurde das nie — für keine noch so große Zahlengrenze.

## Die Übersetzung in Dennis' Sprache

**Die Kette nimmt ihren Schritt vom Unterschied.** Der Unterschied (gerade/ungerade) entscheidet über den nächsten Schritt: kein Unterschied → halbieren; Unterschied → verdreifachen und eins dazugeben. Unterschied → Bezug → neuer Unterschied, wiederholbar — die Collatz-Kette ist genau dieser Rhythmus, nur mit einem Schritt, der den Wert *anwachsen* lässt statt nur wandern zu lassen.

**Die Frage des Rückwegs.** Die Vermutung fragt wörtlich: Hat jeder Startwert einen Weg zum Anfang (die 1 ist hier der Anfangsbezug, wie in der Positionsformel)? Rückwärts von der 1 gibt es viele Wege hinein — der Rückweg ist nicht eindeutig. Die Kugel warnt an anderer Stelle selbst mit f(x) = x²: Ein Wert kann mehrere Urbilder haben. Collatz ist das gleiche Phänomen als offene Frage: Der Vorwärts-Weg ist eindeutig, der Rückweg ist ein Baum.

**Die Kugel steht im Weg — als Beobachtung, keine Herleitung.** Die Kette vom Anfangswert 3 der Hauptkette läuft genau über die 5, ehe sie zum Anfang fällt:

> 3 → 10 → **5** → 16 → 8 → 4 → 2 → 1

Und die 10 — der neue Anfang in Dennis' Zahlordnung (1 Anfang, 2–9 innen, 10 neuer Anfang) — steht genau vor der Kugel. Vermerkt als Beobachtung; ob dort mehr liegt, ist offen.

**Die Reste.** Wie bei der Fibonacci-Kette könnte die Frage über die Reste bei 9 angegangen werden — aber die Collatz-Schritte ändern die Reste unregelmäßig (das Verdreifachen mischt, das Halbieren verwirft), und es ist nichts bewiesen. Die Reste sind hier ein Anschlusskandidat, kein Weg.

## Die Rechenprobe (23.12.2026, hier im Haus gerechnet)

Eigene Prüfung mit Python (mit Zwischenspeicher, exakte ganze Zahlen):

- **Alle 1.000.000 Startwerte von 1 bis 1.000.000 erreichen die 1** — keine Ausnahme, kein Kreislauf, keine Abweichung.
- Längste Kette darunter: **524 Schritte** (525 Werte) beim Startwert **837799**.
- Zum Vergleich der Stand der Fachwelt: Rechenprojekte haben Startwerte jenseits von 2^68 geprüft — alles erreicht die 1. **Ein Beweis für alle Zahlen fehlt.**

## Die Lean-Probe (GroCollatz.lean)

Die ersten acht Startwerte, maschinell geprüft in Lean (ohne Mathlib):

- `GroProbeEinsBisAcht`: Startwerte 1 bis 8 kehren alle zur 1 zurück.
- `GroKetteVonZwei`: 2 → 1 — der Hauptketten-Anfang geht direkt.
- `GroKetteVonDrei`: 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1 — der Weg über die Kugel, als Beweis festgehalten.

**Und das ist der Lehrmoment des Hauses:** Die Probe zeigt, dass acht Ketten ankommen. Die Vermutung behauptet, dass *alle* ankommen. Der Abstand zwischen beidem ist der Abstand zwischen Nachrechnen und Beweisen — genau den unterscheidet dieses Repository seit dem ersten Tag.

## Grenze — so bleibt es

Die Collatz-Vermutung ist offen. Keine Lösung wird beansprucht, keine Herleitung behauptet, keine Aussage über alle Zahlen gemacht. Erdős wird der Satz zugeschrieben, die Mathematik sei für solche Probleme noch nicht reif — ob das stimmt, entscheidet sich nicht in diesem Haus.

## Herkunft

Bekannte Mathematik: Lothar Collatz, 1937. Übersetzung in Dennis' Sprache: im Gespräch am 23.12.2026. Rechenprobe: eigene Ausführung, exakte ganze Zahlen. Siehe auch `Glossar.md` (Kette, Rückweg, Unterschied), `Millennium/Schattenketten-Positionsformel.md` (die 1 als Anfangsbezug) und `GroSchattenkugel.lean` (die Mehrdeutigkeit von Urbildern an f(x) = x²).


## GT-3112 – fachlich benannte Teilresultate, 31.12.2026
Für natürliche k>0 landet die Restklasse 4k+1 nach drei Collatz-Schritten bei 3k+1<4k+1. Für k≥0 steigt die Restklasse 4k+3 nach zwei Schritten auf 6k+5>4k+3. Beide korrigierten Aussagen wurden intern formal geprüft. Lokale Schritte, kein allgemeiner Konvergenzbeweis. [Fachnamen und Prüfgrenzen](../Forschungsverbund/Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md).
