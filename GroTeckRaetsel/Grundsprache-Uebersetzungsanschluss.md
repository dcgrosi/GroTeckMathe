# GroTeck | GT-2912-X | Grundsprache und Übersetzungsanschluss | 29.12.2026

Originale: [Sieben Arbeitsübersetzungen](../Millennium/Sieben-Uebersetzungen.md), [Universalformel](../Millennium/Universalformel.md).

## KI-Arbeitsübersetzungen (keine Fachäquivalenz)
P01 Wirkung/unbekannte Ursache; P02 Änderung/wirkende Beziehung; P03 Verbindung von Beschreibungsebenen; P04 Symmetrie/verbleibender Unterschied; P05 Beobachtung/Zustandsänderung; P06 Informationserhaltung/Rückführbarkeit; P07 Beziehung/Gesamtordnung.

Prüfbegriffe: Erhaltung, Symmetrie, Rückweg, Änderung, Ordnung, Auswahl. C=F(A,B|R); zulässige Kandidaten nach definierten Kosten auswählen. Stationäre Wirkung ist nicht zwingend ein Minimum. Fachbedingungen und Rückübersetzung erforderlich.

## Vorhandene Module
- [Übersetzerprobe](https://github.com/dcgrosi/Module/tree/main/Modulwerkstatt/Quellmodule/GroTeck-Uebersetzerprobe): pruefe.py prüft verlustfreien GroCode-Literaltransport; FORM erkennt die JSON-Ausgabe nicht als Satz. Keine semantische Übersetzung.
- [Sprachmodul und Welle](https://github.com/dcgrosi/Module/tree/main/Modulwerkstatt/Quellmodule/Sprachmodul-und-Welle): GroCode-Regel zur Erkennung chinesischer Zeichen mit Anschluss-Leerhüllen; gibt Originaltext zurück. Kein vollständiger Übersetzer.
- FORM, U-B-U, Prüfmodul und La-Ola als Anschlusskandidaten: Original → strukturierte Aussage → Arbeitsübersetzung → Rückübersetzung → fachliche Gegenprobe. Originale erhalten.

Offen: semantischer Anschluss, fachliche Äquivalenz, erneute Modulausführung und Lean-Prüfung. Keine neue Lösung eines Großproblems.

29.12.2026 | GT-2912-X | GroTeck
