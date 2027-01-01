28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# R-02: Fünfeck und Modell B

**Frage:** Entsteht die Fünfeckform aus dem Prinzip ohne geometrische Vorgabe?

**Status:** Öffentlicher Entwurf aus Paket C. Modell B und UP-O-10 sind nicht freigegeben.

**Begrenzter Stand:** Die Lean-Datei prüft nur ganzzahlige Bausteine. Sie beweist nicht den reellen Grenzwert, die Kosinusgleichung oder die regelmäßige geometrische Anordnung.

**Offen:** Die Kernfrage und die Zusatzannahmen 2*cos(pi/n)=phi sowie die regelmäßige Anordnung.

## Öffentliche Quellen

- [Öffentlicher Entwurf](ENTWURF.md)
- [GroFuenfeckModellB.lean](GroFuenfeckModellB.lean)
- [GroTeckRaetsel-Gesamtregister](../Raetselregister.md)
- [Kanonisches GroTeckMathe-Register](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/GroRaetselregister.md)


## R-02 · Nachtrag 01.01.2027 – algebraischer Wachstums- und Umlaufanschluss

[Lean-Quelltext](GroFuenfeckWachstum.lean) · [Bibliographie](R02-Wachstum.bib) · [Original-Prüflauf](https://github.com/dcgrosi/GroTeckMathe/actions/runs/53146604797) · [Übernahmeanfrage #97](https://github.com/dcgrosi/GroTeckMathe/pull/97). Sechs abgegrenzte Deklarationen: Schranken, Wachstum zweier Koeffizienten, Differenz, Isometrie, Halb- und Vollumlauf. Die geometrische Interpretation benötigt die positive goldene Wurzel; die ursprüngliche offene Kernfrage wird nicht als gelöst ausgegeben. Dennis hat die Übernahme bei grüner Gegenprüfung freigegeben; der aktuelle Prüf- und Übernahmestand ist im PR ersichtlich. Vorherige Entwürfe und Grenzen unverändert.
