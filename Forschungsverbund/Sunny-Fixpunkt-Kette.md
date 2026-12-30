30.12.2026	GT-SUNNY-LEAN-UEBERGABE-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentliche Lean-Prüfung
# Stiller Fixpunkt und Kette kennt sich selbst

Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505). Forschungsimpuls Dennis; originale Lean-Ausarbeitung Grok/Sunny; Übergabe und getrennte Rechenkontrolle Navi (ChatGPT). Beide Dateien aus dem autorisierten Übergabebestand unverändert übernommen.

- [GroStillerFixpunkt.lean](../GroStillerFixpunkt.lean): Spiegelung auf den neun Restklassen mit Fixpunkt 5; Drehung um einen Schritt ohne Fixpunkt, in neun Schritten zurück.
- [GroKetteSelbstKennt.lean](../GroKetteSelbstKennt.lean): endliche Paarabbildung auf 81 Zuständen. Die Darstellung Fin9 mit Wert 8 für die Ziffer 9 unterscheidet sich von der direkten Restklassen-Darstellung im ersten Modul. Alle 81 Zustände kehren nach 24 Schritten zurück; minimale Perioden können kleiner sein.
- Unabhängige vollständige JavaScript-Kontrolle aller 81 Paarzustände ergibt einen Fixpunkt (9,9), einen Umlauf der Länge 8 und drei Umläufe der Länge 24. Alle erfüllen die 24-Schritt-Aussage. Das ist eine begrenzte Modellprobe, keine Zertifizierung der unendlichen Originalkette.
- [Neunerachse](../Millennium/GroNeunerachse.md), [Doppelspiegel](../GroDoppelspiegel.lean), [bereits veröffentlichte Teillösungen](Teilloesungen/README.md). Die unendliche Zwei-Drei-Folge ist von ihrem endlichen Restkreis-Schatten zu trennen. Keine Behauptung einer allgemeinen Millennium-Lösung.

Freigabe Dennis 30.12.2026. Neue Lean-Aussagen werden erst nach erfolgreichem GitHub-Prüflauf als kompiliert ausgewiesen.
30.12.2026	GT-SUNNY-LEAN-UEBERGABE-3012	Navi	GroTeck Hausmeisterservice / KiBi Spezial	Öffentlicher Prüfzweig, Lean-Prüfung ausstehend


## Abnahme 30.12.2026
[PR #84](https://github.com/dcgrosi/GroTeckMathe/pull/84) · [Lean-Gegenprüfung 52646163673](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52646163673) erfolgreich. Beide Originaldateien bytegleich auf main. Die neuen Aussagen sind im PR kompiliert; spaetestens24 ohne Axiome, genauEinFixpunkt und drehungHatKeinenFixpunkt mit propext, kein sorryAx im Prüflauf. Hauptzweig-Merge 4f7dd96cab961ec2c708ea472f2ac3218718eab2. Die minimale Periodenverteilung 1/8/24 ist die getrennte Rechenkontrolle, keine zusätzliche Lean-Deklaration.

Hauptzweig-Prüflauf nach Merge: [52646350143](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52646350143) ebenfalls erfolgreich.

## Allgemeine Ringverteilung · 30.12.2026
[Allgemeiner Umlauf- und Box-in-Box-Satz](Sunny-Allgemeine-Ringverteilung.md): Für alle k≥1 modulo 3^k exakt 3^(s−1) Umläufe der Länge 8·3^(s−1) in Schicht s, plus ein Fixpunkt. Jede nichttriviale Bahn hat genau drei Kindbahnen. Algebraischer Induktionsbeweis, 66.429 endliche Zustände vollständig gegengeprüft; allgemeiner Satz noch nicht in Lean formalisiert. Öffentliche Freigabe Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505).
