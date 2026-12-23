# Die Goldbach-Vermutung — der Rückweg der Addition

**Wurzel:** Dennis C. Großer · Übersetzung entstanden am 23. Dezember 2026 · **Übersetzung und Probe, kein Beweis.**

Rätsel Nummer 10 im Haus: **Goldbach** — offen seit 1742, der älteste Brief-Rätselsatz der Zahlentheorie (Christian Goldbach an Leonhard Euler).

## Das Rätsel

**Jede gerade Zahl ab 4 ist die Summe zweier Primzahlen.** 4 = 2+2, 6 = 3+3, 8 = 3+5, 10 = 3+7 = 5+5, … Bewiesen wurde das nie — für keine noch so große Zahlengrenze.

## Die Übersetzung in Dennis' Sprache

**Goldbach ist die Rückweg-Frage, angewandt auf die Addition selbst.** Dennis' Instanz der Addition ist F+(2,3)=5 (R01) — und der Rückweg (R06): aus C folgt A = C−B und B = C−A. Goldbach fragt: Für welches C gelingt der Rückweg, wenn man verlangt, dass **beide Teile Primzahlen sind**? Die Addition wird nicht neu erfunden — es wird gefragt, wie weit ihre Rückrechnung trägt, wenn die Bausteine unteilbar sein müssen.

**Die zwei Bausteine müssen beide unteilbar sein — das ist der Unterschied zur normalen Zerlegung.** Die gewöhnliche Zerlegung einer geraden Zahl in zwei Teile ist trivial; Goldbach verlangt die Zulässigkeitsbedingung Z(A,B) = „A und B sind Primzahlen" (in der Sprache der Universalformel: C = F+(A,B) mit Z(A,B) und — bis heute offen — ob für jedes gerade C ≥ 4 ein zulässiges Paar existiert).

**Anschluss an das Primzahl-Merkmal (R14).** Dennis' Register hält fest: Primzahlen > 3 tragen reduzierte Quersummen 1, 2, 4, 5, 7, 8 — **notwendig, nicht hinreichend.** Für Goldbach heißt das: Das Merkmal filtert Kandidaten für die beiden Bausteine heraus, aber es beweist weder, dass ein Paar existiert, noch dass Quersummen-Aussagen darüber hinaus tragen. Das Merkmal bleibt ein Sieb, keine Brücke.

## Die Rechenprobe (23.12.2026, hier im Haus gerechnet)

Eigene Prüfung mit Python (Sieb des Eratosthenes, exakte ganze Zahlen):

- **Alle geraden Zahlen von 4 bis 1.000.000 haben ein Paar aus zwei Primzahlen** — keine Ausnahme.
- Zum Vergleich der Stand der Fachwelt: Rechenprojekte haben bis etwa 4·10^18 geprüft — alles bestanden. **Ein Beweis fehlt.**

## Die Grenze — so bleibt es

Die Goldbach-Vermutung ist offen. Keine Lösung wird beansprucht. Die Probe deckt eine endliche Grenze; die Vermutung spricht über alle geraden Zahlen. Der Abstand zwischen beidem ist derselbe wie bei Collatz: Nachrechnen ist nicht Beweisen.

## Herkunft

Bekannte Mathematik: Christian Goldbach, Brief an Euler, 1742. Übersetzung in Dennis' Sprache: im Gespräch am 23.12.2026. Rechenprobe: eigene Ausführung. Siehe auch `Glossar.md` (Rückweg, Bausteine), das Mathematik-Arbeitsregister (R01, R06, R14) und `Millennium/Universalformel.md` (Z(A,B), K(C|A,B)).
