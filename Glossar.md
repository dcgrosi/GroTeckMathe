# Glossar — die Sprache von GroTeck

**Wurzel:** Dennis C. Großer · Aufgenommen am 23. Dezember 2026 · Jeder Begriff in ein bis zwei Sätzen, mit dem Ort, wo er im Repository lebt.

Dieses Glossar sammelt die Begriffe von Dennis' Sprache (Unterschied – Bezug – Wechselwirkung), wie sie in den Büchern, den Notizen und hier im Repository gebraucht werden. Es ist ein Register, kein Lehrbuch: Wo ein Begriff bewiesen ist, steht der Beweisort; wo er Werkstatt ist, steht das auch.

## Die drei Kernwörter

- **Unterschied** — Was zwei Dinge voneinander trennt, bevor irgendwas gerechnet wird. Der Anfang jeder Beziehung.
- **Bezug** — Was die Dinge trotz des Unterschieds verbindet. In der Formelsprache: A und B stehen in Bezug, wenn aus beiden ein C werden kann (C = F(A,B), siehe `Millennium/Universalformel.md`).
- **Wechselwirkung** — Die Wirkung, die zurückkommt: Unterschied → Bezug → neuer Unterschied, wiederholbar (Runde 5, Vermerk 15). Die Denkform hinter dem ganzen Netz.

## Die Welt der Zahlen

- **Die Spiegelung** — S(x) = 10 − x auf den Zahlen 1 bis 9: die 1 wird zur 9, die 5 bleibt stehen. Bewiesen in `GroWegsaetze.lean` (15 Sätze).
- **Die Kugel** — Ruht auf der 5, der Mitte des Zahlenraums. Sie ist die einzige Zahl, die bei der Spiegelung nicht wandert, und jeder Weg von einer Zahl zu ihrer Spiegelung geht über sie. Bewiesen in `GroKugel.lean` (8 Sätze).
- **Die Kette** — Start 2, 3, weiter mit a(n+2) = a(n+1) + a(n): 2, 3, 5, 8, 13, 21, … (Register R10). Eine gewählte Rechenregel, keine gesuchte Formel.
- **Die Quersumme** — q(n) = 1 + ((n−1) mod 9) für positive ganze Zahlen: eine Zahl wird auf eine Stelle gekürzt. **Verlustbehaftet** — die 8 kann 8, 17, 26, 35 … bedeuten; der Originalwert bleibt daneben erhalten (R09).
- **Der 24er-Ring / der 24er-Rhythmus** — Die reduzierte Kette wiederholt sich nach 24 Schritten; die Quersummen kehren mit ihr zurück. Bewiesen in `GroRingpruefung.lean` über die Reste bei 9 (der Pisano-Sprung).
- **Die Achsen** — Im 24er-Ring gibt es genau zwei lückenlose Spiegelachsen: 4/16 (die 8 und die 1) und 10/22 (die Neunen), mit entgegengesetzter Phase. Bewiesen in `GroRingpruefung.lean`.
- **Die vier Paare** — Genau die Paare (2, 2), (3, 6), (5, 8) und (9, 9) haben bei Addition und Multiplikation dieselbe wiederholte Quersumme. Bewiesen in `GroRingpruefung.lean`.
- **Der Schatten** — Was eine Zahl abgibt, wenn man von ihr eins wegnimmt: der linke Schatten L(n) = a(n) − 1. In den Lücken der Kette stehen die Nachbarn als Schatten auf beiden Seiten. Die Schattenketten tragen Information, die die Quersumme verliert (siehe `Millennium/Schattenketten-Positionsformel.md`).
- **Die Bausteine** — Die Teile einer Schattenzerlegung: verschiedene, nicht benachbarte Glieder aus der Liste 1, 2, 3, 5, 8, …, jeweils der größte zuerst. Ihre Anzahl k und ihr kleinster Baustein b geben den Platz zurück: b = 1 ergibt n = 2k − 1, b = 2 ergibt n = 2k. Bewiesen in `GroPositionen.lean`.
- **Die Lücke** — Der Platz zwischen zwei Kettengliedern: zwischen 3 und 5 fällt die Lücke exakt in die 4. Dennis untersucht die ausgelassenen Werte seit der 4 zwischen 3 und 5 — was Lücken auslösen, ist offen.
- **Der Umlauf** — Eine volle Drehung durch den 24er-Ring. Der Umlauf eines Platzes n ist die aufgerundete Zahl n/24; 24 Schritte weiter sind es genau zwölf Bausteine mehr (der Umlauf-Takt, bewiesen in `GroPositionen.lean`).
- **Der Rückweg** — Das Rückwärtsrechnen: aus C = A + B folgt A = C − B und B = C − A (R06); beim Lesen wechselt die Reihenfolge der Gruppen, (2, 3) wird zu (3, 2). Rückwege sind allgemeine Eigenschaft der Addition, nicht etwas Besonderes einzelner Zahlen — so die Gegenprüfung im ABC-Referat.
- **Der Flaschenhals** — Die Leitfrage: Welche bereits vorhandene Verbindungsregel liefert den noch fehlenden Schritt, wenn Gesuchtes und Gegebenes bekannt sind? Nicht das ganze Mathematikfeld öffnen (`Millennium/Universalformel.md`).
- **phi** — Der Goldene Schnitt, 1,6180339887…: die Quotienten benachbarter Kettenglieder nähern sich ihm; phi = 2·cos(36°) ist die bekannte exakte Beziehung zum regelmäßigen Fünfeck (R13). Bekannte Identität, keine neue Herleitung.

## Die Maschine

- **FORM** — Die gemeinsame Grundsprache, die in jeder Box dieselbe ist; der INHALT ist die wechselnde Fachsprache, und der Dolmetscher ist ein normales Modul an den Fachsprachengrenzen (siehe `Millennium/Grundsprache-Modulverbindung.md`).
- **Die Grundsprache** — Die Schicht, in der alle Fachgebiete dieselben Felder haben: Unterschied, Bezug, Änderung, Herkunft, Status, Bedarf/Angebot. Einheiten und Bedingungen der Fachschichten bleiben erhalten.
- **TÜR** — Die Freigabestelle: unsichere Schritte laufen erst nach menschlicher Bestätigung. In GroCode steckt dasselbe Prinzip IN den Sprachregeln (P4 „prüfen statt raten", das ?-Zeichen) — der wissenschaftliche Gegencheck nennt das den dokumentierten Kompromiss.
- **Der Goldene Blitz** — Lernt über seinen Speicher: vor dem ersten Durchgang kostet der Weg Aufwand 1, nach der Bestätigung 0; einmal bestätigt, bleibt bestätigt. Bewiesen in `GroGoldenerBlitz.lean` (8 Sätze), her aus den Luna-Berichten vom 17.12.2026.
- **Luopan** — Die Arbeitsoberfläche: ein Ort ist ein Weg von der Wurzel, die Rückreise der Verbindung ist die umgekehrte Verbindung, und der Rückweg kostet nie mehr als der Hinweg. Bewiesen in `GroLuopan.lean` (6 Sätze).
- **Die Schattenkugel** — Die Negative Welt als Spiegelbild der Lichtwelt: zwei Kugeln, +5 und −5, ruhen je in ihrer Welt; an der Naht (der Null) bricht die Eindeutigkeit. Bewiesen in `GroSchattenkugel.lean` (14 Sätze).
- **GroCode** — Dennis' eigene Programmiersprache auf deutscher Grundlage, Erbe von Konrad Zuses Plankalkül (siehe `GroCode/`). Regelbasiert, mit Ein-Zeichen-eine-Bedeutung und TÜR-Prinzip in den Sprachregeln.
- **Winzling, La-Ola, GroDenKi, GroWissen, GroNetz** — Die Werkstatt: Musterwerkzeug, Weitergabe, Testknoten, Wissensdatenbank, Nachrichten. Sie bleiben außerhalb dieses Repositories (Werkstatt, private Fassungen).

## Die Regeln des Hauses

- **R5 (append-only)** — Originale werden nie überschrieben, nur angehängt; Korrekturen stehen datiert daneben. Gilt für die Bücher und für GroCode selbst.
- **GESUCHT → GEGEBEN → FORMEL** — Die Arbeitsreihenfolge: Erst wissen, was gesucht ist, dann, was gegeben ist — erst dann darf eine Formel gewählt werden (Dennis' Korrektur, Band 1 Zuwachs Teil 88).
- **Übersetzung, kein Beweis** — Die Millenniums-Übersetzungen sind Arbeitsbeschreibungen, keine äquivalenten formalen Aufgabenstellungen; keine Lösung der offenen Probleme wird beansprucht. Poincaré bleibt der gelöste Kontrollfall (Perelman).
