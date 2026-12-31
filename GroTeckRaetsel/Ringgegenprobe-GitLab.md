# Ringgegenprobe auf GitLab

31.12.2026 | GroTeck KiBi Spezial | Universalformel / Ringprüfung

Original: [72er-Umlauf HH](https://github.com/dcgrosi/GroTeckMathe/blob/14e4c1218e15e8b0ca78d22c2af81cc68968194d/GroTeckRaetsel/72er-Umlauf-HH.md).

Eigenständige Python-Gegenrechnung auf GitLab: 1000 Periodenvergleiche, kleinste Periode 72, 63 verschiedene Tripel, 72 mit nächstem Schattenwert. Drei falsche Sollwerte abgewiesen. Pipeline 10 erfolgreich, 12 Sekunden. Kein GitHub-Quellabruf im Rechenprogramm.

[Prüfcode](https://gitlab.com/dcgrosi/groteck-pruefstand/-/commit/0603a44e752233e7c8afc42681515b71ae4bd09d) | [Laufprotokoll](https://gitlab.com/dcgrosi/groteck-pruefstand/-/jobs/19446041784)

31.12.2026 | Numerisch reproduziert; neuer Lean-Nachweis und vollständige Ausfallsicherung offen. Keine unabhängige Begutachtung behauptet.


31.12.2026	Kaputtversuch der Ringanzeige	Dennis Christian Großer / Navi (KI-Unterstützung)	GroTeckMathe	GT-RING-KAPUTT-3112

## Nachtrag – unabhängiger Kaputtversuch

Mit der in [72er-Umlauf HH](72er-Umlauf-HH.md) veröffentlichten Formel wurden in JavaScript alle Kandidatenperioden 1…72 für n=1…1000 geprüft. Nur 72 bestand; 71 Kandidaten fielen. Sechs wiederholbare Gegenpositionen: p=9 → n=1; p=18 → n=2; p=24 → n=1; p=36 → n=1; p=48 → n=1; p=71 → n=1. In jedem Fall unterscheidet sich die angegebene Anzeige bei n und n+p. 63 verschiedene Tripel in 72 Phasen; mit nächstem Schattenwert 72 verschiedene Viereranzeigen. Das bestätigt die vorliegende numerische Ringprobe, nicht allgemeine Sicherheit oder eine neue formale Lean-Abnahme dieser Anzeige. Ein bestandener Gegenversuch gilt nur für den angegebenen Rechenweg und Geltungsbereich.

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial.
31.12.2026	Numerisch nachgerechnet; Lean für diese Ringanzeige offen	Navi (KI-Unterstützung)	GroTeckMathe	GT-RING-KAPUTT-3112
