# Die Primzahlzwillinge — das Lücken-Rätsel

**Wurzel:** Dennis C. Großer · Übersetzung entstanden am 23. Dezember 2026 · **Übersetzung, Probe und ein bewiesener Lücken-Satz — aber kein Beweis der Vermutung.**

Rätsel Nummer 11 im Haus: **Primzahlzwillinge** — offen seit 1849 (Alphonse de Polignac).

## Das Rätsel

Zwillinge sind Primzahlen mit der Lücke 2: (3, 5), (5, 7), (11, 13), (17, 19), (29, 31), … Die Vermutung: **Es gibt unendlich viele solcher Paare.** Bewiesen wurde das nie.

## Die Übersetzung in Dennis' Sprache

**Das ist die Lücken-Forschung wörtlich.** Dennis untersucht die Lücken der Kette seit der ausgelassenen 4 zwischen 3 und 5 — und (3, 5) ist selbst ein Zwillingspaar: Die Lücke zwischen ihnen fällt exakt in die 4. Die Zwillings-Vermutung fragt: Kommen solche Lücken mit der Weite 2 immer wieder, ohne Ende?

**Die Lücken-Zahl gehört der 6 — bewiesen.** Zwischen jedem Zwillingspaar steht genau eine Zahl: die Mitte der Lücke. Die Beobachtung aus der Rechenprobe: Bei allen Paaren über (3, 5) ist diese Mitte durch 6 teilbar. Und das ist **beweisbar** — Satz `GroZwillingMitteSechs` in `GroZwillinge.lean`: Sind p und p+2 Primzahlen mit p > 3, dann ist p+1 durch 6 teilbar. Der Weg des Beweises ist reine Reste-Arbeit: p kann keinen Rest 0 bei 2 haben (sonst wäre es durch 2 teilbar) und keinen Rest 0 oder 1 bei 3 (sonst wäre p oder p+2 durch 3 teilbar) — also trägt p den Rest 2 bei 3 und den Rest 1 bei 2, und die Mitte p+1 trägt den Rest 0 bei beiden, also bei 6. Die Lücke zwischen den Zwillingen **gehört der 6** — nicht als Vermutung, als Satz.

**Die Quersummen sehen die Lücke auch.** Für Zwillinge p und p+2 unterscheiden sich die reduzierten Quersummen um genau 2 (bei 9 gespiegelt) — die Lücke 2 wandert in die Quersummen. Auch das ist reine Reste-Arbeit (q(n) = 1+((n−1) mod 9), R09); vermerkt als Beobachtung.

## Die Rechenprobe (23.12.2026, hier im Haus gerechnet)

Eigene Prüfung mit Python (Sieb des Eratosthenes, exakte ganze Zahlen):

- **8.169 Zwillingspaare unter 1.000.000** — kein Ende in Sicht.
- Größtes Paar darunter: **(999959, 999961)**.
- **8.168 von 8.169 Paaren haben eine durch 6 teilbare Mitte.** Einzige Ausnahme ist (3, 5) mit Mitte 4. Für (5, 7) ist die Mitte 6. Gegenprüfung am 29.12.2026 mit dem Sieb des Eratosthenes.
- Die ersten Paare: (3,5), (5,7), (11,13), (17,19), (29,31), (41,43) — (3,5) ist Dennis' erste Lücke.
- Zum Vergleich der Fachwelt: Das größte bekannte Zwillingspaar hat fast 400.000 Stellen (PrimeGrid, 2016). Ob es unendlich viele gibt: **offen**.

## Die Lean-Sätze (GroZwillinge.lean)

- `GroZwillingMitteSechs` — **bewiesen**: Für p ≥ 5 ist die Mitte der Lücke durch 6 teilbar (nur die Grundaxiome von Lean).
- `GroProbeZwillinge50` — die Zwillings-Anfänge unter 50, maschinell geprüft, ganz ohne Axiome: [3, 5, 11, 17, 29, 41].

Die Unendlichkeits-Vermutung steht in dieser Datei **nicht** als bewiesener Satz — es gibt keinen. Auch hier gilt: Probe und ein Satz über die Lücke sind nicht der Beweis der Vermutung.

## Grenze — so bleibt es

Die Zwillings-Vermutung ist offen. Keine Lösung wird beansprucht. Bewiesen ist nur der Satz über die Mitte der Lücke — der trägt, aber er trägt nicht die Unendlichkeit.

## Herkunft

Bekannte Mathematik: Alphonse de Polignac, 1849. Übersetzung in Dennis' Sprache: im Gespräch am 23.12.2026; die Lücken-Beobachtung verbindet an die Lücken-Forschung (die 4 zwischen 3 und 5, siehe `Doppelhelix.md`, Abschnitt 6). Rechenprobe: eigene Ausführung. Siehe auch `Glossar.md` (Lücke, Quersumme, Reste) und das Mathematik-Arbeitsregister (R09, R14).


## GT-3112 – fachlich benannte Teilresultate, 31.12.2026
Die Mittelpunktsbedingung m≡0 (mod 6) wurde intern als Restklassenlemma formal geprüft: m≥1, m−1 ungerade und m±1 nicht durch 3 teilbar. Für Primzahlzwillinge p,p+2 mit p>3 ist diese Bedingung notwendig, nicht hinreichend; die Existenz beliebig vieler Paare bleibt offen. [Fachnamen und Prüfgrenzen](../Forschungsverbund/Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md).
