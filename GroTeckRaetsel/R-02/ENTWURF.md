28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# Paket C: R-02, öffentlicher Entwurf

**Status:** Nicht fachlich abgenommen. Modell B und UP-O-10 sind nicht freigegeben.

## Begrenzter Inhalt

`GroFuenfeckModellB.lean` enthält sieben Theoreme und sieben `#print axioms`-Aufrufe. Formal geprüft werden nur ganzzahlige Bausteine zur Kette ab 2, 3 und zu Winkelzahlen.

Nicht formalisiert sind der reelle Grenzwert phi, `arccos(phi/2)=36°`, die trigonometrische Monotonie und die regelmäßige geometrische Anordnung.

## Zusatzannahmen

Die Winkelgleichung `2*cos(pi/n)=phi` und die regelmäßige Anordnung sind Zusatzannahmen. Sie folgen nicht aus U-B-U allein. Die Datei macht daraus keine freigegebene Teilantwort.

## Herkunft und Prüfung

Sunny dokumentiert einen lokalen Lauf mit Lean 4.37.1, Exit 0 und ohne `sorryAx`. Das ist ein Fremdbericht. Vibe hat die Datei aus dem Drive-Zettel extrahiert und den Originaltext als exaktes Präfix erhalten. Ein eigener lokaler Lean-Lauf war nicht möglich.

Der Repository-Workflow prüft die Datei nach dem Push. Das Ergebnis wird in [Pruefung.md](../Pruefung.md) datiert angehängt.

[Datei](GroFuenfeckModellB.lean) · [R-02-Eingang](README.md)
