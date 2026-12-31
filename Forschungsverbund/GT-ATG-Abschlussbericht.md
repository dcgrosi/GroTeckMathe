# Abschlussbericht GT-ATG-01 und GT-ATG-02
## Was bestätigen die zehn Lean-Aussagen?

31. Dezember 2026 · GroTeck KiBi Spezial · Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)  
Forschungsimpuls und Fragestellung von Dennis Christian Großer. Ausarbeitung, Formalisierung und Gegenrechnung mit ChatGPT.

**Befund.** Die GroTeck-Prüfung bestätigt die Kostenrechnung für drei vorgegebene Baumvarianten und die exakte Erzeugung eines gemeinsamen Index in ganzzahligen Koordinaten. Diese Ergebnisse sind mit der arithmetischen Tensorgeometrie (ATG) vereinbar. Eine unabhängige Bestätigung des allgemeinen ATG-Hauptsatzes liegt damit nicht vor.

## 1. Was die Prüfung für GroTeck ergibt

Die Universalformel verlangt, zulässige Wege und Kosten vor der Auswahl festzulegen. Für drei markierte Punkte lassen wir je zwei der drei Seiten zu. Bei sortierten natürlichen Seitenlängen a ≤ b ≤ c und c ≤ a+b ist das Minimum L = a+b. Für ein gemeinsames Bit ist das geometrische Vergleichsmaß H = (a+b+c)/2. Lean rechnet mit dem doppelten Wert, damit halbe Einheiten erhalten bleiben.

**H ≤ L ≤ 4H/3.** Der Abstand ist (a+b−c)/2. Im gestreckten Dreieck 2,3,5 stimmen beide Werte überein. Das gleichseitige Dreieck erreicht die obere Grenze. Für 3,4,5 und 4,4,4 ist H jeweils 6, aber L einmal 7 und einmal 8. Wer L rekonstruieren will, braucht mehr als H. Die längste Seite genügt, denn L = 2H−c.

Beim zweiten Rückweg geht es um die Eingabedaten. Die Mitte liest aus einer Matrix nur die Diagonale aus. Bei zwei Indexwerten liefern die Nullmatrix und eine Matrix mit Nullen auf der Diagonale und Einsen daneben dieselbe Ausgabe. Trotzdem entsteht aus dem vorgesehenen Kantenprodukt exakt der gemeinsame Index. **Für die Modulprüfung folgen daraus zwei getrennte Fragen. Ist die Ausgabe richtig? Lässt sich die Eingabe aus ihr zurückgewinnen?**

## 2. Die zehn geprüften Aussagen

| Lean-Name | Geprüfter Inhalt |
|---|---|
| GT-01 · minimumSeiten | Die beiden kürzesten Seiten bilden ein Minimum. |
| GT-01 · vergleich | Beide Schranken, Abstand und Gleichheitsbedingung der unteren Schranke. |
| GT-01 · gleichstand | Konkreter Fall 2,2,2 mit L = 4 und H = 3. |
| GT-01 · grenzfall | Konkreter Fall 2,3,5 mit L = H. |
| GT-01 · gleicheSumme | Gleiches Umfangsmaß erlaubt verschiedene Minima. |
| GT-02 · linear | Die Diagonalentnahme respektiert ganzzahlige Linearkombinationen. |
| GT-02 · exakt | Der Ausgangskoeffizient ist genau dann eins, wenn alle drei Indizes gleich sind. |
| GT-02 · andereMitte | Jede der drei Positionen kann die Mitte übernehmen und dasselbe Ziel erzeugen. |
| GT-02 · verlust | Zwei verschiedene Eingaben können dieselbe Ausgabe haben. |
| GT-02 · rueckweg | Umfang minus längste Seite ergibt das Minimum. Die obere Schranke wird genau bei gleichen Seiten erreicht. |

Die zehn Einträge enthalten konkrete Beispiele und aufeinander aufbauende Aussagen. Ihre Anzahl misst keinen Anteil am Beweis der ATG-Arbeit.

## 3. Grenze des Vergleichs mit OpenAI

Im [ATG-Manuskript vom 11. Dezember](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) beschreibt das Korollar „Lower bound per copy“ eine asymptotische Untergrenze bei wachsender Kopienzahl und zwei kontrollierten Fehlerarten. Ein realisierbarer Baum zeigt, welcher Aufwand ausreicht. Um die allgemeine Untergrenze unabhängig zu bestätigen, müsste man zeigen, dass auch alle anderen zugelassenen Verfahren unter den dortigen Voraussetzungen die Grenze einhalten.

Die Lean-Dateien behandeln einen exakten Aufbau und die Kosten dreier Seitenpaare. Die Zuordnung der Koordinaten zur Tensor-Notation steht im Begleittext. Weder diese Übersetzung noch der allgemeine Grenzübergang, das Fehlermodell oder der simultane adelische Vergleich sind durch diese zehn Aussagen formal bewiesen. Die Wahl der Mitte kann die Kosten ändern, selbst wenn das Ergebnis gleich bleibt.

OpenAI beschreibt den Umfang seiner Prüfungen in [Familie 382](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/382.md) und [Familie 385](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/385.md). Die dort genannten Grenzen der formalen Prüfung sind kein Fehlernachweis. OpenAIs Lean-Bestand wurde hier nicht unabhängig kompiliert. Es wird keine mathematische Priorität oder Neuheit beansprucht.

## 4. Prüfspur

- [GT-ATG-01 mit Python-Kontrolle](GT-ATG-01.md) · [Lean-Code](../GroATG01.lean) · [Lauf 157](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52959975283). 89.625 sortierte Tripel einschließlich gestreckter Fälle.
- [GT-ATG-02 mit Matrixkontrolle](GT-ATG-02.md) · [Lean-Code](../GroATG02.lean) · [Lauf 158](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52960647760/job/163972429918). 1.296 Ausgangskoeffizienten für Indexgrößen 1 bis 8.
- [Geprüfter Code-Stand](https://github.com/dcgrosi/GroTeckMathe/tree/39976480e710a573fb02a5928d62d85f0546e201). Lauf 158 protokolliert alle zehn Deklarationen ohne sorryAx. Die Python-Kontrollen ergänzen die formalen Beweise.

**Nächste prüfbare Frage.** Kann man für eine größere, genau festgelegte Klasse von Netzwerken eine untere Kostenschranke beweisen, ohne die allgemeine ATG-Schranke vorauszusetzen?
