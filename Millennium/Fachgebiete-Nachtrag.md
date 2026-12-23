# GroTeck – Übersetzungsregister: Nachtrag zu den 34 Fachgebieten

23. Dezember 2026 · Wurzel: Dennis · KI-unterstützte Arbeitsübersetzung, im Gespräch entstanden. **Übersetzung, kein Beweis.**

Dieser Nachtrag übersetzt die Gebiete, die in der Landkarte (`Fachgebiete-34.md`) noch mit Stand **S** standen — aufgeführt, aber ohne Detailübersetzung — und die fünf Anschlüsse, die dort ausdrücklich als offen bezeichnet sind. Die Landkarte selbst bleibt unberührt (R5: Originale werden nicht verändert); dieser Nachtrag steht daneben.

Keine Originalstelle (Q/R) wurde in diesem Durchgang verifiziert. Die Herkunftsprüfung je Gebiet bleibt offen, genau wie es der Abschnitt „Nächster Abgleich" der Landkarte vorsieht.

## Sprachbausteine (aus dem Arbeitsregister vom 16.12.2026)

| Baustein | Bedeutung |
|---|---|
| C = F(A,B) | Ein Ergebnis aus zwei Eingaben und einer Regel |
| S = A+B, D = B−A | Summe und Differenz; daraus A = (S−D)/2, B = (S+D)/2 |
| S(x) = 10−x | Der Zahlenspiegel auf 1 bis 9; die 5 steht |
| q(n) = 1+((n−1) mod 9) | Die Quersumme auf eine Stelle, verlustbehaftet |
| a(n+2) = a(n+1)+a(n) | Die Kette aus 2, 3 |
| Z(A,B), K(C\|A,B) | Die zulässige Menge und die Kosten einer Wahl |
| Wirkungs- und Wegnahmeprüfung | Ergebnis, Herkunft und Wirkung getrennt prüfen |

## Die sechs S-Gebiete, übersetzt

| F | Fachgebiet | Übersetzung in Dennis' Sprache |
|---|---|---|
| 01 | Logik | Zulässigkeit und Widerspruch |
| 21 | Funktionalanalysis | Die Regel als Objekt |
| 23 | Statistik und Datenanalyse | Messwerte als Schatten einer fehlenden Kette |
| 24 | Maßtheorie | Zählen mit Erhaltung |
| 31 | Spieltheorie und Entscheidungstheorie | Auswahl unter Wirkung |
| 34 | Kategorientheorie | Die Wege zählen |

**01 Logik · Zulässigkeit und Widerspruch.** Eine Regel ist zulässig, wenn sie jeden Wert der erlaubten Menge Z wieder auf einen Wert der erlaubten Menge setzt. Ein Widerspruch ist eine Behauptung, die dieselbe Zahl gleichzeitig auf zwei verschiedene Stellen setzt, während sie Erhaltung verspricht. Das Widerspruchsverbot heißt hier: Ein Weg, der eine einzige Erhaltung behauptet, darf nicht zwei verschiedene Ziele haben. *Prüfgrenze: Aussagen- und Prädikatenlogik sind damit nicht gleich übersetzt; es ist die Arbeitsbedeutung, nicht die formale Technik.*

**21 Funktionalanalysis · Die Regel als Objekt.** In C = F(A,B) wird jetzt nicht das Ergebnis betrachtet, sondern die Regel F selbst bekommt einen Platz im Netz. Ein Raum ist dann eine Menge von Regeln, und der Unterschied zweier Regeln ist der Unterschied ihrer Ergebnisse auf denselben Eingaben. *Prüfgrenze: Normen, Operatoren, Spektraltheorie liegen außerhalb dieser Übersetzung.*

**23 Statistik · Messwerte als Schatten.** Messwerte sind Schatten einer Kette, die nicht mitgeliefert wurde. Die Gegenprobe: Nimm eine vermutete Kette, rechne vorwärts, und vergleiche die erzeugten Schatten mit den gemessenen. Die Rückrechnung verliert, wo die Quersumme verliert (R09): je mehr Angaben fehlen, desto mehr Ketten passen zu denselben Schatten. *Prüfgrenze: Schätztheorie, Testverfahren, Konfidenz sind nicht übersetzt.*

**24 Maßtheorie · Zählen mit Erhaltung.** Ein Maß ist eine Zählung, die auf Zerlegungen achtet: Wird eine Menge auf zwei Wegen in Bausteine zerlegt, müssen beide Zerlegungen dieselbe Summe ergeben. Die Paarsummen-Erhaltung wird damit zur Bedingung an das Zählen selbst. *Prüfgrenze: σ-Algebren und Maße auf unstetigen Mengen sind nicht übersetzt.*

**31 Spieltheorie · Auswahl unter Wirkung.** Zwei Ketten wirken aufeinander: Jede wählt ihren nächsten Schritt aus ihrer zulässigen Menge Z, und die Kosten K(C|A,B) hängen auch von der Wahl der anderen Kette ab. Eine Ruhestellung ist eine Zustandskombination, bei der keine Kette durch einen einzelnen anderen zulässigen Schritt billiger auskommt — das Gegenstück zur Kugel, die in der Mitte steht und nicht wandert. *Prüfgrenze: Existenzsätze für Gleichgewichte und Koalitionsspiele sind nicht übersetzt.*

**34 Kategorientheorie · Die Wege zählen.** Nicht die Dinge stehen vorn, sondern die Wege zwischen ihnen: Sind die Wege A→B und B→C erlaubt, ist auch ihr Zusammenschluss A→C erlaubt, und ein Rückweg A→B mit Rückweg B→A hält die Orte fest. Die Struktur eines Fachgebiets ist die Menge seiner zulässigen Wege samt Zusammenschluss. *Prüfgrenze: Funktoren und natürliche Transformationen sind nicht übersetzt.*

## Die fünf offenen Anschlüsse, übersetzt

**04 Zahlensysteme · komplexe Zahlen.** Eine Zahl mit zwei Angaben zugleich: Entfernung und Drehung. In der Kettensprache: eine Paarsumme, die nicht nur auf 1 bis 9 wandert, sondern pro Schritt zusätzlich einen Drehschritt trägt. Der Anschluss über das Fünfeck und phi = 2·cos(36°) (R13) bleibt die Kontrollstelle.

**05 Arithmetik · Potenzen.** Eine Kette, die sich selbst als Schritt nimmt: Der nächste Wert entsteht nicht durch eine feste Rechenart, sondern durch die Kette selbst — die Kette aus 2, 3 (R10) macht es vor. Die allgemeine Potenzregel ist nicht Teil dieser Übersetzung.

**06 Brüche und Verhältnisse · Prozent.** Ein Anteil auf gedehnter Skala: Diese Sprache zählt auf 1 bis 9, Prozent zählt auf 100. Die Spiegel-Symmetrie bleibt: Die 50 ist die Kugel auf der gedehnten Skala, wie die 5 die Kugel auf 1 bis 9 ist.

**15 Analysis · Bausteinzerlegung.** Die Ableitung ist der Unterschied benachbarter Kettenglieder (D = B−A als Schrittregel); das Integral ist die Summe der Bausteine, aus denen ein Verlauf besteht. Übersetzt ist die Frage, nicht die Technik.

**22 Wahrscheinlichkeit · Schatten-Lieferregel.** Ein Anteil ist der Anteil einer Menge zulässiger Ketten an allen Ketten. Die Frage, die die Landkarte offen ließ, bleibt offen: Die Regel, wie Schatten auf Anteile liefern, ist nicht hergeleitet.

## Prüfgrenzen und Rückübersetzung

Es gilt der Prüfmaßstab aus den sieben Millenniums-Übersetzungen: Welche Beziehung trägt die Aussage, und bleibt die Fachbedeutung bei der Rückübersetzung erhalten? Alle elf Übersetzungen dieses Nachtrags sind Arbeitsbeschreibungen. Keine ist eine äquivalente formale Aufgabenstellung, kein Gebiet gilt damit als „fertig", und aus keiner Landkarte wird eine Fertigstellungsquote abgeleitet. Für sechs der sieben Millenniumsprobleme liegt kein Beweis vor; Poincaré bleibt der Kontrollfall.

## Herkunft

Sprachbausteine aus dem Mathematik-Arbeitsregister vom 16.12.2026 (R06, R07, R08, R09, R10, R13, R15, R19) und der Fachgebiete-Landkarte. Formulierung der elf Übersetzungen: KI-unterstützt im Gespräch am 23.12.2026. Originalfassungen wurden nicht verändert.
