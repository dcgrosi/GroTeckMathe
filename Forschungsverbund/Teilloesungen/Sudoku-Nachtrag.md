30.12.2026	GT-SUDOKU-NACHTRAG-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche historische Prüfdokumentation
# GroSudoku – zusätzliche Modellproben

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis; Prüfkomposition durch ChatGPT/Navi. [Originalprüfung mit veröffentlichtem Code](../../Millennium/GroSudoku.md). Die nachfolgende Zusammenfassung beruht auf dem datierten Forschungsprotokoll vom 27.12.2026, nicht einer neu ausgeführten oder vollständig reproduzierten Serie. Synthetische Testdaten, nicht repräsentativ und nicht Dennis' eigene Aufgaben.

- 100 Gitter aus der Originallösung durch zulässige Ziffern- und Zeilen-/Spaltenpermutationen, Vorgaben 25/30/35/40/45 je 20 (LCG 1664525,1013904223; Seed 27122026): 29 eindeutig, 71 mehrdeutig; alle 29 eindeutigen gelöst.
- 20 weitere Gitter durch Entfernen von Vorgaben nur bei weiter genau einer Referenzlösung (separater Bitmaskenzähler, Seed 27122027): 11/20 vollständig gelöst.
- Zusammen 40/49 eindeutige gelöst, 9 blieben offen. Anschluss gekreuzter Gruppenprüfung und lokaler Hypothesen mit Widerspruchsausschluss und geprüftem Rückweg: 9/9 zuvor offene eindeutige vollständig gelöst, jeweils 81/81 Felder stimmen mit Referenzsuche überein. Zwei Fälle durch gekreuzte Gruppenregel, sieben durch lokale Hypothesen.
- Vollregression mit 24 Hypothesen pro Gitter: 49/49 eindeutige gelöst, 71/71 mehrdeutige Vergleichsfälle blieben offen. Mehrdeutigkeit wurde durch unabhängige Referenz festgestellt, nicht allein durch den Löseverbund. 1533 Hypothesen/Rückkehrprüfungen, 1692032 Matching-Prüfungen. Neun gespiegelte Fälle S(x)=10−x (0 bezeichnet leere Felder) 9/9 gültig gelöst und rückgeführt.

Diese Resultate sind historisch dokumentiert, zugehörige vollständige Datensätze und neue Löserfassung liegen in dieser Veröffentlichung nicht als eigenständig reproduzierbare Dateien vor. Deshalb ausdrücklich kein neuer Lauf, kein formaler Lean-Beweis, keine Aussage zur Repräsentativität/Geschwindigkeit und kein Beweis von P=NP. Öffentlich verfügbar bleibt das ursprüngliche 9×9-Gitter mit ausführbarem Prüfcode.

30.12.2026	GT-SUDOKU-NACHTRAG-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Historischer Prüfstand, Reproduktion der Serien offen
