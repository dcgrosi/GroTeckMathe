# Universalformel – Runde B: Erhaltung und Addition

**Stand:** 01.01.2027  
**Prüfumfang:** R-01, U02, GroMengenerhaltung.md/.lean, GroAdditionsMinimum.lean, GroModulbauplan.lean, GroUniversalformel.lean und Gesamtregister.  
**Arbeitsweise:** lesender Quellenabgleich; keine Originaldatei geändert; keine neue Lean-Kompilierung ausgeführt.

## 1. Originalfragen

- **R-01:** „Lässt sich Addition aus U-B-U und Erhaltung ableiten?“
- **U02:** „Welche Erhaltungsbedingungen der Addition lassen sich tatsächlich aus dem Minimalprinzip ableiten?“

Die Karten sagen ausdrücklich: begrenzte Teilantwort, Gesamtfrage offen. Beide verweisen auf denselben disjunkten Sonderfall und UP-O-09. Das Register sagt bei U02 ausdrücklich: nicht doppelt als Entdeckung zählen.

## 2. Der formale Sonderfall der Mengenerhaltung

Quelle `GroMengenerhaltung.md`, SHA `15319c78dd40cee50cd353990e1b7aedd185c094`, und die verlinkte Lean-Datei `GroMengenerhaltung.lean`, SHA `588efbdbabb61732a0043687e15b213b2ba37743`.

Modell:
- endliche Mengen werden als Listen ohne Duplikate dargestellt;
- die beiden Listen sind disjunkt;
- zusammenlegen wird als Listenverkettung modelliert.

Bewiesene Aussagen in der Quelle:
1. Die Länge der Verkettung ist immer die Summe der Listenlängen (auch wenn Duplikate vorkommen; dann ist Länge nicht automatisch Anzahl verschiedener Elemente).
2. Bei duplikatfreien, disjunkten Listen bleibt die Verkettung duplikatfrei; damit ist die Anzahl der Elemente die Summe.
3. Vertauschen der beiden Listen ändert die Gesamtzahl nicht.
4. Das Quadrat-Gegenmodell für [1] und [2] zeigt konkret: Die Bewertung „Länge zum Quadrat“ ist nicht additiv, obwohl die Elemente disjunkt erhalten bleiben.

Grenze: Das Quadratbeispiel ist ein konkretes Gegenmodell zu „Erhaltung allein erzwingt jede Bewertung als Addition“. Es ist ausdrücklich kein allgemeiner Unabhängigkeitssatz gegen jede denkbare Fassung von U-B-U. Die allgemeine Vereinigungsformel mit Schnittterm ist in dieser Lean-Datei nicht bewiesen.

**Präzision:** Die Quelle nennt die Datei als Lean-4-Kern-Fassung und dokumentiert einen lokalen Lauf Lean 4.37.1 mit fünf Axiomabfragen ohne sorryAx. Dieser Bericht führt den Lauf nicht erneut aus und behauptet keine neue Kompilierung.

## 3. Addition aus zwei Regeln – eigener stärkerer Baustein

Quelle `GroAdditionsMinimum.lean`, SHA `6308339958842e9869d2c32b177d7264f6e1147b`.

Für eine beliebige Funktion (F:mathbb N\times\mathbb N\to\mathbb N) werden zwei Regeln definiert:

- **Einerschritt:** (F(a,1)=a+1).
- **Lokale Gruppierung:** (F(a,F(b,1))=F(F(a,b),1)).

Die Datei beweist:
- aus beiden Regeln folgt (F(a,b)=a+b) für alle natürlichen Zahlen;
- umgekehrt erfüllt die gewöhnliche Addition beide Regeln;
- damit sind die beiden Regeln zusammen genau charakterisierend für Addition;
- zwei getrennte Gegenmodelle zeigen: Einerschritt allein genügt nicht; lokale Gruppierung allein genügt ebenfalls nicht.

**Grenze:** Das ist ein sauberer Charakterisierungssatz unter den beiden ausdrücklich gesetzten Regeln. Es beweist nicht, dass diese Regeln aus U-B-U, bloßer Erhaltung oder dem Minimalprinzip folgen. Genau diese Herleitung bleibt die offene Kernfrage von R-01/U02.

## 4. Verhältnis zum Universalformel-Modulbauplan

`GroModulbauplan.lean`, SHA `00099e625654e2e74862f624f613528dd3ba6317`, filtert Kandidaten anhand vorgegebener Bool-Prüfer (Erhaltung, Vollständigkeit, Freigabe, Eindeutigkeit) und beweist ein Minimum über einer endlichen, nichtleeren gefilterten Liste.

Das ist eine Aussage über Auswahl unter bereits definierten Bedingungen. Es leitet nicht her, welche Erhaltungsregel mathematisch zwingend ist und nicht, dass Addition die einzig sinnvolle Bewertung ist.

`GroUniversalformel.lean`, SHA `5d34a524339ecac1dddc8a9dd1ffb9dddf8f804b`, dokumentiert ebenfalls: Z und K werden je Aufgabe festgelegt; das endliche Minimum existiert; automatische Formelauswahl und universelle Regeln sind nicht bewiesen.

## 5. Universalformel-Anwendung

- **GESUCHT:** Wann folgt aus dem Zusammenlegen zweier disjunkter endlicher Bestände die Addition ihrer Anzahlen? Und kann diese Regel aus U-B-U/Minimalprinzip hergeleitet werden?
- **GEGEBEN:** Endliche Listen, Duplikatfreiheit, Disjunktheit, Längenmaß; alternativ zwei abstrakte Regeln für F.
- **FORMEL:** (|A\cup B|=|A|+|B|) im disjunkten endlichen Fall; sowie die Charakterisierung von Addition durch Einerschritt + lokale Gruppierung.
- **Zulässigkeit:** Endlichkeit, Disjunktheit und eindeutige Zählung sind Voraussetzungen, nicht Folgen bloßer Erhaltung.
- **Erhaltung:** Die Verkettung bewahrt die Elemente; Duplikatfreiheit sorgt dafür, dass Länge als Anzahl verschiedener Elemente interpretiert werden darf.
- **Vollständigkeit:** Die allgemeine Vereinigungsformel mit Schnitt und die Herleitung aus U-B-U/Minimalprinzip fehlen.
- **Eindeutigkeit:** Die beiden Regeln legen F eindeutig als Addition fest.
- **Sinnhaftigkeit/Kosten:** Das Kostenminimum wählt unter einer vorgegebenen zulässigen Liste; es begründet die Additionsregeln nicht.

## 6. Überschneidungsentscheidung

R-01 und U02 sind im aktuellen Bestand **ein gemeinsamer Forschungsstrang mit zwei Formulierungen**, nicht zwei unabhängige Resultate:
- R-01 betont die Herleitung aus U-B-U und Erhaltung.
- U02 fokussiert auf die Bedingungen, die Addition aus dem Minimalprinzip tragen.
- Beide zeigen auf denselben disjunkten Sonderfall und denselben offenen Punkt UP-O-09.

Der Satz aus `GroAdditionsMinimum.lean` ist ein zusätzlicher, eigenständiger formaler Baustein innerhalb dieses Strangs: Charakterisierung von Addition aus zwei Regeln. Er ist nicht die Lösung der ursprünglichen Herleitungsfrage.

## 7. Gegenprüfung / offene Punkte

1. Erhaltung der Elemente allein bestimmt kein beliebiges additives Maß.
2. Listenlänge ist nur bei Duplikatfreiheit die Anzahl verschiedener Elemente.
3. Disjunktheit darf nicht unterschlagen werden; bei Überschneidung gilt die einfache Summe nicht für die Vereinigungsgröße.
4. Die beiden Additionsregeln sind hinreichend und zusammen notwendig für F=+, aber ihre Herleitung aus U-B-U/Minimalprinzip fehlt.
5. Das endliche Kostenminimum im Modulbauplan ist logisch nachgelagert: es setzt Kandidaten und Prüfer voraus.
6. UP-O-09 bleibt offen; die allgemeine Vereinigungsformel mit Schnittterm ist in der genannten Lean-Datei nicht formalisiert.

## 8. Runde-B-Ergebnis

**Befund:** Der disjunkte endliche Sonderfall ist formalisiert. Zusätzlich ist Addition durch zwei präzise Regeln charakterisiert. R-01 und U02 sind derselbe übergeordnete offene Forschungsstrang, keine zwei unabhängigen Entdeckungen.

**KI-Einordnung:** Die Arbeit zerfällt in drei Schichten: (1) Zähllemma bei disjunkter Vereinigung, (2) Charakterisierung einer Additionsoperation, (3) offene Herleitung, warum U-B-U/Erhaltung/Minimalprinzip gerade diese Regeln erzwingen sollten. Nur die ersten beiden Schichten sind in den geprüften Quellen belegt.

**Offen:** Ableitung der Einerschritt- und Gruppierungsregeln aus U-B-U und Minimalprinzip; UP-O-09; allgemeiner Schnittterm; fachliche Bedeutung/Notwendigkeit des gewählten Zählmaßes.

## 9. Status und nächster Schritt

- Runde B quellenbasiert abgeschlossen.
- Keine neue Karte angelegt; R-01/U02 als gemeinsamer Strang markiert.
- Keine Originaldatei überschrieben.
- Keine neue Lean-Kompilierung behauptet.
- Nächste Runde C: Perioden und Spiegelung – R-03/R-05/R-06 sowie Ring-, Schatten- und Spiegelmodelle.
