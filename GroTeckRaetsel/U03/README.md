28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# U03: Eindeutige Rekonstruktion

**Frage:** Wann liefert die Zerlegung eine eindeutige Rekonstruktion, wann mehrere oder keine?

**Status:** Begrenzte Antwort intern abgenommen und auf main. Die allgemeine Frage bleibt offen.

**Begrenzter Stand:** Zerlegung, eindeutige Rekonstruktion und Gegenfälle in endlichen Modellen.

**Offen:** Die allgemeine Rekonstruktionsfrage.

## Öffentliche Quellen

- [GroRaetselAbnahme.lean](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroRaetselAbnahme.lean)
- [GroRaetselVerbund.md](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/GroRaetselVerbund.md)
- [GroTeckRaetsel-Gesamtregister](../Raetselregister.md)
- [Kanonisches GroTeckMathe-Register](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/GroRaetselregister.md)

## Aktueller Registernachtrag 30.12.2026
`AlleFragen` und `AntwortKriterium` liefern für beliebige Eingabetypen das eindeutige Rückwegkriterium auf erreichbaren Zuständen. Für beliebige deterministische Modulketten endlicher Länge kann ein verlorener Unterschied ohne zusätzliche Daten nicht wiedergewonnen werden (`VerlustBleibt`). **Allgemeine Eindeutigkeits-/Verlustcharakterisierung im definierten Modell formal bewiesen.** Die Zahl der Urbilder einer konkreten Zielausgabe (null, eins, mehrere) erfordert weiterhin die konkrete Abbildung und den Zielwert; kein allgemeiner Algorithmus für alle Zerlegungen oder Grenzübergänge.

[GroModulkette.lean](../../GroModulkette.lean) · [Kettenbeweis](../../Forschungsverbund/Modulketten.md) · [aktueller Lean-Stand 43/43](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52650691211). Der historische Stand oben bleibt erhalten; die allgemeine Aussage bezieht sich auf die angegebene Modellklasse, nicht jede denkbare Fragestellung. Dennis Christian Großer · ORCID 0009-0001-0727-9505.


## GT-MAT-SPIEGEL-3012 · 30.12.2026
Dasselbe Injektivitätskriterium für das definierte Spiegelpaar-Modell; weitere unabhängige Zustandsinformationen bleiben offen. [Öffentlicher Teilbeweis und Gegenprobe](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md). Schriftlich und rechnerisch geprüft; neue Lean-Abnahme offen. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · ursprüngliche Frage unverändert.

30.12.2026 · GT-MAT-SPIEGEL-3012 · Formale Abnahme der Spiegelungsteilbeweise durch [PR #89](https://github.com/dcgrosi/GroTeckMathe/pull/89), [Lean-Datei](../../GroSpiegelungsTeilbeweise.lean), [Hauptzweig-CI 46/46](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52740309159). 24 Theoreme insgesamt, keine sorryAx. Dennis Christian Großer · ORCID 0009-0001-0727-9505. Geltungsgrenzen der Originalfrage bleiben erhalten.


## GT-MAT-MITTEN-BRUECKE-3012 · 30.12.2026 · öffentliche Teilantwort
[Mitten-Brücke](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Mitten-Bruecke.md): für die ungekürzte Folge g₀=1,g₁=2 gilt bei i=4+3j, Mⱼ=gᵢ/2, Mⱼ₊₁=Mⱼ+gᵢ₊₁. Die Mitte 4=1+3 erweitert ihre nichtbenachbarte Fibonacci-Zerlegung um 13,55,233,…, ohne alte Summanden zu entfernen. Bei vorgeprüftem Muster mit k Teilen ist der Index des verdoppelten Wertes i=3k−2. Gegenfall 6 zeigt, dass k allein nicht hinreichend ist. 1.000 Mitten, Zerlegungen, Schatten und Indizes unabhängig gegengeprüft; GroCode-Baustein dokumentiert, neue Lean-Abnahme der Brücke offen. R-03/R-04/U01/U03, Schattenketten-Positionsformel und Universalformel als Such- bzw. Prüfanschlüsse, keine allgemeine Rätsellösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · öffentliche Freigabe am 30.12.2026, 12:30 MEZ. Originale erhalten.
