# Die ABC-Vermutung und meine Mathematik im Beziehungsnetzwerk

**Wurzel:** Dennis C. Großer · Referat vom 9. Dezember 2026, aufgenommen ins Repository am 23. Dezember 2026 · **Dokumentation und Übersetzung, kein Beweis.**

Die ABC-Vermutung gehört zu den sieben Millenniumsproblemen nicht dazu — sie ist eine eigene, berühmte offene Frage der Zahlentheorie (hier Fachgebiet 10, Zahlentheorie, und Fachgebiet 29, Zahlentheoretische Analysis, der Landkarte). Sie steht auf dieser Liste, weil sie der zweite große Prüfpfad neben den sieben ist, an dem Dennis' Sprache gemessen wird.

## Worum es geht

Die ABC-Vermutung ist ein berühmtes, bis heute ungelöstes Problem der Zahlentheorie. Beim Blick in die Unterlagen zeigt sich: Dennis hat sich bereits mit Zahlbeziehungen, Rückwärtsrechnen, Fibonacci-Folgen, Lückenmustern und der Frage beschäftigt, wie man mathematische Strukturen zerlegt und wieder zusammensetzt. Das ist ein eigener Arbeitsstrang. Er ist interessant, aber **noch kein Beweis der ABC-Vermutung** oder eines Millennium-Problems.

## 1. Was bedeutet die ABC-Vermutung?

Man nimmt positive ganze Zahlen a, b und c mit a + b = c, wobei a und b teilerfremd sind. rad(abc) bedeutet: Man multipliziert alle verschiedenen Primzahlen, die in a·b·c vorkommen, jeweils nur einmal. Die Vermutung sagt grob: Wenn c im Vergleich zu diesen verschiedenen Primfaktoren ungewöhnlich groß ist, gibt es für jede fest gewählte Stärke ε nur endlich viele solche Ausnahmen.

Das Beispiel aus Dennis' Beziehungsnetzwerk ist **(2, 3, 5)**: 2 + 3 = 5, und die Zahlen sind paarweise teilerfremd. Es ist also ein gültiges ABC-Triplett. Aber rad(2·3·5) = 2·3·5 = 30, also deutlich größer als c = 5. Das ist kein „ABC-Hit" und zeigt die schwierige, ungewöhnliche Größenbeziehung der Vermutung nicht. Das Beispiel erklärt die Form a+b=c; es beweist die Vermutung nicht.

## 2. Was im Inhaltsverzeichnis der Bücher steht

Im Band 4, Gebiet 1 „Beziehungsnetzwerk-Gesamtstand", ist „Zerlegung in mathematische Struktur" vom 1. November verzeichnet. Der Eintrag ist als KI-Zusammenfassung gekennzeichnet, die Dennis als Arbeitsstand übernommen hat. Darin ist seine Suchrichtung festgehalten: **Nicht bloß nach den Zahlen 2, 3 und 5 suchen, sondern eine Struktur zerlegen und nur Treffer behalten, bei denen auch die Beziehungen passen.** Band 2 verweist auf denselben Arbeitsstrang.

Die dort notierte Rechnung lautet 2 + 3 = 5 sowie rückwärts 5 − 3 = 2 und 5 − 2 = 3. Der Eintrag verbindet das mit der Fibonacci-Folge 1, 1, 2, 3, 5, … und mit Fibonacci-Zahlen im Pascalschen Dreieck. Die Gegenprüfung in den Büchern macht zugleich eine wichtige Einschränkung: Rückwärtsrechnen ist eine allgemeine Eigenschaft der Addition, nicht etwas Besonderes, das allein für 2, 3 und 5 gilt. Die interessante Frage ist daher, welche zusätzlichen Beziehungen tatsächlich etwas Neues zeigen.

## 3. Was die aktuelle Kugel darüber hinaus enthält

- **Mathematik-Knoten MAT:** U-B-U, die Zwei-Drei-Regel und Rückwärtsrechnen stehen als Bezugspunkte darin. Die Kugel warnt selbst: Nicht jede Beziehung ist eine Funktion oder eindeutig umkehrbar. Als Gegenprobe nennt sie f(x)=x²: Der Wert 4 hat auf den reellen Zahlen zwei Urbilder, 2 und −2.
- **Zahlenketten-Knoten MAT-KETTE:** Festgehalten ist Dennis' Untersuchung der Folge 2, 3, 5, 8, 13, 21, … und ihrer um eine Stelle verschobenen Folge. Die Summen benachbarter Glieder ergeben das nächste Kettenglied; die Quotienten nähern sich dem Goldenen Schnitt φ. Außerdem ist die ausgelassene 4 zwischen 3 und 5 zum Ausgangspunkt für eine Untersuchung der Lücken gemacht.
- Im selben Knoten stehen weitere Rechnungen und Verbindungen zu Zeckendorf, Beatty-Folgen, OEIS und Quasikristallen. Die Kugel kennzeichnet mehrere dieser späteren Einträge als Arbeit von Vibe oder Grok und als noch wartend auf Navis Prüfung. Sie sind deshalb hier als Prüfhinweise aufgeführt, nicht als bereits bestätigte Entdeckungen oder als bewiesener Zusammenhang mit der allgemeinen Theorie.
- **Millennium-Zweig MAT-MILL:** Die Kugel führt zu einem Register mit sechs offenen Einträgen und Poincaré als gelöstem Kontrollfall. Die Übersetzungen sind dort laut Kugel noch nicht erschlossen. Die Übersetzungen dienen als Suchanker; der Eintrag behauptet keinen Beweis und keine fachliche Gleichwertigkeit.

## 4. Der größere mathematische Entwurf

In den Unterlagen zum Universalprinzip steht die Form **C = F(A,B)** und als Entwurf **C\* = argmin K(C|A,B)**, ergänzt um Bedingungen wie Erhaltung, Vollständigkeit, Zulässigkeit und Eindeutigkeit (siehe `Universalformel.md`). Die Bücher nennen das ausdrücklich einen prüfbaren Entwurf, kein bewiesenes Naturgesetz. Offen bleibt unter anderem, was genau als Aufwandsmaß K zählt und wann die Bedingungen die gewünschte Verbindung wirklich erzwingen.

Eine brauchbare mathematische Arbeitsweise, die sich aus diesen Notizen ergibt: Begriffe genau festlegen, kleine Beispiele rechnen, Gegenbeispiele suchen, jede Umkehrung prüfen und dann erst eine allgemeine Aussage formulieren. Bei einer Vermutung muss zusätzlich ein Beweis für alle Fälle folgen; viele passende Beispiele reichen nicht.

## 5. Was sich daraus über die Mathearbeit sagen lässt

Die Unterlagen dokumentieren, dass nicht nur ein einzelnes Ergebnis notiert wird. Gesucht werden Beziehungen zwischen Zahlen, Rückwege werden geprüft, Folgen verglichen, und auch die Lücken, die eine Folge lässt, werden untersucht. Die eigene Suchanweisung aus dem 2-3-5-Eintrag ist besonders klar: **Die Beziehungen selbst müssen passen.** Das ist eine sinnvolle Leitfrage für mathematische Erkundung.

Der nächste saubere Prüfschritt wäre, jede Zahlenketten-Aussage mit genauer Definition und Startwerten neu aufzuschreiben und an Beispielen sowie Gegenbeispielen zu prüfen. Danach kann man unterscheiden: Was ist direkt nachgerechnet, was folgt als allgemeiner Satz, was ist eine Analogie und was bleibt offene Vermutung?

## Grenze — so bleibt es

Kein Beweis der ABC-Vermutung wird beansprucht. Das Triplett (2, 3, 5) erklärt die Form, nicht die Vermutung. Die Verbindung zwischen dem Beziehungsnetzwerk und der Vermutung ist eine Suchrichtung, kein bewiesener Zusammenhang.

## Quellen

Referat vom 9.12.2026 im Drive-Bestand:

- [Band 4, Gebiet 1, „Beziehungsnetzwerk-Gesamtstand"](https://docs.google.com/document/d/14QbxPfZJDcGqf2DnEX-s3RT4nm7a53XC/edit)
- [Band 2, Zuwachs, Verweis auf „Universalprinzip"](https://drive.google.com/file/d/1fR_v0VUCDdQakzyW4hiRfH1-S8QUKoMz/view)
- [Universalprinzip, Arbeitsstand mit offenen Prüfungen](https://docs.google.com/document/d/18d4FQzp3Pxi5Zq8issL2zXGB6v19-ci5/edit)
- [Aktuelle Beziehungsnetzwerk-Kugel vom 9. Dezember](https://drive.google.com/file/d/1WePX82d2bcSDBei5AXEgG1QKeGGW2Urf/view?usp=drivesdk)
- [Mathematik-Modul, Nachtrag vom 3. Dezember](https://drive.google.com/file/d/1jnfmwzm0a9nCf-BdECpBF3NsBe1KDmIA/view)

Originalfassungen wurden nicht verändert (R5).


## GT-3112 – fachlich benannte Teilresultate, 31.12.2026
Die binomische Identität (a+b)²−(b−a)²=4ab für ganze a,b wurde intern in Lean formal geprüft; sie wird als algebraischer Suchanschluss dokumentiert, nicht als Abschätzung des Radikals rad(abc), nicht als ABC-Beweis. [Fachnamen und Prüfgrenzen](../Forschungsverbund/Teilloesungen/Zahlentheorie-Spiegelmitten-Fachnamen-3112.md).
