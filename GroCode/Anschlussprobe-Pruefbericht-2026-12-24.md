# GT-GROCODE-ANSCHLUSS-01 – Anschlussprobe
24.12.2026 · Wurzel/Grundlagen: Dennis C. Großer · Anschluss und Prüfung: Navi

## Befund und Korrektur
[P] Alter Stand: 00/01 öffentlich sichtbar, 02–05 verborgen; 02 verkettete nur Programme als Text. Kugelweg enthielt acht Datenplatzhalter. 
[M] Separate Arbeitsfassung. Originalinterpreter, GroCode-Fachmodule, Suchkern, alte Browserprobe und Gestaltung im Grundbestand bleiben erhalten. Die Arbeitsfassung bindet die acht Datenfunktionen an ein künstliches, flüchtiges Prüfnetz des vorhandenen Suchkerns; die Wegentscheidung bleibt im Original-GroCode. Suchwahl → Kugelweg (ruft Durchlass auf). Keine echte Rechtekontrolle. SQLite muss in Pyodide zusätzlich geladen werden (erste Browserprobe scheiterte genau daran).
[M] 03: Einzelrechnung der Fehlmenge erhält den vorherigen Bedarf als Wert; Gesamtprogramm unverändert. 04: Übertragung von q, ring, treffer und achse_ok aus GroRingpruefung.lean; Vektoren sind Zeichenkoordinaten, keine räumliche Herleitung. 05: JSON aus **denselben** Ringdaten; kein Live-Dienst und keine private Datenverbindung.

## Gegenprobe
[P] Python 3.12: 196/196 Kombinationen bestanden; Hin- und Rückweg stimmen jeweils mit Suchkern.weg(fachlich=True) überein. Lücke und Sperre geben keinen Weg aus. Originaldaten unverändert.
[P] Echter lokaler Chromium-Browser, 390 × 844 CSS-Pixel, Pyodide 0.27.7 und unveränderte Quelltexte des unten festgelegten Commits (Browser-Anfragen aus lokal bereitgestellten Originalbytes bedient, SQLite-Wheel SHA-256 laut Pyodide-Lockdatei geprüft).
- 01: 5, 381.966, 14994, 1/2/3, Fehler bei Division durch null, anschließend 0.2.
- 02: WEG/FUND, A→AB→B→BC→C, Rückweg C→BC→B→AB→A, VORLEGEN, STOPP:WURZEL, LUECKE; freie Modulprobe doppelt(4)=8.
- 03: Einzelrechnungen 8 und 5, Gesamtprogramm 8/5.
- 04: 24/24 Drehstellungen, Ringfolge, zwei Achsen und Ringschluss stimmen mit Lean-Original überein.
- 05: JSON identisch mit angezeigtem Datensatz, Download geöffnet und verglichen.
- 00–05: Navigation und Rückweg, Eingaben und Ausgaben erhalten.

[O] Live-Veröffentlichung und Handy-Gegenprobe noch nicht ausgeführt. Die Testversion ist keine Freischaltung der öffentlichen Startseite. 05 bietet lokale, strukturierte Daten, keine KI-Laufzeitintegration. Keine Lösung offener mathematischer Probleme behauptet.

## Nachprüfen
Im Ordner GroCode: `python Anschlussprobe-Test-2026-12-24.py`. 
Browser-Prüfskript: `Anschlussprobe-Browser-Test-2026-12-24.cjs`; nur im isolierten Prüfverzeichnis mit Node 24, Playwright 1.62.1, @sparticuz/chromium 143.0.4 und pyodide 0.27.7. Für offline reproduzierbare CDNs-Abfrage: offizielles SQLite-Wheel `sqlite3-1.0.0-cp312-cp312-pyodide_2024_0_wasm32.whl` in das Prüfverzeichnis `node_modules/pyodide/` legen; SHA-256 `43061928762b03482676a1e11dcef99a003148e59fe914b6a3e41180c382cfc3` (Pyodide-Lockdatei). Browser-Testwerkzeuge ersetzen keine Projektmodule.

## Rückweg
- Originalstand: [a15f303](https://github.com/dcgrosi/GroTeckMathe/tree/a15f303a624ef85ffe5f1c299db5508bdc642bfc)
- [Zettelkasten](../Zettelkasten.md), [Bestand](BESTAND.md), [Originalbrowser](browserprobe.html), [Originalring](../GroRingpruefung.lean).
- [Anschluss-Arbeitsfassung](browserprobe-anschluss-2026-12-24.html), [Datenadapter](Anschlussprobe-2026-12-24.py).
