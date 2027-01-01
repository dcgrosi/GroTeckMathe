# W-01 · Schatten und Wahrscheinlichkeit

**Arbeitskarte – Entwurf, 01.01.2027**  
**Status:** Kandidat zur fachlichen Prüfung. Noch keine der 27 bestehenden Mathekarten; nicht in deren Anzahl eingerechnet.  
**Wurzel:** Dennis' offene Übersetzung „Wahrscheinlichkeit · Schatten-Lieferregel“ in `Millennium/Fachgebiete-Nachtrag.md`.  
**Arbeitsweise:** Zettelkasten-Prinzip (Kennung und Datum, Originale erhalten/R5, eine Originalablage, Verweise statt Kopien, Lücken sichtbar lassen).

## 1. Die ursprüngliche Frage bleibt erhalten

Wie können Schatten einer Menge zulässiger Ketten eine Aussage über Anteile und Verteilungen liefern?

Die bisherige Übersetzung „Ein Anteil ist der Anteil einer Menge zulässiger Ketten an allen Ketten“ ist nur dann bereits eine Wahrscheinlichkeit, wenn auch feststeht, wie die Ketten ausgewählt oder gewichtet werden. Diese Voraussetzung war bisher offen.

## 2. Gesucht

Für eine ausdrücklich festgelegte Menge zulässiger Ketten soll die Verteilung ihrer Schatten bestimmt werden.

Dabei sind zwei verschiedene Fragen zu trennen:

1. **Vorwärtsfrage:** Wenn die Auswahlregel für die Ketten bekannt ist, welche Verteilung entsteht auf den Schatten?
2. **Rückwärtsfrage:** Kann aus einer beobachteten Schattenverteilung die ursprüngliche Verteilung der Ketten zurückgewonnen werden?

Die zweite Frage ist im Allgemeinen schwieriger und kann wegen zusammenfallender Schatten unmöglich sein.

## 3. Gegeben – das kleinste prüfbare Modell

- Eine endliche, nichtleere Menge zulässiger Ketten \(\Omega\).
- Eine Schattenabbildung \(S: \Omega \to Y\).
- Eine Auswahlregel bzw. Gewichtung \(p(\omega)\geq 0\) mit \(\sum_{\omega\in\Omega}p(\omega)=1\).

Für einen Schattenwert \(y\) gilt:

\[
P_S(y)=\sum_{\omega\in\Omega:\ S(\omega)=y}p(\omega).
\]

Der Schatten sammelt also die Gewichte aller Ketten ein, die denselben Schatten erzeugen.

**Sonderfall – alle Ketten gleich wahrscheinlich:**

\[
P_S(y)=\frac{|\{\omega\in\Omega:S(\omega)=y\}|}{|\Omega|}.
\]

Nur in diesem Sonderfall darf die Wahrscheinlichkeit unmittelbar als Anzahl der passenden Ketten geteilt durch die Gesamtzahl aller Ketten berechnet werden.

## 4. Gegenprobe: gleiche Schatten, andere Auswahlregel

Sei \(\Omega=\{a,b,c,d\}\), mit \(S(a)=S(b)=x\) und \(S(c)=S(d)=y\).

- Bei gleicher Gewichtung \((1/4,1/4,1/4,1/4)\) gilt: \(P_S(x)=1/2\), \(P_S(y)=1/2\).
- Bei Gewichtung \((0.7,0.1,0.1,0.1)\) gilt: \(P_S(x)=0.8\), \(P_S(y)=0.2\).

Die Schattenabbildung und die Anzahl der Urbilder sind gleich geblieben. Die Verteilung ändert sich trotzdem, weil die Auswahlregel eine andere ist.

**Ergebnis der Gegenprobe:** Die Anzahl der Ketten allein bestimmt keine Wahrscheinlichkeit. Die Gewichtung oder ein begründetes Gleichwahrscheinlichkeitsmodell muss mitgeliefert werden.

## 5. Modulverbindungen

| Vorhandener Baustein | Beitrag zu W-01 |
|---|---|
| F22 Wahrscheinlichkeit | Auswahlregel und Verteilung |
| F23 Statistik | Beobachtete Schatten mit einem Modell vergleichen |
| F24 Maßtheorie | Gewichte erhalten und über disjunkte Urbilder addieren |
| R-04 Injektivität | Prüfen, ob verschiedene Ketten unterscheidbar bleiben |
| U01 Hinreichendkeitskriterium | Prüfen, ob der Schatten für die konkrete Frage genügt |
| U03 Urbilder | Gleichheit, Anzahl und Struktur der Urbilder untersuchen |
| R-05 Rückweg | Kosten und Voraussetzungen einer Rekonstruktion prüfen |

Die Module werden nur zusammengesetzt, wenn ihre Voraussetzungen zueinander passen. Die Karte behauptet nicht, dass eine Schattenabbildung injektiv ist oder dass eine Rückrechnung immer gelingt.

## 6. Prüfplan

1. **Endliche Gleichverteilung:** Schattenhäufigkeiten zählen und durch \(|\Omega|\) teilen.
2. **Gewichtete Verteilung:** Die Gewichte aller Ketten je Schattenwert addieren.
3. **Kollision:** Mindestens zwei verschiedene Ketten mit demselben Schatten verwenden.
4. **Rückweg:** Zwei unterschiedliche Gewichtungen mit derselben Schattenabbildung vergleichen.
5. **Verfeinerung:** Prüfen, welche zusätzliche Information die Kollision auflöst und ob sie für die Zielfrage nötig ist.

Jede Probe erhält Eingabe, Voraussetzungen, erwartetes Ergebnis, tatsächliches Ergebnis und Rückweg. Ein endlicher Test ist eine Gegenprobe, kein Beweis für unendliche Ketten oder beliebige Verteilungen.

## 7. Vorläufiger Stand

- **[B]** Dennis' Fachgebiete-Nachtrag führt die Schatten-Lieferregel als offene Frage.
- **[P]** Im endlichen Modell folgt die Schattenwahrscheinlichkeit durch Addition der Gewichte aller Urbilder. Bei Gleichverteilung reduziert sich das auf ein Häufigkeitsverhältnis.
- **[M]** Die Verbindung zu R-04, U01, U03 und R-05 ist ein sinnvoller Modulplan.
- **[O]** Offen bleibt, welche konkrete Schattenabbildung und welche Auswahlregel Dennis für seine ursprünglichen Ketten meint. Ohne diese Angaben gibt es keine eindeutige eigene Verteilungsregel.

**Grenze:** Dies ist die Anwendung bekannter endlicher Wahrscheinlichkeitsrechnung auf Dennis' Schatten-Frage, kein neuer Wahrscheinlichkeitssatz, kein Beweis für eine allgemeine Schatten-Lieferregel und keine Aussage über unendliche Ketten.

## 8. Rückweg und Quellen

- [Fachgebiete-Nachtrag – ursprüngliche offene Übersetzung](../../Millennium/Fachgebiete-Nachtrag.md)
- [Fachgebiete 34 – Fachgebiet 22](../../Millennium/Fachgebiete-34.md)
- [Zettelkasten-Prinzip](../../Zettelkasten.md)
- [Modulprinzip und Informationserhaltung](../../Forschungsverbund/README.md)
- [Rätselregister](../Raetselregister.md)
- [Finite equally likely outcomes – University of Maryland](https://math.umd.edu/~jon712/STAT400/asset/Stat400_Concepts.pdf)
- [Probability Theory 1 – Cornell University](https://pi.math.cornell.edu/~jerison/math6710/notes.pdf)

**R5:** Diese Karte ergänzt die vorhandenen Originale. Sie ersetzt oder korrigiert sie nicht. Die Kennung W-01 ist zunächst eine Entwurfskennung und wird erst nach Abgleich mit Dennis' ursprünglichem Kartenbestand endgültig vergeben.


## 9. Abgrenzung zu vorhandenen Karten und Ergebnissen (Gegencheck 01.01.2027)

Diese Karte darf nicht als Wiederentdeckung der vorhandenen allgemeinen Informationssätze geführt werden.

- **U01** fragt, ob eine konkrete gesuchte Antwort aus einer Darstellung ablesbar bleibt. Für eine Ja-Nein-Frage über den Schatten ist das genau dann der Fall, wenn zwei Ketten mit gleichem Schatten stets dieselbe Antwort haben.
- **U03** behandelt die Zahl der Urbilder einer Ausgabe (null, eins oder mehrere). Für eine gleichverteilte endliche Grundmenge liefern die Fasergrößen die Schattenhäufigkeiten.
- **R-04** behandelt eindeutige Rückführbarkeit des Originals. Für eine Wahrscheinlichkeitsverteilung muss das Original nicht eindeutig rekonstruierbar sein; die Urbildgewichte können trotzdem addiert werden.
- **R-05** ist kein notwendiger Baustein der Wahrscheinlichkeitsrechnung. Er wird nur relevant, wenn zusätzlich ein kostenminimaler Rückweg gesucht wird.
- **F23 Statistik** betrifft die Auswertung beobachteter Daten. Eine empirische Häufigkeit ist nicht ohne Stichproben-/Auswahlmodell mit der theoretischen Wahrscheinlichkeit gleichzusetzen.
- **F24 Maßtheorie** ist für endliche Summen nicht erforderlich; sie wird wichtig, wenn die Grundmenge unendlich ist oder allgemeine Maße betrachtet werden.

**Abgrenzung zur Ringverteilung:** `Forschungsverbund/Sunny-Allgemeine-Ringverteilung.md` bestimmt die Anzahl und Länge deterministischer Umläufe modulo \(3^k\). Das ist eine Verteilung von Bahnstrukturen über Zustände, aber noch keine Wahrscheinlichkeit. Dafür müsste zusätzlich eine Auswahlregel bzw. ein Wahrscheinlichkeitsmaß auf den Startzuständen festgelegt werden.

## 10. Was eine eigenständige Karte noch braucht

Vor einer endgültigen Aufnahme müssen Dennis' konkrete Schattenabbildung \(S\), die Grundmenge \(\Omega\) und die Auswahlregel bzw. Gewichte benannt werden. Erst dann lässt sich entscheiden, ob W-01 eine eigenständige neue Aufgabenkarte ist oder als Fachnotiz zu F22/U01/U03 genügt.

**Zwischenstand:** Die Formel für die endliche Bildverteilung ist bekannte Wahrscheinlichkeitsrechnung. Der eigenständige Forschungsanteil wäre eine konkrete, aus Dennis' Kettenmodell hergeleitete Auswahl-/Gewichtungsregel. Diese liegt noch nicht vor.


## 11. Konkrete 72er-Gegenprobe unter ausdrücklich angenommener Gleichverteilung · 01.01.2027
Dennis Christian Großer · ORCID https://orcid.org/0009-0001-0727-9505 · mathematische Gegenprobe durch Navi (KI). Originalmodell und fünf formal geprüfte endliche Sätze: [PR #95](https://github.com/dcgrosi/GroTeckMathe/pull/95), [HH-Modell](../72er-Umlauf-HH.md), [Lean](../../GroInformationserhaltung72.lean).

Grundmenge sind hier ausschließlich die 72 Phasen n=1…72; jede ist als Modellannahme gleich wahrscheinlich. Beobachtung (P,S) bzw. (Q,S) hat je 51 verschiedene Werte, 30 Einzelfasern und 21 Zweierfasern. Bei optimaler deterministischer Zuordnung einer Phase je Beobachtung ergibt das ohne Zusatzbit 51/72. Wenn jede Phase Gewicht w(n) hat, ist die maximal richtige Zuordnungswahrscheinlichkeit die Summe der jeweils größten Phasengewichte pro Faser; die Gleichverteilung ist eine gesonderte Annahme.

Für ein einziges zusätzliches Bit, das nur von der nächsten Schattenziffer abhängen darf, erneut alle 512 Masken pro P und Q unabhängig in JavaScript ausgewertet (1.024 Prüfungen): P maximal 69/72 (24 Masken, z. B. 88), Q maximal 72/72 (16 Masken, z. B. 208). Die Q-Maske 208 ergibt auf P nur 66/72. Die Werte sind optimale richtige Zuordnungsanteile in diesem ausdrücklich gleichverteilten Modell, nicht Wahrscheinlichkeiten aus der deterministischen Kette ohne Auswahlregel. Die P-Kollisionskanten enthalten ein Dreieck 7–8–9, jede Kante mit drei Paaren; mindestens eine Kante bleibt beim Zweifärben ungetrennt. Maske 88 trennt alle übrigen Paare. Q-Konfliktgraph ist zweifärbbar. Allgemeine Kettengewichtung, eigenständige Forschungsneuheit und endgültige Aufnahme als neue Rätselkarte bleiben offen.

**Status:** begrenzter reproduzierter Anwendungsfall; Arbeitskarte bleibt als Kandidat markiert, nicht als 28. gelöstes Rätsel. Die ursprüngliche Arbeitsfassung und ihr Prüfplan bleiben erhalten.


## GT-MAT-SUDOKU-TRANSFER-0101
[Lean-Nachweis](../../GroSudokuTransfer.lean) für Paargewicht-Rekonstruktion, Zulässigkeit und Marginalkollision; reelle Dimensionsuntergrenze separat schriftlich: [Grenzen und Prüfung](../../Forschungsverbund/Veroeffentlichungen/Satzbestand-0101.md).
