27.12.2026	GroSudoku – drei Bezüge und Gruppenprüfung	Navi (ChatGPT)	GroTeckMathe	GroSudoku

# GroSudoku – drei Bezüge und Gruppenprüfung

**Arbeitsfrage:** P versus NP (M01). **Ergebnis:** Rechenprobe an einem veröffentlichten Sudoku, kein allgemeiner Beweis.

Dennis C. Großer regte am 27.12.2026 an, die Zwei-Drei-Regel und GroFormel auf das Spiel anzuwenden. Der vorliegende Versuchsaufbau und JavaScript-Prüfcode wurden von Navi (ChatGPT) erstellt. Schnittmengen, Einzelkandidaten, zahlenbezogene Einträge und AllDifferent-Zuordnungsprüfung sind bekannte Verfahren; hier werden sie als konkrete F-Instanzen in den bestehenden GroFormel-Rahmen eingeordnet.

## Gesucht · Gegeben · Formel

- Gesucht: eine vollständige zulässige Belegung des 9×9-Gitters.
- Gegeben: 26 feste Zahlen, 55 freie Felder, 27 Gruppen (je neun Reihen, Spalten und Blöcke). Jedes Feld gehört zu drei Gruppen.
- A = nach Reihe zulässige Ziffern, B = nach Spalte zulässige Ziffern, D = nach Block zulässige Ziffern.
- Konkret definiertes F = Schnittmenge; C = F(F(A,B),D). Z enthält die erzwungenen Einträge. K zählt im ersten Schritt Eintragungen gleichgewichtet; bei Gleichstand feste Reihenfolge. Tatsächlicher Gesamtaufwand wird separat erfasst.
- Wechsel der Sicht: Feld → mögliche Ziffern; Ziffer → mögliche Felder einer Gruppe. Gruppenprüfung: Kandidaten nur behalten, wenn eine vollständige Zuordnung verschiedener Ziffern innerhalb der jeweiligen Gruppe mit ihnen möglich ist. Wiederholen, bis kein Fortschritt mehr entsteht oder die Lösung vollständig ist. Keine willkürliche Eintragung.

## Prüfaufgabe und Rückweg

Quelle: Todd K. Moon und Jacob H. Gunther, *Multiple Constraint Satisfaction by Belief Propagation: An Example Using Sudoku* (2006), [Originalpublikation](https://www.di.ens.fr/~fbach/courses/fall2011/sudoku.pdf), PDF-Seite 2. Die Eingabe wurde visuell mit der Abbildung abgeglichen; eine zuerst falsch ausgelesene vierte Zeile wurde vor der gewerteten Originalprobe berichtigt. Null steht für eine leere Zelle, nicht für einen zulässigen Wert.

```text
000409670
000076900
000000003
000001740
640000018
021600000
100000000
004320000
062904000
```

## Ergebnis 27.12.2026

| Phase | Ergebnis | Aufwand in dieser Phase |
| --- | --- | --- |
| Drei Feldbezüge, C = F(F(A,B),D) | 0 neue Einträge, 55 offen | 55 Kandidatenmengenprüfungen |
| Zahlenbezug in jeder Gruppe | 10 neue Einträge, 45 offen | 550 Kandidatenmengenprüfungen |
| Gekoppelte Gruppenprüfung | 45 neue Einträge, 0 offen | 7 Durchgänge, 2337 lokale Zuordnungsprüfungen, 111 Kandidatenbezüge entfernt |
| Getrennte vollständige Vergleichssuche | genau eine Gesamtlösung; Übereinstimmung 81/81 | 403 besuchte Suchzustände, Abbruchgrenze nicht erreicht |

Vollständige Lösung:

```text
258439671
413876952
976152483
395281746
647593218
821647395
139768524
784325169
562914837
```

Alle 26 Vorgaben und 27 Gruppen bleiben gültig. Die lokale Gruppenprüfung verwendet selbst eine Zuordnungsuche. Sie ist nicht gleichbedeutend mit vollständig suchfreier Berechnung. Kandidatenprüfungen, Zuordnungsprüfungen und besuchte Suchzustände sind unterschiedliche Aufwandsmaße und dürfen nicht direkt als Geschwindigkeitsvorteil verglichen werden.

## Nachrechnen

[GroSudoku.js](GroSudoku.js), ohne weitere Pakete: `node Millennium/GroSudoku.js` im Hauptordner des Repositories. Die Probe prüft das erwartete Phasenergebnis und die Übereinstimmung mit einer separat formulierten Bitmasken-Vergleichssuche. Diese Fassung wurde in einer JavaScript-Laufzeit mit identischen Ergebnissen geprüft; keine Lean-Formalprüfung dieses Versuchs.

Weitere Gegenquellen: [Yato/Seta 2003](https://globals.ieice.org/en_transactions/fundamentals/10.1587/e86-a_5_1052/_p) (verallgemeinertes Sudoku und Komplexität), [Régin 1994](https://www.aiinternational.org/Library/AAAI/1994/aaai94-055.php) (AllDifferent/Matching), [Behrens, Kühn, Jäkel 2024](https://doi.org/10.3758/s13428-024-02400-9) (Feld- und Zahlenblick).

Rückwege: [Universalformel](Universalformel.md) · [P/NP-Übersetzung](Sieben-Uebersetzungen.md) · [GroModulbauplan](../GroModulbauplan.lean) · [Rätselregister](GroRaetselregister.md) · [Forschungsregister](../Forschungsregister.md) · [Haupteingang](../README.md).

Offen: weitere eindeutige, mehrdeutige, unlösbare und größere Aufgaben; Gesamtaufwand der gekoppelten Gruppen ermitteln. Kein neues allgemeines Lösungsverfahren, kein Beweis von P=NP.

27.12.2026	Originalprobe 81/81 bestätigt; Allgemeingültigkeit offen	Navi (ChatGPT)	GroTeckMathe	GroSudoku
