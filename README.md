# GroTeck – Dreier-Phasenrückweg (Palomar-Prüfpaket)

Dennis Christian Großer · ORCID [0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial. Research context: Wie weit komme ich mit Reden? German first, then English.

## Deutsch
Für die ungekürzte Paarfolge mit Start (2,3) und Übergang (a,b) → (b,a+b) betrachten wir die Restpaare modulo 3^(j+1). Die sechs im Comparator abgefragten Aussagen beschreiben die ganzzahlige Matrixhebung, die Wirkung von 0/1/2 Elternumläufen, eindeutige Phasen innerhalb des Umlaufs, Periodizität, Minimalität 8·3^j und den direkten ternären Rückweg bei Nichtnull-Paaren modulo 3. Der klassische Periodenbefund ist bekannte Mathematik (Wall 1960); als konkret prüfbarer Zusatz wird die explizite Rückwegziffer in dieser Formalisierung vorgelegt. Kein Anspruch auf allgemeine Gültigkeit außerhalb der angegebenen Voraussetzungen oder wissenschaftliche Neuheit, keine Millennium-Lösung. Endliche Restbilder rekonstruieren nicht den absoluten Index der unendlichen Kette.

## English
Starting at (2,3) and iterating (a,b) ↦ (b,a+b), reduce each coordinate mod 3^(j+1). The six compared statements give an integer matrix lift, the shift for 0/1/2 parent periods, injectivity inside one orbit period, periodicity, minimality 8·3^j, and an explicit ternary return digit for pairs nonzero mod 3. Modular Fibonacci periods are classical (Wall 1960); the concrete decoder and its conditions are the additional formal object of study. The formal scope does not include absolute indices of the unbounded sequence or general Millennium conjectures. No claim of novelty or independent human peer review.

## Proof and provenance
- [Original public proof, pinned merge of PR #88](https://github.com/dcgrosi/GroTeckMathe/blob/449b26fa39f93280b5eafe935bc86e03be03f57f/GroDreierPhasenrueckweg.lean), [historical CI](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52725738191).
- [Original German report](https://github.com/dcgrosi/GroTeckMathe/blob/449b26fa39f93280b5eafe935bc86e03be03f57f/Forschungsverbund/Teilloesungen/Dreier-Phasenrueckweg.md).
- D. D. Wall, *Fibonacci Series Modulo m*, 1960, [DOI](https://doi.org/10.1080/00029890.1960.11989541).
- Challenge explicitly states six results and the matching definitions. Solution reproduces all 28 proofs from the public source, with the module visibility adapted. The old CI is not evidence that the new snapshot passed. Mathematical contribution and formalisation with AI assistance transparently described in formalization.yaml.
- [Public riddle register](https://github.com/dcgrosi/GroR-tzel/blob/main/Raetselecke.md) · [Research archive](https://doi.org/10.5281/zenodo.25793452).

## Vorprüfung / preflight (30.12.2026)
Lean 4.37.1: Challenge (six deliberate statement placeholders) and Solution (28 proved declarations, only the three permitted axioms or none) built successfully in a fresh local project. The local sandboxed Comparator could not start because bubblewrap reported a read-only filesystem at /root; no proof-comparison verdict is claimed. The separate pinned Palomar full workflow must supply the mechanical report. This dedicated branch contains only the submission package and must not be merged into main.
