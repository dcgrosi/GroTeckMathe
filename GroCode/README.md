# GroCode — Programmieren auf Deutsch

**Erfunden von:** Dennis C. Großer (GroTeck)
**Gemeinsam entwickelt mit:** Kimi (Moonshot AI) und Claude
**Sprache:** Deutsch · **Erbe:** Konrad Zuses Plankalkül (1942–45)

GroCode ist Dennis' eigene Programmiersprache auf deutscher Grundlage:
Wortbefehle (WENN, SONST, SOLANGE, FUNKTION, GIB), Satzzeichen als Befehle
(jedes Zeichen genau eine Bedeutung), Spannweiten statt Klammern-Wirrwarr,
und Zuses Zuweisungszeichen ⇒. Grundprinzip: **Kleinste sinnvollste Verbindung.
So wenig wie nötig, so viel wie benötigt. Kein Leerzeichen.**

Historischer Wortlaut (01.10.2026, veraltet): „So viel wie nötig, so wenig wie möglich.“ Die korrigierte Fassung vom 16.10.2026 steht in der [deutsch-chinesischen Zwillingsblaupause](Blaupause-DE-ZH-2026-10-01.md); die alte Originalfassung bleibt unverändert erhalten.

## Was hier liegt

| Datei | Inhalt |
|---|---|
| `Blaupause.md` | Die Sprach-Definition (Original-Wortlaut vom 01.10.2026, unverändert) |
| `Blaupause-DE-ZH-2026-10-01.md` | Deutsch-chinesische Zwillingsfassung mit Kimi, 01.10.2026; Korrektur 16.10.2026; [Prüfvermerk](PRUEFVERMERK-DE-ZH-2026-12-28.md) |
| `grocode-interpreter-2026-12-09.py` | Der Interpreter: führt GroCode direkt aus (unverändert aus dem Drive-Bestand) |
| `Spiegelung.gro` | Erste Forschungseinheit von GroTeckMathe in GroCode: Spiegelung, Rückweg, Kugel |
| `Kugelweg.gro` | Wegfindung über den Spiegelwesen-Kugel-Graphen (Breitensuche) in GroCode |
| `Kette.gro` | Die Kette 2, 3, 5, 8 … bei 9 und ihr 24er-Rhythmus: 48 Schritte, das Paar (2,3) kehrt genau bei Schritt 24 und 48 zurück (geprüft am 23.12.2026) |
| `GroDenKiModulwahl08.gro` / `GroDenKiSuchwahl07.gro` | DenKi-Module, vom Weglauf geladen |
| `probe.py` | Prüfstand: GroCode-Weg gegen Python-Nachbildung der originalen JS-Breitensuche |
| `Pruefung.txt` | Prüfergebnis vom 18.12.2026 |
| `Wissenschaftlicher-Gegencheck.md` | GroCode gegen die Fachliteratur gelegt (16.11.2026): Urteil B — Kern bestätigt, nichts im Widerspruch |
| `Gegenhalt-Modul-Satz-2026-12-24.md` | GroCode-Module gegen die bewiesenen Lean-Sätze gelegt (24.12.2026): Labor und Zeuge, deckungsgleich |

## Benutzung

```bash
python3 grocode-interpreter-2026-12-09.py Spiegelung.gro        # führt aus
python3 grocode-interpreter-2026-12-09.py Spiegelung.gro --zeige # zeigt den Satzbaum
python3 grocode-interpreter-2026-12-09.py                       # Vorführung
python3 probe.py                                                # Kugel-Wegprüfung
```

## Prüfstand (am 23.12.2026 hier ausgeführt)

- Interpreter-Vorführung: bestanden (Bedingung, Weiche in der Weiche, FUNKTION, SOLANGE, Rekursion)
- `Spiegelung.gro`: Spiegel von 1 → 9, von 5 → 5, Rückweg von 3 → 3, Kugel bleibt liegen
- `probe.py`: **2500 Wegvergleiche identisch; 3 Sperr-/Lückenproben bestanden** — bestätigt die Prüfung vom 18.12.2026

## Herkunft und Regeln

- `Kugelweg.gro` und die DenKi-Module stammen aus dem Kugel-GroCode-Archiv vom 18.12.2026 (Drive).
- Der Interpreter bleibt unverändert (R5: nichts wird überschrieben, nur angehängt).
- Der Berührungspunkt: genau eine Stelle im Interpreter steht auf Englisch (die Wirtssprache Python); alles darüber ist deutsch.
- Die Kugel-Daten stecken in `GroWurzelauskunft-Spiegelwesen-2026-12-18.html` (50 Knoten, 77 Beziehungen).


## Querverweis: Winzling und Beziehungs-Suchkern

Die Werkstattkopien von Winzling und Beziehungs-Suchkern sind repositoryübergreifend verglichen worden. Der zentrale GroTeck-GitHub-Referenzort und die Herkunftsgrenzen stehen im [öffentlichen Modulregister und Prüfweg](werkstatt/README.md) (interne Original-Referenz bleibt geschützt). GroCode-Sprache und Interpreter bleiben in diesem Repository dokumentiert; die Quellkopien in anderen Projekten sind keine automatisch synchronisierte Laufzeitbibliothek.


02.01.2027 · GT-GROCODE-REGEL-RUECKWEG-0201 · Dennis Christian Großer · ORCID 0009-0001-0727-9505 · Navigationskorrektur mit KI-Unterstützung: ursprünglicher GroCode-Entwurf gemeinsam mit Kimi (Moonshot AI), spätere Implementierung mit weiteren KI-Beiträgen. Historische Blaupause und Zwillingsfassung bleiben unverändert.