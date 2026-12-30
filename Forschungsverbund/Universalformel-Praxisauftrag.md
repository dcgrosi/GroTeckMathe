30.12.2026	GT-UF-SELBSTPRAXIS-3012 – Forschungsauftrag	Dennis Christian Großer (Impuls), Navi (KI-Ausarbeitung)	GroTeck Hausmeisterservice / KiBi Spezial	Oberforschung

# Wie weit komme ich mit Reden? – Offener Selbst- und Fremdprüfauftrag zur GroUniversalformel

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · Forschungsimpuls und Auftrag Dennis; Quellenabgleich, Modelle und Gegenproben KI-unterstützt durch Navi (ChatGPT). Beruflicher Ausgangspunkt: Metallbauer, Fachrichtung Metallgestaltung (Schmied); betrieblicher Ursprung: [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial (Entwicklung). Stand 30.12.2026. **Offener Forschungsauftrag mit Fallbeispielen; keine Behauptung universeller Gültigkeit.**

## Gesucht, gegeben, Formel

Übergeordnete Frage: **Wie weit komme ich mit Reden?** Wie viel selbstbestimmten Handlungsspielraum erschließt der Mensch durch verständlich beschriebene Aufgaben, vorhandene Werkzeuge und bedarfsgerecht verbundene Module?

Gesucht: Kann dieselbe modulare Arbeitsweise in verschiedenen Gebieten eine zulässige, nachprüfbare Verbindung finden? Wann reicht ein Teilbestand aus, wann fehlt eine Voraussetzung, wann entsteht ein Gegenbeispiel?

Gegeben: bereits öffentlich dokumentierte Originale, konkrete Belege und abgegrenzte Modelle aus dem eigenen Werdegang.

Formel: **C = F(A,B)** und **C* = argmin K(C | A,B)** für C aus Z(A,B;R,E). A bezeichnet den gegebenen Bestand, B die Aufgabe, R die Betrachtungsrichtung und E die Ebene. Z enthält nur Kandidaten, die die je Fall vorab festgelegten fünf Kriterien erfüllen:

1. Erhaltung: benötigte Information/Original und festgelegter Rückweg.
2. Vollständigkeit: sämtliche benötigten Voraussetzungen und Ergebnisse.
3. Zulässigkeit: fachliche Voraussetzungen, erforderliche Freigaben, erlaubte Grenzen.
4. Eindeutigkeit: eindeutige Antwort, soweit verlangt; Mehrdeutigkeit oder Gleichstand offen dokumentieren.
5. Sinnhaftigkeit: hinreichendes Ergebnis für das Gesuchte, mit vorab definiertem Kostenmaß K.

Wiederholung, Modularität, „kleinste sinnvollste Verbindung“, „so wenig wie nötig, so viel wie benötigt“ und „endlich gebaut, unendlich drehbar“ sind Arbeitsprinzipien. Die Existenz eines Minimums über einer unendlichen Menge ist nicht vorausgesetzt. Ein leeres Z ergibt LÜCKE, nicht eine erfundene Lösung. [Originalformel](../Millennium/Universalformel.md) · [Fünferfassung](../GroSinn.lean) · [Gesamtarbeitsrahmen](README.md).

## Öffentliche Beispiele und Prüfgrenzen

| Fall | Gegeben → gesucht → Verbindung | Beleg / Ergebnis | Grenze |
|---|---|---|---|
| 01 Mathematik: Informationserhaltung | Zwei Zahlen → rekonstruierbare Verbindung → H(a,b)=(a+b,a+2b), J(s,t)=(2s−t,t−s). | H und J sind algebraisch invers; neue Probe prüft beide Richtungen für je 1.089 ganzzahlige Paare. [Formelbericht](https://doi.org/10.5281/zenodo.25754389) | Nicht jede Abbildung ist umkehrbar. |
| 02 Mathematik: Ring und Schatten | Kette ab (2,3) → genaue Lage oder Restlage → 24er und 72er Bahn; Index r+24q. | 72 Schattenpositionen und 72 Rückwege geprüft; drei Urbilder je Schatten. [Original](../Millennium/Universalformel.md), [Lean/Periodenbeleg](Sunny-Fixpunkt-Kette.md) | Endliche Restbahnen ≠ endliche Originalkette. Ohne q fehlt der ursprüngliche Umlauf. |
| 03 Auswahl und Minimalität | Endliche Kandidatenlisten → alle zulässigen Minima → K und unabhängiger paarweiser Vergleich. | 7.381 Listen mit Länge 0–4, Kosten 0–2, Freigabe wahr/falsch/unbekannt; Gleichstand und unbekannte Freigabe separat geprüft. [Formale Grundlagen](../GroUniversalformel.lean) | K und Zulässigkeit vorab gegeben; keine universelle Auswahlfunktion. |
| 04 Betrieb: Hausmeisterservice | Basis-/Komfort-/Komplettpaket → benötigte Leistung → Abhängigkeiten und begrenzte Fehlerreichweite. | [Öffentliches Fallbeispiel](../GroWissen/Fehlerumfang.md); neue 24 Modellprüfungen (3 Pakete × 8 Verfügbarkeiten). | Syntax der Abhängigkeiten, kein realer Kundenauftrag, keine Umsatz-/Rechtsprüfung. |
| 05 Sprache und Übersetzung | Deutsche GroCode-Quelle → chinesischer Zwilling → Original, Kontext und sichtbare Korrektur behalten. | [Deutsch-chinesische Originaldokumentation](../GroCode/Blaupause-DE-ZH-2026-10-01.md); Mitwirkung Kimi ausgewiesen. Vier reale zweisprachige öffentliche Rückmeldungen, z.B. [Propario](https://github.com/schlatter/propario/pull/272#issuecomment-8220631317). | Semantische Qualität muss fachlich geprüft werden; keine universelle Sprachübersetzung. |
| 06 Software und übertragbare Prüfregeln | Fehlende Worker-Rückantwort → abgeschlossene Erwartung → eindeutige Antwort oder Fehler, vollständige Zählung. | [Eigener node-millenium-Fork](https://github.com/dcgrosi/node-millenium/blob/master/GROTECK-PRUEFUNG.md), [17/17 dokumentierte Mocktests](https://github.com/dcgrosi/node-millenium/actions/runs/52730502130); ursprünglicher Autor ashtuchkin. | Kein realer Last-/Produktivnachweis. |
| 07 Wissensübergabe und Netz | Drei Knoten → zulässiger Hin-/Rückweg → Rechte getrennt, kürzester verfügbarer Pfad. | Neue 64 gerichtete Aktivitätsmasken × 6 Paare = 384 Wegproben, 384 Rechte- und 384 Rückwegprüfungen im synthetischen Modell. [Bericht zum tatsächlichen, menschlich koordinierten Plattformtest](https://doi.org/10.5281/zenodo.25793452). | Simulation ist kein eigenes produktives Partnernetz; Hinfreigabe gibt nicht automatisch Rückfreigabe. |
| 08 Gemeinsame Entwicklung | Öffentliche offene Aufgabe → kleiner prüfbarer Beitrag → externe Rückmeldung. | Eigentümer der Projekte haben [Propario #227](https://github.com/schlatter/propario/pull/227), [#272](https://github.com/schlatter/propario/pull/272), [CadSlate2D #723](https://github.com/cadslate2d/cadslate2d/pull/723) übernommen; fünf Vorschläge in [Escale #108](https://github.com/Skitourer/escale/pull/108) umgesetzt. | Keine wissenschaftliche Begutachtung der Universalformel; Beiträge und fremde Autorenschaft getrennt. |
| 09 Menschliche Zusammenarbeit und Freiraum | Eigenes Netzwerk → freiwillige, minimal notwendige Übergabe an einen anderen Menschen → eigene Entscheidungen und Speicher auf beiden Seiten. | Im veröffentlichten [Fachverbundbericht](https://doi.org/10.5281/zenodo.25793452) ist die menschliche Koordination beschrieben. Neuer Forschungsauftrag: autonomer Partner bleibt eigenständig; Test nur mit freiwilliger Zustimmung und synthetischen Daten. | Noch keine unabhängig bestätigte Partnerübertragung oder messbare Freiraumwirkung. Keine persönlichen Partnerdaten, Originalgespräche oder privaten Unterlagen veröffentlichen. |

## Eigene neue Gegenprobe

[Quellcode (JavaScript)](Universalformel-Praxisprobe.mjs) · [Ergebnis](Universalformel-Praxisprobe.json). Ausführung: `node Forschungsverbund/Universalformel-Praxisprobe.mjs` aus Repository-Wurzel. Ausgeführt am 30.12.2026 in einer isolierten JavaScript-V8-Umgebung; **10.884/10.884 einzelne Assertions erfolgreich**. Die Checks betreffen unterschiedliche Modelle und sind weder 10.884 unabhängige Sätze noch 10.884 Belege allgemeiner Gültigkeit. Nicht ausgeführte externe Originaltests sind nicht in dieser Zahl enthalten.

Negative Kontrollen sind absichtlich Bestandteil: 2 und 26 haben gleiche Restposition modulo 24, aber verschiedene Originale; leere und ungeklärte Kandidatenräume werden nicht als Lösungen gebucht; gleichwertige Minima bleiben erhalten; gerichtete Wege ohne Freigabe werden nicht angenommen. Die Rückrichtung ist eigenständig zu prüfen. Bereits veröffentlichte allgemeine Millenniumfragen bleiben offen, aus den Fallbeispielen folgt kein allgemeiner Beweis.

## Offene Ausschreibung zur unabhängigen Gegenprüfung

1. Einen der Fälle auswählen oder einen eigenen, klar abgegrenzten Fall beisteuern. Vor Beginn Gesuchtes, Gegebenes, Zahlen-/Gegenstandsbereich, zulässige Kandidaten, K und die fünf Prüfkriterien festlegen.
2. Mit derselben Eingabe einen üblichen Arbeitsweg und den modularen Weg vergleichen. Positive, negative und uneindeutige Fälle einschließlich Fehler, notwendige Zusatzinformationen und Rückwege dokumentieren. Nicht nachträglich die Kriterien so ändern, dass das Modell besteht.
3. Vergleichsmaßstab: Kann die gewünschte Aufgabe nachvollziehbar erledigt werden; bleibt der Mensch in der Lage, eigenständig zu wählen, zu stoppen und später fortzufahren? Zeit/Kosten sind nur mögliche Nebenmessgrößen, nicht das Hauptziel. Bei Experimenten mit Menschen freiwillige Einwilligung und Datenschutz getrennt sicherstellen.
4. Für mathematische Aussagen Definitionen, Voraussetzungen und einen Beweis oder Gegenbeispiel liefern. Für Software reproduzierbaren Teststand, Eingabe, Sollwert und Ergebnis. Für praktische Zusammenarbeit anonymisierte, freiwillige und belegbare Erfahrungen. Keine Veröffentlichung privater Unterlagen.
5. Rückmeldung als GitHub-Issue mit Fallkennung, Originalquelle, Vergleich, Ergebnis, Gegenprobe, Grenze, eigenem Beitrag und optionalem Verbesserungsvorschlag. Auch ein Gegenbeispiel ist ein erwünschtes Forschungsergebnis. [Öffentliche Issues](https://github.com/dcgrosi/GroTeckMathe/issues).

Prüfstatus: mathematische Spezialfälle / synthetische Modelle nachgerechnet; einzelne öffentliche externe Beiträge bestätigt; menschlicher Handlungsspielraum und allgemeiner Übertragbarkeitsanspruch bleiben offen. Unabhängige Replikation ausdrücklich erwünscht. Keine Aussagen zu Anbietern als institutionellen Forschungspartnern.

## Zitierbare Berichte

- [GroUniversalformel – modularer Arbeitsrahmen](https://doi.org/10.5281/zenodo.25754389)
- [Zwei Millennium-Prüfrunden und mathematische Modellbeweise](https://doi.org/10.5281/zenodo.25772695)
- [Wie weit komme ich mit Reden? – fachübergreifender Praxistest](https://doi.org/10.5281/zenodo.25793452)

Diese GitHub-Ergänzung ist ein offener Forschungsauftrag, keine neue Zenodo-Veröffentlichung und kein neues Peer Review.

30.12.2026	GT-UF-SELBSTPRAXIS-3012: 10.884 Modell-Assertions; externe Beispiele abgeglichen; allgemeine Prüfung offen	Navi, im Auftrag Dennis Christian Großer · ORCID 0009-0001-0727-9505	GroTeck Hausmeisterservice / KiBi Spezial	Oberforschung
