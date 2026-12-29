29.12.2026 | Informationserhaltung in Modulketten | Dennis C. Großer | GroTeck Hausmeisterservice · KiBi Spezial | GT-MAT-M07-K

# Was muss von einem Modul zum nächsten mit?

[Gesamtverbund](README.md) · [U01 und R-04](Satzabgleich.md) · [Fachmodule](Fachmodule.csv) · [Aufgabenkarten](Aufgaben.csv) · [Ausführbare Gegenprobe](Kettenprobe.py)

**Ergebnis.** Zwei Eingaben dürfen im selben Zustand landen, wenn alle später verlangten Antworten für beide gleich sind. Eine einzige unterschiedliche Pflichtantwort verbietet diese Zusammenlegung. Das gilt bei beliebig vielen endlichen Schritten.

## 1 · Vom Hausflur zum Prüfauftrag

Ein Auftrag ist ausführbar, wenn Zugang und Auftragsfreigabe vorliegen. Zusätzlich soll die Bürosoftware beantworten, ob der Zugang vorhanden ist.

| Eingabe | Zugang | Freigabe | Ausführbar | Gespeichertes Paar (ausführbar, Zugang) |
|---|---|---|---|---|
| 0 | nein | nein | nein | (0,0) |
| 1 | ja | nein | nein | (0,1) |
| 2 | nein | ja | nein | (0,0) |
| 3 | ja | ja | ja | (1,1) |

Mit der Entscheidung allein sind 0 und 1 nicht mehr trennbar. Das zusätzliche Zugangsbit genügt für beide Fragen. Ob der Auftrag freigegeben war, bleibt bei 0 und 2 unentscheidbar. Wird auch diese Auskunft benötigt, muss die Datenübergabe vor dem Zusammenlegen geändert werden. Ein gesondert zugänglicher Originalbeleg zählt als zusätzliche Informationsquelle.

**Minimalität für diese zwei Fragen.** Es gibt drei tatsächlich auftretende Antwortpaare. Jede korrekte Darstellung braucht deshalb mindestens drei unterscheidbare Zustände. Die Tabelle erreicht genau drei. Bei fester binärer Wortlänge braucht man zwei Bits, ebenso wie für die vier ursprünglichen Fälle. Weniger Zustände bedeuten hier noch keine kürzere feste Nachricht.

## 2 · Satz für beliebige endliche Ketten

Gesucht sind die Antworten auf eine festgelegte Familie von Fragen. Q(x) bezeichnet den ganzen Antwortvektor. Gegeben sind deterministische, auf den erreichbaren Eingaben definierte Module. Der Startzustand ist das Original. Ein Zustand umfasst alles, was spätere Module noch lesen können.

$$
P_0(x)=x,\qquad P_i(x)=T_i(P_{i-1}(x)),\qquad R_i=P_i(X).
$$

Für jede endliche Länge n sind die folgenden Aussagen gleichwertig.

1. Es gibt eine Antwortfunktion auf den erreichbaren Endzuständen mit $Q=g_n\circ P_n$.
2. Für jede Stufe i von 0 bis n gilt $P_i(x)=P_i(y)\Rightarrow Q(x)=Q(y)$.
3. Auf den erreichbaren Zuständen gibt es Funktionen $g_i$ mit $g_0=Q$ und $g_{i-1}(z)=g_i(T_i(z))$ für jedes $z\in R_{i-1}$.

**Beweis.** Aus 1 folgt 2. Gleiche Zustände bleiben nach einem weiteren deterministischen Schritt gleich. Induktion über die verbleibenden Schritte ergibt gleiche Endzustände und damit gleiche Antworten. Aus 2 folgt 3. Definiere $g_i(P_i(x))=Q(x)$. Die Wahl des Urbildes spielt nach 2 keine Rolle. Für jedes erreichbare z folgt die geforderte Gleichung durch Einsetzen. Aus 3 folgt 1. Die Gleichungen nacheinander einsetzen ergibt $Q(x)=g_n(P_n(x))$. Für n gleich null gilt die Aussage unmittelbar.

**Erste Verluststelle.** Gibt es zwei Eingaben mit verschiedenen Antworten und gleichem Endzustand, dann existiert eine kleinste Stufe, in der ein solches Paar zusammenfällt. An dieser Grenze waren die beiden Vorgängerzustände noch verschieden. Kein späteres Modul kann sie allein anhand des gemeinsamen Zustands wieder unterscheiden. Ein Modul muss nur die tatsächlich erreichbaren Zustände korrekt behandeln. Für den vollständigen Rückweg setzt man Q gleich der Identität. Das ergibt R-04. Für eine Ja-Nein-Frage erhält man U01.

**Grenze des Satzes.** Zufall, externe Anfragen, Nachschlagen und Gedächtnis sind als zusätzliche Eingaben zu behandeln, falls sie neue Unterscheidungen ermöglichen. Der Satz betrifft exakte Antworten und jede endliche Kettenlänge. Er belegt keine Erhaltung bei einem Grenzübergang. So ist $x\mapsto x/2^n$ auf den reellen Zahlen für jedes endliche n injektiv, die punktweise Grenzfunktion ist konstant null.

## 3 · Kleinste sinnvolle Darstellung

Betrachte zwei Originale genau dann als gleichwertig, wenn ihre Antwortvektoren gleich sind. Die Abbildung auf den Antwortvektor selbst ist hinreichend. Jede andere hinreichende Darstellung muss verschiedene Antwortvektoren auseinanderhalten. Bei endlich vielen Antwortvektoren ist ihre Anzahl somit die kleinste mögliche Zahl erreichbarer Zustände. Das beantwortet die Frage nach der Zustandszahl. Kosten für Speicherformat, Berechnung, Rückfragen und Fehlerfolgen müssen gesondert festgelegt werden.

**Anschluss an die Universalformel.** Rückwärts vom Ausgang die benötigten Fragen bestimmen. Vorwärts je Stufe die Originale in Gruppen gleicher Zustände aufteilen und die Antworten innerhalb jeder Gruppe vergleichen. Erst danach zwischen zulässigen Wegen wählen. Die Probe deckt die Informationserhaltung ab. Vollständigkeit des Auftrags, Einsatzfreigabe, verlangte Eindeutigkeit und fachliche Sinnhaftigkeit bleiben eigene Prüfungen.

## 4 · Ring und Rätsel

Bei 2, 4 und 26 durchläuft die Kette zuerst den Rest modulo 24, dann die Parität. Für den Originalwert ist bereits die erste Stufe zu grob, denn 2 und 26 fallen zusammen. Für den Ringplatz geht erst in Stufe zwei die Unterscheidung zwischen 2 und 4 verloren. Für die Parität gibt es keinen Verlust. Die Umlaufzahl aus U03 würde nur benötigt, wenn der genaue Schritt erhalten bleiben soll.

Weitere bereits geprüfte Beispiele aus [Pruefen.py](Pruefen.py) sind der kürzeste Rückweg STS im festen R-05-Modell, die beiden gerichteten Ringstrukturen aus U04 sowie die korrigierte Primzahlzwillingsprobe. Bei U04 reicht die Knotenzahl nicht aus. Die Frage nach Rückkehr in genau drei Schritten trennt die beiden Beispiele.

## 5 · Fachmodule nach Bedarf aufrufen

Alle 34 Einträge der [historischen Landkarte](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/Millennium/Fachgebiete-34.md) behalten Originalnummer, Stand und Rückweg. T bedeutet dokumentierte Instanz, M einen Modellanschluss, S einen Suchhinweis. Die Prüffragen und Zuordnungen sind neue Arbeitsvorschläge. Die 34 Fachkarten sind keine 34 ausführbaren Fachlöser. Die 27 Aufgabenkarten umfassen 19 Arbeitskennungen und acht weitere Dokumente. Die ebenfalls 27 Fachknoten der 351 Fachpaare sind ein anderer Bestand.

Im gemeinsamen Ordner mit Python 3, ohne Zusatzpakete oder Netzwerkzugriff:

~~~sh
python Kettenprobe.py U01
python Kettenprobe.py F33
python Kettenprobe.py R-05 U04 GroSudoku
python Kettenprobe.py
~~~

Die ersten drei Aufrufe lesen die Karten in beiden Richtungen. Der letzte führt die vollständige endliche Gegenprobe aus. Die Ausgabe 0 bei der Verluststufe bedeutet, dass im geprüften Bestand kein widersprechendes Paar gefunden wurde. Für neue Daten ist eine vollständige Grundmenge oder ein eigener Beweis nötig.

## 6 · Prüfprotokoll

Die drei Testmodule sind frei kombinierbare Abbildungen von drei Zuständen in drei Zustände. Es gibt je 27 Abbildungen. Zusammen mit acht Ja-Nein-Fragen sind das $27^3\cdot8=157464$ Fälle. Eine zweite Berechnung zählt alle Antwortfunktionen auf den drei Zuständen auf und vergleicht das Ergebnis für jede Stufe. Die Fallzahlen sind keine Schätzung von Ausfallwahrscheinlichkeiten realer Software.

~~~text
34 Fachmodule, 27 Aufgabenkarten, alle Verweise intern auflösbar
Drei Module, drei Eingaben, acht Fragen: 157464
Erhalten 57510 | erster Verlust bei 1, 2, 3: 65610 23328 11016
Original (1, (2, 26))
Platz (2, (2, 4))
Parität (0, None)
Beide Einzelfragen mit Zusatzbit erhalten, Original 0 und 2 bleiben ununterscheidbar
Identität, erreichbare Zustände, 10000 Schritte und Hausservice bestanden
~~~

Forschungsimpuls Dennis C. Großer · Ausarbeitung und Python-Prüfung mit ChatGPT · [ORCID](https://orcid.org/0009-0001-0727-9505). Mathematische Folgerung aus bekannten Abbildungseigenschaften, schriftlicher Beweis und endliche Gegenprobe. Die spätere Lean-Prüfung der Ketten-Grundaussagen und ihre Grenzen stehen im [Prüfstand](Haltepunkt.md). Keine Lösung einer offenen Millennium-Frage.

GT-MAT-M07-K | GroTeck Hausmeisterservice · KiBi Spezial | Dennis C. Großer | Lokal geprüft, als Forschungsbestand freigegeben | 29.12.2026
