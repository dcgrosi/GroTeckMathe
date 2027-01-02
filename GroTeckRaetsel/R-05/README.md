28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# R-05: Kürzester Rückweg im Acht-Positionen-Modell

**Frage:** Was ist der kürzeste Rückweg im Acht-Positionen-Modell?

**Status:** Begrenzte Antwort intern abgenommen und auf main. Die allgemeine Frage bleibt offen.

**Begrenzter Stand:** Der kürzeste gemeinsame Rückweg STS im definierten Acht-Positionen-Modell.

**Offen:** Übertragbarkeit und allgemeine Umkehrbarkeit.

## Öffentliche Quellen

- [GroRaetselAbnahme.lean](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroRaetselAbnahme.lean)
- [GroRaetselVerbund.md](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroRaetselVerbund.md)
- [GroTeckRaetsel-Gesamtregister](../Raetselregister.md)
- [Kanonisches GroTeckMathe-Register](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/GroRaetselregister.md)


## GT-MAT-SPIEGEL-3012 · 30.12.2026
24 Rückwegspiegel im festgelegten Achtmodell, davon 3 fixpunktfrei; STS jeweils kürzeste gemeinsame Umkehr bei Einheitskosten. [Öffentlicher Teilbeweis und Gegenprobe](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md). Schriftlich und rechnerisch geprüft; neue Lean-Abnahme offen. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · ursprüngliche Frage unverändert.

30.12.2026 · GT-MAT-SPIEGEL-3012 · Formale Abnahme der Spiegelungsteilbeweise durch [PR #89](https://github.com/dcgrosi/GroTeckMathe/pull/89), [Lean-Datei](../../GroSpiegelungsTeilbeweise.lean), [Hauptzweig-CI 46/46](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52740309159). 24 Theoreme insgesamt, keine sorryAx. Dennis Christian Großer · ORCID 0009-0001-0727-9505. Geltungsgrenzen der Originalfrage bleiben erhalten.


## GT-ATG-01/02 · 01.01.2027 · formalisierte Teilantwort zum Kostenminimum
Gegeben natürliche Seitenlängen a≤b≤c≤a+b und drei Wege, die jeweils aus zwei Seiten bestehen. Das Minimum ist L=a+b. Mit H=(a+b+c)/2 gilt H≤L≤4H/3 und L=2H−c. Die untere Schranke ist bei c=a+b, die obere bei a=b=c scharf. Beweis: c≤a+b ergibt H≤L; a+b≤2c ergibt 3(a+b)≤2(a+b+c), also die obere Schranke. Gleiches H kann verschiedene L ergeben (3,4,5 gegenüber 4,4,4); c zusätzlich genügt. Die Diagonalauslese in der zweiten formalen Modellprüfung hat dagegen einen mehrdeutigen Rückweg, auch dann, wenn ihr Ausgang richtig ist.

[Zehn geprüfte Lean-Aussagen und Herkunft](https://github.com/dcgrosi/GroTeckMathe/blob/d013fb841751adc899fd0a31eb7cc1d7fa2c43a1/Forschungsverbund/GT-ATG-Abschlussbericht.md) · [Lean-Lauf 157](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52959975283) · [Lean-Lauf 158](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52960647760). Der Prüfzweig ist öffentlich; hier wird das Ergebnis verlinkt, nicht sein Code in main übernommen. Keine Bestätigung eines allgemeinen ATG-Grenzwert- oder Millennium-Satzes. Dennis Christian Großer · [ORCID](https://orcid.org/0009-0001-0727-9505) · Formalisierung mit KI-Unterstützung; externe Quelle im Abschlussbericht genannt.


## GT-MAT-SUDOKU-TRANSFER-0101
[Lean-Nachweis](../../GroSudokuTransfer.lean) formalisiert die konkreten Inversen, Kostenuntergrenze bei angegebener Wortklassenbedingung und Gleichstand; [Grenzen und Prüfung](../../Forschungsverbund/Veroeffentlichungen/Satzbestand-0101.md).


## GT-BLITZ-ABSCHLUSS-0201-1307 · 02.01.2027

[Öffentlicher Abschlussbericht](../../Forschungsverbund/Teilloesungen/GT-BLITZ-ABSCHLUSS-0201-1307.md). Abgeschlossenes diskretes Maximumsproblem: 54.229.907 disjunkte spiegelverträgliche Kreuzkopplungen vollständig aufgezählt, 35 Rückkehrzeiten, Maximum 168. Lean 4.37.1 lokal: 15/15 Aussagen ohne sorryAx oder native_decide. Räumliche Doppelhelix, Lernwirkung und allgemeine Millennium-Fragen bleiben offen. Freigabe Dennis Christian Großer, ORCID 0009-0001-0727-9505; KI-Unterstützung ausgewiesen.
