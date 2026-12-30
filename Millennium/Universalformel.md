# GroTeck – Die Universalformel

**Wurzel:** Dennis C. Großer · Nachtrag vom 11.12.2026, aufgenommen ins Repository am 23. Dezember 2026 · **Dokumentation und Übersetzung, kein Beweis.**

Die Universalformel ist der kleinste gemeinsame Baustein der ganzen Sprache: sie steht unter den sieben Millenniums-Übersetzungen (`Sieben-Uebersetzungen.md`) und unter dem Nachtrag zu den Fachgebieten (`Fachgebiete-Nachtrag.md`). Diese Seite stellt sie auf die Liste, im Wortlaut der Quelle, mit ihren Grenzen.

## 1. Die Originalaussage [B]

> „Und dann guck mal, ich habe mal gesagt, die größten Rechnungen müssen sich in die kleinsten Teile aufspalten lassen. Dass selbst das schwerste Millenniumsrätsel für jeden Idioten ausrechenbar wird, weil mit acht Zahlen zu rechnen, also nur, also es ist nicht schwer. Das kriegen die in der Grundschule hin. Man muss halt nur die Formel nach unten hin so aufgliedern, dass das die kleinste Formel wird."

Die Zahlordnung dazu: 1 Anfang, 2 bis 9 acht innere Positionen, 10 neuer Anfang. Zugeordnete Bedeutungen (datiert, keine weiteren geraten): 2 Unterschied, 3 Bezug, 4 Änderung, 5 Ordnung.

## 2. Die Formel [P/M]

Quelle: Band 2, `universalprinzip-2026-10-28-original.md`:

- **C = F(A,B)** — Ein Ergebnis entsteht aus zwei Eingaben und einer Regel.
- **C\* = argmin K(C\|A,B) über C in Z(A,B)** — Gewählt wird der zulässige Weg mit den kleinsten Kosten.
- **Die drei Prinzipien:** Erhaltungsprinzip, Minimalitätsprinzip, Wiederholungsprinzip.

Z (die zulässige Menge) und K (die Kosten) müssen je Aufgabe festgelegt werden. Keine automatische Auswahl ist bewiesen.

Konkrete Instanzen: F+(2,3)=5, Fmal(2,3)=6, Fgeteilt(3,2)=1,5, Fdifferenz(3,2)=1, Fquer(2,6)=q(2+6)=8. Die Zerlegung von Fquer: Addition, gefolgt von der Quersummen-Rückführung — 5,15 → 20 → 2 und 13,40 → 53 → 8; das ist gleich der Quersumme der zusammen betrachteten Ziffern.

## 3. Die Reihenfolge des Arbeitens [P]

Aus Band 1 Zuwachs, Teil 88 — Dennis' Korrektur der Reihenfolge: **GESUCHT → GEGEBEN → FORMEL.** Original:

> „Und erst nachdem ich weiß, was ich gesucht habe, kann ich doch überhaupt irgendeine Formel nehmen."

Das Gesuchte wählt die Formel, das Gegebene füllt die Einträge. Zerlegt wird nur, solange es sinnvoll ist; die Stopp-Regel (Band 2 Zuwachs, 28.11., Rekursion 2) gegen die Endlosschleife gehört dazu. Acht Formen 2 bis 9 im Hefter; die acht Meistersätze sind nicht mit den acht Zahlenpositionen gleichzusetzen.

## 4. Die kleinste Rechenprobe [M]

- Gesucht: die dritte Querverbindung. Gegeben: 2, 3.
- Rechenweg: 2+3=5; 3+5=8; 5+8=13; 5·8=40; 13+40=53; 5+3=8. **Ergebnis: 8.**
- Rückwärts ohne Originale nicht eindeutig: Die Quersumme 8 kann 17, 26, 35 und mehr bedeuten (die Quersumme ist verlustbehaftet, R09). Vorwärts und rückwärts müssen die Abhängigkeiten erhalten bleiben.

Der Flaschenhals als Frage: Welche bereits vorhandene Verbindungsregel liefert den noch fehlenden Schritt, wenn Gesuchtes und Gegebenes bekannt sind? Nicht das ganze Mathematikfeld öffnen.

## 5. Die Grenze — so bleibt es

Die Fähigkeit, bekannte Berechnungen in einfache Schritte zu zerlegen, beweist **nicht**, dass die offenen Millennium-Probleme lösbar oder effizient berechenbar sind. Die fehlende mathematische Begründung bleibt fehlend. Keine Zuordnung neuer Zahlenpositionen, kein Beweis einer biologischen Helix, keine automatische Formelauswahl. Quellen sind Buchfundstellen, keine neuen externen Bestätigungen.

## Herkunft

Quelle im Drive-Bestand: [Universalformel, Ringketten und Formelzerlegung, 11.12.2026](https://drive.google.com/file/d/1Tgx_hDZZqUEcZQOCeUi2eM0lttsAOuyG/view) (dort Abschnitt 3 mit Verweis auf `universalprinzip-2026-10-28-original.md`, Band 2). Weiteres Material: Mathematik-Arbeitsregister vom 16.12.2026 (R06–R15, R19), Winzling-Bestandsabgleich 16.12. Die Originalfassungen wurden nicht verändert; dieser Nachtrag zur Ablage wurde 1:1 übernommen und hier lesbar geordnet.

## Nachtrag 28.12.2026: abgegrenzte Lean-Formalisierung

28.12.2026	Dokumentationsabgleich	Vibe	GroTeckMathe	Universalformel

Der oben stehende Gesamtstatus „Dokumentation und Übersetzung, kein Beweis“ wird durch den späteren Lean-Bestand präzisiert. [`GroUniversalformel.lean`](../GroUniversalformel.lean) enthält 17 statisch gezählte Deklarationen. Formalisiert sind unter anderem konkrete Instanzen, die Existenz eines Minimums über einer endlichen nichtleeren Liste, die Verlustbehaftetheit und eine Zerlegungsaussage mit der ausdrücklichen Schranke `a + b < 100000000000`.

Nicht formalisiert oder bewiesen sind eine automatische Formelauswahl, universelle Regeln für Z und K und eine Lösung offener Millennium-Probleme. Der Originaltext oben bleibt unverändert. Siehe auch den [Bestandszettel](../Lean-Bestand-2026-12-28.md).

28.12.2026	Lean-Umfang präzisiert; Originaltext unverändert	Vibe	GroTeckMathe	Universalformel


## GroUniversalformel – veröffentlichter Forschungsbericht

29.12.2026	GroUniversalformel – veröffentlichter Forschungsbericht	Navi	GroTeckMathe	Publikationsverweis

**Dennis Christian Großer** · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505)

[GroUniversalformel – Ein modularer Arbeitsrahmen für zulässige Berechnungen, Erhaltung und endliche Minimierung](https://doi.org/10.5281/zenodo.25754389) (Zenodo, 29.12.2026, Bericht, CC BY 4.0). DOI: `10.5281/zenodo.25754389`.

Der Bericht dokumentiert C = F(A,B), endliche Minimalität, explizite Rückwege und Mengenerhaltung mit abgegrenzten Beweisen. Neuere Lean-Formulierungen sind noch nicht formal kompiliert. Keine universelle Formelauswahl, keine Lösung eines Millenniumsproblems und keine externe Begutachtung behauptet. Codebezug: [fixierter Stand 115b8dd](https://github.com/dcgrosi/GroTeckMathe/tree/115b8dd2f06828415e511590d5a5a03e6f67a71f). Betrieblicher Ursprung: [GroTeck Hausmeisterservice](https://groteck.de/) / KiBi Spezial.

29.12.2026	GroUniversalformel – veröffentlichter Forschungsbericht	Navi	GroTeckMathe	Publikationsverweis


## Nachtrag 29.12.2026 – 72er-Ring und Superverbindungspunkt

29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-MAT-72-UNIVERSAL

Für T(a,b)=(b,a+b) mit Start (2,3) hat die untersuchte Bahn modulo 27 die Länge 72 und modulo 9 die Länge 24. Die Reduktion liefert 24 Schattenzustände mit je drei Urbildern auf dieser Bahn. Mit nullbasierter Position i=r+24q, 0≤r<24, 0≤q<3, ist der Rückweg eindeutig. Ein Zusatzmerkmal mit mindestens drei unterscheidbaren Werten ist notwendig und ausreichend. Dies gilt für die feste Bahn und Indexausrichtung, nicht für den gesamten Paarraum. 72=3·24=6·12=12·6; Teilbarkeit allein beweist keine geometrische Verschachtelung. Die Erweiterung auf 216 folgt im untersuchten Modell modulo 81.

Universalformel C=F(A,B), endliche zulässige Kandidaten und aufgabenbezogene Kosten: am Superverbindungspunkt v sind Ziel t und vorhandenes Wissen W_v zu berücksichtigen. Alle Minimierer bleiben erhalten; bei leerer zulässiger Menge LUECKE. Lokale Kantenminima sind nicht automatisch global optimal. Box-in-Box ist ein rekursiver Architekturansatz, kein bereits formal bewiesener Gesamtsatz.

Bei bekannter Summe 9 und positiven geordneten Paaren genügt A, B oder der gerichtete Unterschied D=A−B als einzelner variabler Parameter; A=(9+D)/2, B=(9−D)/2, P=(81−D²)/4. Ohne bekannte Summe gilt diese Reduktion nicht allgemein.

Anschluss: [GroUniversalformel](../GroUniversalformel.lean), [GroModulbauplan](../GroModulbauplan.lean), [GroPaarmodell](../GroPaarmodell.lean), [GroRaetselVerbund](../GroRaetselVerbund.lean). Prüfstatus: frühere endliche Modelltests; keine neue Lean-Kompilierung, keine Behauptung eines Millennium-Beweises.

29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-MAT-72-UNIVERSAL – dokumentarischer Nachtrag, formale Gesamtprüfung offen.


## Gesamtanschluss 29.12.2026 – Ring, Neunerzerlegung und Modulprinzip

29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-MAT-GESAMT-03

Unterschied und Bezug; C=F(A,B); Erhaltung, Minimalität, Wiederholung; Gesucht → Gegeben → Formel; Zulässigkeit, Vollständigkeit, Erhaltung und getrennte Eindeutigkeitsprüfung. Alle gleichwertigen Minima bewahren. S=A+B, D=A−B, P=AB, S²=D²+4P; bei S=9 genügt A, B oder D. Spiegelungen zur Summe 9 und 11 getrennt. Kette Start 2,3; Ringperioden 6,12,24 in ihren jeweiligen Modellen, 72 modulo 27, 216 modulo 81. Hauptbahn L=24·3^k, i=r+24q; 24 Schatten, je 3^k Urbilder. Ringgrößen 24,72,216,648,1944,5832 haben erste Ziffernsummen 6,9,9,18,18,18 und reduzierte 6,9,9,9,9,9. Zwischenstufen erhalten; 18→1+8=9, weitere Zerlegungen 2+7,3+6,4+5. Mengenzählung Z(0)=1, Z(n+1)=Z(n)+8·9^n, Z(n)=9^n, getrennt von Bahnperioden. Rekursiver Superverbindungspunkt mit Ziel, vorhandenem Wissen, zulässigen Kandidaten, Kosten und Rückweg; Box-in-Box. Winzling/FORM/UBU, DenKi/Goldener Blitz, Modul-Modul, GroCode, GroNetz, La-Ola/Post, Prüfmodul, Lernkreislauf und Luna als Architekturanschlüsse, nicht als nachgewiesene Gesamtausführung. Stopp gültig. Bisherige Modelltests: 8736 Ringpositionen, 7956 Netzwerkfälle, 8 Neunerpaare, 32 Parameterteilmengen. Keine neue Lean-Kompilierung oder Millennium-Lösung.

29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-MAT-GESAMT-03 – dokumentiert, Gesamtformalprüfung offen.


## Selbstprüfung der Universalformel
29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-SELBST-01

Gesucht: kleinste vollständige Darstellung der eigenen Regeln. Gegeben: Ziel, Eingaben, Regel, Zulässigkeit, Kosten, Rückweg, Stopp, Gegenprobe, Herkunft, Wiederholung. 1024 Teilmengen geprüft; nur die volle Menge erfüllt die zehn separat gesetzten Pflichtmerkmale. Dies ist tautologisch bezüglich der Merkmalsdefinition und kein Beweis minimaler Architektur. 121 Kostenlisten der Längen 0 bis 4 mit Kosten 0 bis 2 geprüft; alle Minimierer stimmen mit paarweisem Vergleich überein, leere Liste liefert keine Auswahl. Gegenbeispiele: gleiche Kosten erlauben mehrere Minima; Quersummen 8,17,26 kollidieren; F(x)=1−x auf {0,1} oszilliert. Vollständigkeit und Kosten benötigen externe Kriterien. Selbstanwendung ist kein Beweis universeller Gültigkeit. Originale und Rückwege erhalten.

29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-SELBST-01 – Modellprüfung dokumentiert, Lean-Abnahme offen.


29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-SINN-01
Originalpräzisierung Dennis: „so wenig wie nötig, so viel wie benötigt“. Kleinste sinnvollste Verbindung bedeutet weder kürzester noch schnellster, billigster oder längster Weg. Gesucht und Gegeben bestimmen die notwendigen Funktionen; Sinnhaftigkeit, Erhaltung, Vollständigkeit, Freigabe und Rückweg vor Minimierung prüfen. Kosten sind aufgabenbezogen, nicht automatisch Weglänge. Die 35/250 Gegenbeispiele betreffen ausschließlich lokale additive Wegoptimierung, nicht die Universalformel insgesamt. Mehrere gleichwertige zulässige Minima erhalten; leere Menge als LÜCKE. Keine automatische Sinnbestimmung bewiesen.
29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-SINN-01 – Originalpräzisierung dokumentiert; formale Umsetzung separat prüfen.


## Gesamtanschluss: Betrachtungsrichtung, Ebene und Erhaltung
29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-KOMPASS-01
Originalgrundsatz: die kleinste, sinnvollste Verbindung; so wenig wie nötig, so viel wie benötigt. Sinnhaftigkeit als Ja-Nein-Filter plus Kostenminimum ist nicht gleich sinnvollster Verbindung. Gesucht → Gegeben → Formel. Entwurf C*=F(A,B|R,E), A gegeben, B gesucht, R Betrachtungsrichtung (Kompass), E Betrachtungsebene (Zoom); keine allgemeine Auswahlfunktion bewiesen. Ein Ganzes kann auf anderer Ebene eine Million Bestandteile darstellen. Box-in-Box, dezentraler Superverbindungspunkt, UBU, Erhaltung, Rückweg, Wiederholung und Stopp. Nur benötigte Auflösung wählen. Modellprobe: 1.000.000 Indexzerlegungen i=1000q+r ohne Abweichung; 8736 Ringpositionen mit 24 Schatten und je 1,3,9,27,81,243 Urbildern, Indexzerlegung korrekt. L_k=24·3^k, D(n)=1+(n−1) mod 9 für positive n. D(L_0)=6, D(L_k)=9 für k≥1, da 9|24·3^k. 1001 Ebenen per BigInt geprüft, keine Abweichung; unter ersten sechs Größen 10/15 Paarvergleiche mit gleicher reduzierter Quersumme. Erhaltung einer Eigenschaft ist nicht Erhaltung aller Information. Für Teilbarkeit genügt D, für genaue Größe bei bekannter Startgröße der Ebenenindex, für Position auf fester Bahn Schattenposition und Zusatzindex. Frühere Gegenproben 6587 Fälle zu Eindeutigkeit, Fixpunkt, Quersummenkollision, lokaler Wegoptimierung; 1215 Filter/Kostenfälle, davon 354 mit höherem zulässigem Minimum. Letztere sind nur Teilmodelle, nicht Formalisierung der kleinsten, sinnvollsten Verbindung. Lean-Selbstprüfung im Prüfzweig, Compilerabnahme hier nicht bestätigt; Kompassoriginale nicht erneut geprüft. Keine Millennium-Lösung behauptet.
29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-KOMPASS-01 – Modelltests und allgemeine Quersummenbegründung dokumentiert; Gesamtformalprüfung offen.


## Gesamtanschluss der mathematischen Fachgebiete
29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-FACHGEBIETE-01
Die [34 Fachgebiete](Fachgebiete-34.md), der [Nachtrag mit elf Arbeitsübersetzungen](Fachgebiete-Nachtrag.md) und die [sieben Millennium-Arbeitsübersetzungen](Sieben-Uebersetzungen.md) gehören als eigenständige Betrachtungsrichtungen zur Universalformel. Originale bleiben unverändert. Keine vollständige Herleitung aller Mathematik behauptet. Kompass wählt Fachfrage, Zoom die benötigte Auflösung. Konkreter Anschluss an [GroRaetselVerbund](../GroRaetselVerbund.lean): GroQuersummeFrageVerlust, GroSchattenHinreichend, GroSchattenRueckweg, GroKettenpaarAnschluss. Für Darstellung H und Zielfrage Q ist Q=g∘H genau dann möglich (auf dem Bild von H), wenn H(x)=H(y) stets Q(x)=Q(y) impliziert. Dies ist ein Hinreichendkeitskriterium, noch keine allgemeine Auswahl der kleinsten, sinnvollsten Verbindung. Poincaré Kontrollfall, sechs Millennium-Probleme offen. Fachoriginale und unabhängige Rückübersetzung je Gebiet erforderlich.
29.12.2026 | GroUniversalformel | Dennis C. Großer | GroTeckMathe | GT-UNIVERSAL-FACHGEBIETE-01 – Originalregister gelesen, dokumentarisch verbunden, keine neue Compilerprüfung.


## GroUniversalformel – veröffentlichter Forschungsverbund

29.12.2026	GroUniversalformel – Forschungsverbund	Navi	GroTeckMathe	Informationserhaltung

[Modularer Forschungsrahmen für Informationserhaltung, Beziehungen und dezentrale Systeme](../Forschungsverbund/README.md). 398 bereits öffentlich gezählte Deklarationen im fixierten Ausgangsstand sowie neun zusätzliche lokal bestätigte Lean-Deklarationen; sieben Millennium-Arbeitsmodule, 34 Fachmodule, Satzmatrix, Ketten- und Zweiknotenmodell, reproduzierbare Python-Proben und Übersetzungstabelle aus Box 1. Keine eigene allgemeine Lösung eines offenen Millennium-Problems; Neuheit und produktive Netzimplementierung nicht nachgewiesen. Interne Werkstatt und Betriebsabläufe bleiben privat. Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · [Zenodo-Basisbericht](https://doi.org/10.5281/zenodo.25754389) (fixierte frühere Fassung).

29.12.2026	Öffentliche Forschungsfassung nach Freigabe	Navi	GroTeckMathe	Informationserhaltung

## GT-MAT-DREIER-RUECKWEG-3012 · Formale Abnahme 30.12.2026
[Teilbeweis mit Quellen](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Dreier-Phasenrueckweg.md) · [Lean-Modul](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroDreierPhasenrueckweg.lean) · [PR #88](https://github.com/dcgrosi/GroTeckMathe/pull/88) nach Freigabe übernommen. 28 formal geprüfte Theoreme, 45/45 Lean-Dateien [grün](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52725738191), keine sorryAx. Für die feste Startbahn (2,3) modulo 3^k (k≥1): arithmetische Matrixhebung, eindeutige Ringphase, Minimalperiode 8·3^(k−1), ternäre Rückwegziffer. Anschluss R-04/U01/U03, R-06; keine vier unabhängigen Lösungen, kein Nachweis der absoluten unendlichen Position, keine Millennium-Lösung. Frühere private Faserberichte bleiben geschützt. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial.


## Lean-Abnahme GT-MAT-SPIEGEL-3012 · 30.12.2026
Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial. [PR #89](https://github.com/dcgrosi/GroTeckMathe/pull/89) nach ausdrücklicher Freigabe um 12:26 MEZ in main übernommen (53c89b5335f298ff5385b3cceb69bd2f326aa738). [GroSpiegelungsTeilbeweise.lean](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroSpiegelungsTeilbeweise.lean): 24 formal geprüfte Aussagen, 24 Axiomabfragen ohne sorryAx; vollständige Klassifikation mit Korrektheit, Vollständigkeit und ohne Doppelzählung der 24 Spiegel des festen Achtmodells, allgemeine Mittenrekursion und allgemeines Zwei-Beobachtungs-Kriterium auf Restklassen n≥3. [Hauptzweig-CI](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52740309159): 46/46 Lean-Dateien erfolgreich. Die Aussage für beliebige endliche Permutationen aus dem schriftlichen Bericht ist nicht Teil dieser formalen Abnahme. Keine allgemeine Millennium-Lösung, keine neue private Quelle öffentlich. [Schriftliche Teilbeweise](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Spiegelungs-Teilbeweise.md).


## GT-MAT-MITTEN-BRUECKE-3012 · 30.12.2026 · öffentliche Teilantwort
[Mitten-Brücke](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Teilloesungen/Mitten-Bruecke.md): für die ungekürzte Folge g₀=1,g₁=2 gilt bei i=4+3j, Mⱼ=gᵢ/2, Mⱼ₊₁=Mⱼ+gᵢ₊₁. Die Mitte 4=1+3 erweitert ihre nichtbenachbarte Fibonacci-Zerlegung um 13,55,233,…, ohne alte Summanden zu entfernen. Bei vorgeprüftem Muster mit k Teilen ist der Index des verdoppelten Wertes i=3k−2. Gegenfall 6 zeigt, dass k allein nicht hinreichend ist. 1.000 Mitten, Zerlegungen, Schatten und Indizes unabhängig gegengeprüft; GroCode-Baustein dokumentiert, neue Lean-Abnahme der Brücke offen. R-03/R-04/U01/U03, Schattenketten-Positionsformel und Universalformel als Such- bzw. Prüfanschlüsse, keine allgemeine Rätsellösung. Dennis Christian Großer · ORCID 0009-0001-0727-9505 · GroTeck Hausmeisterservice / KiBi Spezial · öffentliche Freigabe am 30.12.2026, 12:30 MEZ. Originale erhalten.


## Offener Forschungsauftrag GT-UF-SELBSTPRAXIS-3012 · 30.12.2026
Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · GroTeck Hausmeisterservice / KiBi Spezial · Oberforschung „Wie weit komme ich mit Reden?“
[Universalformel im eigenen Werdegang: neun konkrete Fallbeispiele, Quellcode, Gegenproben und Einladung zur unabhängigen Prüfung](https://github.com/dcgrosi/GroTeckMathe/blob/main/Forschungsverbund/Universalformel-Praxisauftrag.md). Neue isolierte JavaScript-Modellprobe: 10.884/10.884 Assertions erfolgreich; positive und negative Fälle. Externe Projektbeiträge und vorhandene Lean-Nachweise separat ausgewiesen. Ziel: selbstbestimmter Handlungsspielraum; universelle Gültigkeit, allgemeine Millennium-Lösung und unabhängige Replikation ausdrücklich offen. Bezugsbericht [Zenodo 10.5281/zenodo.25793452](https://doi.org/10.5281/zenodo.25793452). Keine neue DOI.
30.12.2026 · GT-UF-SELBSTPRAXIS-3012 · Navi, im Auftrag Dennis Christian Großer · öffentliche Modellprobe und Forschungsauftrag
