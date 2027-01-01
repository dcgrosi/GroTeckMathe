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


## GT-RINGWECHSEL-0101 – allgemeine Dreierpotenz-Ringwechselregel

01.01.2027 · Dennis Christian Großer / KI-Unterstützung Navi · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · GT-RINGWECHSEL-0101
Gesichert: GitLab-Prüfzweig pruefung/ringwechsel-0101, exakter Head 2f343dd60cc21700f288c0619265f87772ebdc6b; [GroAlleRinge.lean](https://gitlab.com/dcgrosi/groteck-pruefstand/-/blob/2f343dd60cc21700f288c0619265f87772ebdc6b/GroAlleRinge.lean) · [Pipeline 3271460542](https://gitlab.com/dcgrosi/groteck-pruefstand/-/pipelines/3271460542) SUCCESS · [Job 19458925234](https://gitlab.com/dcgrosi/groteck-pruefstand/-/jobs/19458925234). Lean 4.37.1, -DwarningAsError=true, vier explizite Axiomabfragen period, distinct, primitive, total: jeweils propext, Classical.choice, Quot.sound, kein sorryAx in diesen Abfragen. Fehlversuch 9c3e02c7/Pipeline 3271454400 erhalten: Rekursionsentfaltung in liftT-Zeile 48 führte zu omega-Fehler und unused simp argument. Aktueller Stand nutzt iz/iss-Rekursionslemmata und simp only; anschließend weitere formalisierte Sätze; kein rückwirkender PASS des Fehlversuchs.
Formale Aussage genau hier: k ≥ 0, Modul M=3^(k+1), Ausgangspaar V=(2,3). Schritt T(a,b)=(b,a+b); wenn nach T die Bedingungen a mod 3 = 2 und 2b−3a ≡ 0 (mod M) gelten, wird das ganze Paar mit 4 skaliert, sonst nicht. Mit Gleichheit E modulo M erste Rückkehr bei L·R=8·9^k; frühere gleiche Zustände ausgeschlossen; jeder besuchte Zustand ist primitiv (mindestens eine Koordinate nicht durch 3 teilbar). 8·9^k ist außerdem die Anzahl aller primitiven Paare modulo M durch einfaches Abzählen M²−(M/3)²; die Vollabdeckung folgt aus Kardinalität plus Distinktheit, wird nicht als separate Lean-Abfrage ausgegeben. Dieses F-Modell ist NICHT der unveränderte Fibonacci-Umlauf ohne Umschaltregel und NICHT ein Beweis für alle beliebigen Moduli oder eine Behauptung über die unbeschränkte Kette.
Eigenständige JavaScript-Gegenprobe: k=0…5, Moduli 3,9,27,81,243,729; erste Rückkehr 8,72,648,5832,52488,472392, insgesamt 531440 besuchte Zustände, alle primitiv, kein primitiver Zustand ausgelassen, erste Wiederholung genau V modulo M. Negativkontrolle modulo 27: Skalen 1 (72 Schritte), 2 (360), 5 (360) erfüllen erwartete 648-Rückkehr nicht; Skala 4 erfüllt sie. Kein neuer CI-Lauf, keine Änderung an Lean-Quellen, keine neue allgemeine Millennium-Lösung und keine externe Fachabnahme.
