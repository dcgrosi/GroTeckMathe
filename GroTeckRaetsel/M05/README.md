28.12.2026	GroTeckRaetsel	Vibe	GroTeck / Forschung	GT-MAT-RAETSEL-OFFEN-01

# M05: Birch-Swinnerton-Dyer

**Frage:** Wie hängt der Rang einer elliptischen Kurve über Q mit der Nullstellenordnung ihrer L-Funktion bei s=1 zusammen?

**Status:** Offen.

**Begrenzter Stand:** BSD-Wörterbuch und Die-Bruecke liegen auf main. Das sind Übersetzungen und begrenzte Modellbausteine.

**Offen:** Die allgemeine Vermutung und die dort benannten fehlenden Bausteine.

## Öffentliche Quellen

- [BSD-Wörterbuch](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/BSD-Uebersetzungswoerterbuch.md)
- [Die Brücke](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/Die-Bruecke.md)
- [GroTeckRaetsel-Gesamtregister](../Raetselregister.md)
- [Kanonisches GroTeckMathe-Register](https://github.com/dcgrosi/GroTeckMathe/blob/497fc9b0a5382824ae50cd23377c6db5ee162e46/Millennium/GroRaetselregister.md)


## GT-BSD-MINIMUM-0101-A · 01.01.2027 · allgemeines Bilanzlemma
**Gesucht:** kleinste nichttriviale ganzzahlige, mengen- und ranggleiche Bilanz. **Gegeben:** drei verschiedene ganze Zahlen p<q<r; n_p+n_q+n_r=0 und p·n_p+q·n_q+r·n_r=0, n_r>0.

Setze g=gcd(q−p,r−p). Alle Lösungen sind k·((r−q)/g, −(r−p)/g, (q−p)/g), k=1,2,… . Beweis: Eliminieren von n_p ergibt (q−p)n_q=−(r−p)n_r. Die beiden durch g geteilten Differenzen sind teilerfremd; daher ist n_r=k(q−p)/g und n_q=−k(r−p)/g. Aus der ersten Gleichung folgt n_p=k(r−q)/g. Rückeinsetzen bestätigt beide Gleichungen. Die L1-Kosten betragen 2k(r−p)/g; genau k=1 minimiert sie. Gemeinsame Verschiebung/positive ganzzahlige Skalierung der Rangwerte lässt den primitiven Vektor invariant; Umordnung nach Spiegelung vertauscht die äußeren Einträge. Beispiel 2,3,5: 2+2+5=3+3+3=9.

**Prüfung:** 390.390 endliche Kandidatenvergleiche und 286 Minima; schriftlicher Beweis gilt für die genannten unbeschränkten ganzzahligen Bedingungen. Neue Lean-Abnahme dieses Lemmas offen. Bekannte lineare diophantische Mathematik, angewandt im Rahmen der Universalformel.

**Grenze:** Gleiche Rangbilanz beweist weder Ranggleichheit noch Gleichheit von L-Reihen-Koeffizienten, z.B. f=2t² und f=5t² haben dieselbe Nullordnung, aber unterschiedliche Leitkoeffizienten. Kein eigener allgemeiner BSD-Beweis. Externer Forschungsanschluss: [OpenAI, starke BSD-Fassung vom 25.12.2026](https://github.com/openai/math/blob/main/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/README.md), nicht als eigener Satz übernommen.

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · mathematische Herleitung und Gegenprobe mit Navi (KI). Originalfrage unverändert. [Universalformel](../../Millennium/Universalformel.md) · [Rätselregister](../Raetselregister.md).
