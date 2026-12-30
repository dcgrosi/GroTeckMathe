28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# R-04: Eindeutige Rückführbarkeit

**Frage:** Wann ist eine Beziehung eindeutig rückführbar?

**Status:** Begrenzte Antwort intern abgenommen und auf main. Die allgemeine Frage bleibt offen.

**Begrenzter Stand:** Rückführbarkeit, Eindeutigkeit und Gegenfälle in abgegrenzten endlichen Modellen.

**Offen:** Die allgemeine eindeutige Rückführbarkeit.

## Öffentliche Quellen

- [GroRaetselAbnahme.lean](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroRaetselAbnahme.lean)
- [GroRaetselVerbund.md](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroRaetselVerbund.md)
- [GroTeckRaetsel-Gesamtregister](../Raetselregister.md)
- [Kanonisches GroTeckMathe-Register](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/GroRaetselregister.md)

## Aktueller Registernachtrag 30.12.2026
Antwort für jede beliebige Eingangstype X, auch unendliche Mengen: `AlleFragen` zeigt, dass jede Bool-Frage aus einer Stufendarstellung genau dann bestimmbar ist, wenn diese injektiv ist. `AntwortKriterium` mit Q(x)=x liefert die Existenz eines Rückwegs auf dem erreichbaren Bild. Bei einer deterministischen Folge festgelegter Module zeigt `VerlustBleibt`, wann ein relevanter Unterschied unwiederbringlich verloren ist. **Allgemeines Kriterium für dieses Abbildungsmodell formal bewiesen.** Offen: effektiver/effizienter Rückweg, weitere Datenquellen und konkrete reale Systeme.

[GroModulkette.lean](../../GroModulkette.lean) · [Kettenbeweis](../../Forschungsverbund/Modulketten.md) · [aktueller Lean-Stand 43/43](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52650691211). Der historische Stand oben bleibt erhalten; die allgemeine Aussage bezieht sich auf die angegebene Modellklasse, nicht jede denkbare Fragestellung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## GT-MAT-SPIEGEL-3012 · 30.12.2026
Zwei Beobachtungen eines Spiegelpaars und eines bekannten Schritts h bestimmen die Ringposition modulo n≥3 genau dann eindeutig, wenn n nicht 2h teilt. Keine absolute Umlaufposition. [Öffentlicher Teilbeweis und Gegenprobe](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md). Schriftlich und rechnerisch geprüft; neue Lean-Abnahme offen. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · ursprüngliche Frage unverändert.

30.12.2026 · GT-MAT-SPIEGEL-3012 · Formale Abnahme der Spiegelungsteilbeweise durch [PR #89](https://github.com/dcgrosi/GroTeckMathe/pull/89), [Lean-Datei](../../GroSpiegelungsTeilbeweise.lean), [Hauptzweig-CI 46/46](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52740309159). 24 Theoreme insgesamt, keine sorryAx. Dennis Christian Großer · ORCID 0009-0001-0727-9505. Geltungsgrenzen der Originalfrage bleiben erhalten.


## GT-MAT-MITTEN-BRUECKE-3012 · 30.12.2026 · öffentliche Teilantwort
[Mitten-Brücke](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Mitten-Bruecke.md): für die ungekürzte Folge g₀=1,g₁=2 gilt bei i=4+3j, Mⱼ=gᵢ/2, Mⱼ₊₁=Mⱼ+gᵢ₊₁. Die Mitte 4=1+3 erweitert ihre nichtbenachbarte Fibonacci-Zerlegung um 13,55,233,…, ohne alte Summanden zu entfernen. Bei vorgeprüftem Muster mit k Teilen ist der Index des verdoppelten Wertes i=3k−2. Gegenfall 6 zeigt, dass k allein nicht hinreichend ist. 1.000 Mitten, Zerlegungen, Schatten und Indizes unabhängig gegengeprüft; GroCode-Baustein dokumentiert, neue Lean-Abnahme der Brücke offen. R-03/R-04/U01/U03, Schattenketten-Positionsformel und Universalformel als Such- bzw. Prüfanschlüsse, keine allgemeine Rätsellösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · öffentliche Freigabe am 30.12.2026, 12:30 MEZ. Originale erhalten.
