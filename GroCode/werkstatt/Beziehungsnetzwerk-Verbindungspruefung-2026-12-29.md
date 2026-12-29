# Beziehungsnetzwerk – Verbindungsregeln und Bestandsprüfung
29.12.2026 · Arbeitszweig `dennis/modulzettelplan-2026-12-29`
Wurzel und fachlicher Auftrag: Dennis C. Großer · Recherche, Abgleich und Prüfprotokoll: ChatGPT

## 0. Zweck und Geltungsbereich

Dieser Zettel hält fest, **wie** sinnvolle Verbindungen im Beziehungsnetzwerk gesucht, geprüft, angelegt oder bewusst offengelassen werden. Er ist eine Arbeitsregel und Bestandsaufnahme, kein Beweis, dass alle denkbaren Verbindungen gefunden wurden.

Ausgangspunkt ist Dennis' Grundsatz BOX-V5: **„Die kleinste sinnvollste Verbindung – nicht den kleinsten Kern.“** Der Eintrag erläutert ihn ausdrücklich als zwei Unterschiedene plus einen Bezug. Die Verbindung soll also so klein sein, dass sie genau das Gemeinte ausdrückt, aber nicht so klein, dass die Bedeutung verloren geht.

**Arbeitsziel:** Nicht möglichst viele Kanten erzeugen. Für jede sinnvolle Verbindung den kleinsten tragfähigen Bezug finden; für nicht belegte oder nicht passende Verbindungen eine sichtbare Lücke lassen.

## 1. Was als Verbindung zählt

Eine fachliche Verbindung besteht aus mindestens drei unterscheidbaren Teilen:

1. **A – erster Unterschied:** ein eindeutig benannter Knoten.
2. **B – zweiter Unterschied:** ein anderer eindeutig benannter Knoten.
3. **R – Bezug:** ein eigenes Beziehungsobjekt, das präzise sagt, *was* A mit B verbindet.

Die Beziehung ist kein bloßes Etikett zwischen zwei Namen. Sie braucht einen eigenen stabilen Bezug, eine Aussage und eine Herkunft.

### Keine Verbindung allein aufgrund von

- derselben menschlichen Wurzel oder desselben Besitzers;
- gemeinsamem Auftreten in einer Datei oder Liste;
- ähnlichen Wörtern oder einer groben Themenähnlichkeit;
- derselben Kategorie, Programmiersprache oder Plattform;
- einer Suchmaschinen- oder Register-Trefferposition;
- einem möglichen Nutzen, der noch nicht untersucht wurde.

Solche Merkmale dürfen einen **Prüfkandidaten** auslösen. Sie sind selbst kein fachlicher Beleg.

## 2. Kleinste sinnvolle Verbindung – Prüfschritte

Jeder Kandidat wird in dieser Reihenfolge behandelt:

1. **Knoten klären:** Sind A und B wirklich zwei verschiedene Dinge? Haben sie stabile Kennungen und eindeutige Beschreibungen?
2. **Frage formulieren:** Was genau soll zwischen A und B gelten? Eine Beziehung darf nicht nur „gehört irgendwie dazu“ heißen.
3. **Bezug minimieren:** Welcher kleinste Satz beschreibt den Zusammenhang vollständig, ohne Bedingung, Richtung oder Einschränkung wegzulassen?
4. **Bezugstyp bestimmen:** zum Beispiel technische Abhängigkeit, Herkunft/Abstammung, Bestandteil, Datenquelle, fachliche Anwendung, Vergleich/Analogie oder reine Navigationshilfe. Diese Typen dürfen nicht miteinander verwechselt werden.
5. **Richtung prüfen:** Bedeutet A→B dasselbe wie B→A? Wenn nicht, wird die Aussage gerichtet formuliert. Ein Rückweg im Netzwerk ist nur Navigation und kehrt die fachliche Aussage nicht um.
6. **Bedingungen und Grenzen notieren:** Unter welchen Voraussetzungen gilt der Bezug? Was folgt ausdrücklich *nicht* daraus?
7. **Quelle prüfen:** Welche konkrete Datei, Textstelle, Messung oder externe Fachquelle stützt genau diese Aussage?
8. **Status setzen:** offen / bestätigt / widerlegt / abgeleitet / veraltet – soweit das Datenmodell es unterstützt. Ein Kandidat bleibt offen, bis die Aussage belegt und geprüft ist.
9. **Doppelten Bezug suchen:** Besteht derselbe Bezug bereits? Wenn ja, ergänzen wir nicht blind eine zweite Kante. Neue Evidenz wird als neue, rückverfolgbare Ergänzung geführt.
10. **Gegenprobe machen:** mindestens ein positiver Test (die Verbindung wird gefunden) und ein negativer Test (ein ähnlich klingender, aber nicht belegter Zusammenhang wird *nicht* als Verbindung ausgegeben).
11. **Freigabe trennen:** Fachliche Bestätigung ist keine Berechtigung, private oder geschäftliche Inhalte weiterzugeben. Bereich/Freigabe bleibt eine eigene Prüfung.
12. **Append-only dokumentieren:** Originale bleiben unverändert. Korrekturen und neue Erkenntnisse kommen datiert hinzu und verweisen auf den alten Stand.

### Entscheidungsregel

- **Anlegen:** präziser Bezug + geeignete Quelle + passende Gegenprobe.
- **Als offen vormerken:** sinnvoller Prüfgedanke, aber Quelle oder Gegenprobe fehlt.
- **Nicht verbinden:** nur Wortähnlichkeit, gemeinsamer Besitzer/Wurzel, bloße Kategorie oder kein sinnvoller Bezug.
- **Widerlegen/abgrenzen:** Quelle oder Gegenprobe zeigt, dass die vermutete Beziehung nicht gilt. Die Frage bleibt nachvollziehbar, aber wird nicht als bestätigte Kante geführt.

## 3. Herkunft, Status und Bereich

Jede Beziehung soll später mindestens diese Informationen tragen:

| Feld | Zweck |
|---|---|
| stabile Kennung | Beziehung eindeutig wiederfinden |
| von / nach | beide Endpunkte |
| Beziehungstyp | was für ein Bezug es ist |
| genaue Aussage | was tatsächlich gilt |
| Richtung | gerichtet, ungerichtet oder nur Navigationsrückweg |
| Bedingung / Geltungsbereich | wann und wo es gilt |
| Quelle | konkrete Fundstelle / URL / Prüfdatei |
| Status | offen, bestätigt, widerlegt, abgeleitet, veraltet |
| Zeitpunkt | wann die Beziehung erfasst bzw. geprüft wurde |
| entstanden aus | frühere Fassung oder Belege |
| Bereich / Freigabe | privat, Arbeit, öffentlich – separat von fachlicher Gültigkeit |

**Wichtige Bestandsgrenze:** Der vorhandene Python-BeziehungsSuchkern 0.1 speichert aktuell Kennung, Art, Name, Beschreibung, Quelle, Status, Wurzel, Endpunkte, Rückbezug und Zeitpunkt. Er hat noch kein eigenes Feld für Richtung, Bedingung, Beziehungstyp, Geltungsbereich oder Freigabe. Sein Statusfeld erlaubt derzeit nur `offen`, `bestätigt` und `abgehakt`. Die oben genannten zusätzlichen Felder sind deshalb **Anforderungen für einen späteren Ausbau**, nicht Eigenschaften, die der aktuelle Code bereits erfüllt.

## 4. Was der vorhandene Suchkern wirklich leistet

Quelle: `GroCode/werkstatt/GroDenKiBeziehungsSuchkern.py`.

**Befund (P):**
- Einträge und Beziehungen sind adressierbare Objekte.
- Jedes Objekt erhält einen Wurzelbezug zu `DENNIS`; der Codekommentar sagt ausdrücklich, dass dieser Wurzelbezug kein fachlicher Beleg ist.
- Beziehungen haben zwei Endpunkte und einen eigenen Rückbezug.
- SQLite schützt vorhandene Kennungen vor Änderung und Löschen (Append-only).
- `weg(fachlich=True)` lässt den Wurzelpfad aus; Beziehungskanten werden technisch in beide Richtungen durchlaufen.
- `suche()` findet normalisierte Textteile in Namen, Kennungen, Beschreibungen, Quellen und Rückbezügen. Ein Texttreffer ist kein semantisches Verstehen.
- `querkandidat()` prüft derzeit nur, ob zwei verschiedene vorhandene Punkte bereits durch eine aktive Beziehung verbunden sind. Es beurteilt nicht, ob der Bezug fachlich sinnvoll ist.
- Der Suchkern ist laut Quelltext ein separater Sandkasten, nicht DenKi-Schema 2, und hat keinen Netzwerkzugriff.

**Einordnung (M):** Der Suchkern ist ein brauchbarer, nachvollziehbarer Speicher- und Navigationskern für Beziehungen. Er ist noch kein vollständiger Beziehungsprüfer und kein produktiv angeschlossener DenKi-/Luna-Speicher.

## 5. Bestandsprüfung – bereits belegte Projektbezüge

Diese Tabelle unterscheidet dokumentierte Projektzusammenhänge von fachlichen Beziehungen. „Dokumentiert“ bedeutet: Die Projektdateien benennen den Zusammenhang. Es bedeutet nicht automatisch, dass jede technische Integration aktuell ausführbar oder vollständig ist.

| Von | Nach | kleinster belegter Bezug | Status / Grenze |
|---|---|---|---|
| Luna | DenKi | Dennis' dokumentierte Entstehungslinie: Luna war zuerst da; DenKi ist der daraus gebaute Ableger | **dokumentiert** in Band 6; Abstammungsbezug, keine Gleichsetzung |
| Denki-App | Android-Prüfstand | README nennt GroCode-Interpreter, Luna-Dialog, Winzling und Golden Tests im Android-Projekt | **dokumentiert**; sagt nichts über vollständige Produktivintegration |
| LunaApp | Luna v4 | README führt `app/v4/` als lokale v4-Arbeitskopie/Prüfstand | **dokumentiert** |
| LunaApp | Winzling-Lernen | README grenzt Winzling-Lernen und Lerngewichte ausdrücklich als noch nicht portiert ab | **bewusst keine bestätigte Laufzeitverbindung** |
| GroTeckMathe | GroTest | GT-BIO-QUER-03 prüft den Abruf von 351 Fachpaaren aus dem Wissenschaftskreuznetz | **technischer Prüfbezug dokumentiert**; bewertet nicht die fachliche Wahrheit der Paarinhalte |
| GroTeck | GroTeckFuerJeden | GroTeck wird als Musterbetrieb des Mikro-Franchise-Konzepts geführt | **dokumentiert** |
| GroTeck | wifi-GroTeck | WLAN-/Router-Konfiguration und Netzwerkdokumentation für GroTeck-Standorte | **dokumentiert**; kein Nachweis einer automatischen Datenkopplung |
| GroTeck | Denki | README benennt Denki als Forschung lokaler KI und GroTeck als übergeordneten Zusammenhang | **Projektfamilie dokumentiert**; keine technische Abhängigkeit daraus ableiten |
| GroTeckMathe | Denki | README von Denki nennt GroTeckMathe als verwandtes mathematisches Forschungsprojekt | **Projektfamilie dokumentiert**; fachliche Einzelbezüge müssen separat belegt werden |
| GroCode | BeziehungsSuchkern | Werkstatt verwendet den Python-Suchkern; GroCode-Suchwahl und Modulwahl sind separate GroCode-Module | **im selben Werkstattbestand dokumentiert**; noch keine vollständige semantische Einbindung der GroCode-Suchwahl in den Planer |



## 5a. Erweiterter Repository-Abgleich – 29.12.2026

Die zugänglichen Repository-Listen und README-Dateien wurden zusätzlich abgeglichen. Die folgende Ergänzung hält nur explizite Verweise und eindeutig beschriebene Rollen fest. Ein README-Verweis ist ein **dokumentierter Projektbezug**, keine automatisch bewiesene Laufzeitabhängigkeit.

| Von | Nach | kleinster dokumentierter Bezug | Einordnung |
|---|---|---|---|
| Gro | Module | Gro bezeichnet Module als Leitprojekt des Grundsystems; Module beschreibt Gro als Grundsystem | **dokumentierte Architekturzuordnung** |
| Gro | GroTeckMathe | Gro ordnet den Superverbindungspunkt diesem Leitprojekt zu | **dokumentierte Architekturzuordnung**, keine Behauptung, alle Komponenten seien verbunden |
| Gro | LunaApp | Gro führt LunaApp als Spiegelwesen-Projekt | **dokumentierte Projektrolle** |
| Gro | Denki | Gro führt Denki als Forschung lokaler KI | **dokumentierte Projektrolle** |
| Gro | Denki-App | Gro nennt die Windows-/Android-App als verwandtes Projekt | **dokumentierter Projektverweis** |
| Gro | GroTeck | Gro führt den Hausmeisterservice als Betriebszweig | **dokumentierte Projektrolle** |
| Module | Anzeige | Module nennt Anzeige als Modulregister-Demo | **dokumentierter Anwendungsbezug**; keine automatische Verbindung im Betrieb nachgewiesen |
| Anzeige | GroTeckMathe | Anzeige führt GroTeckMathe als verwandtes Projekt für Mathematik/Lean | **dokumentierter Projektverweis** |
| Anzeige | Denki | Anzeige führt Denki als lokale-KI-Forschung | **dokumentierter Projektverweis** |
| Anzeige | LunaApp | Anzeige führt LunaApp als Luna-v4-Projekt | **dokumentierter Projektverweis** |
| Anzeige | Denki-App | Anzeige führt Denki-App als Windows-/Android-App | **dokumentierter Projektverweis** |
| Denki | Denki-App | Denki nennt Denki-App als verwandtes Projekt | **dokumentierter Projektverweis**; keine automatische Speicher-Synchronisierung belegt |
| Denki | LunaApp | Denki nennt LunaApp als verwandtes Projekt; LunaApp beschreibt sich als Luna-v4-Arbeitskopie/Prüfstand | **dokumentierter Projektverweis**; die konkrete Abstammungs- und Versionskette bleibt getrennt zu prüfen |
| Denki | GroTeckMathe | Denki nennt GroTeckMathe als verwandtes mathematisches Forschungsprojekt | **dokumentierter Projektverweis** |
| Winzling | LunaApp | Winzling-README sagt „Winzling in der App“; LunaApp grenzt Winzling-Lernen und Lerngewichte in der nativen Android-Fassung ausdrücklich als nicht portiert ab | **Bezug dokumentiert, aber Laufzeitumfang eingeschränkt**; kein vollständiger Lernverbund behaupten |
| Winzling | GroTest | Winzling nennt GroTest als Prüfberichte-Projekt | **dokumentierter Prüfbezug** |
| GroTeck | GroTeckFuerJeden | GroTeck für jeden beschreibt GroTeck als Musterbetrieb | **dokumentierte Geschäfts-/Vorlagenbeziehung** |
| GroTeck | wifi-GroTeck | wifi-GroTeck dokumentiert Netzwerk-Konfiguration für GroTeck-Standorte | **dokumentierter Betriebsbezug** |
| GroTeck | Wifi | Wifi dokumentiert denselben Standort-/Netzwerkbereich | **Überschneidung festgestellt**; mögliche Doppelablage, nicht zusammengeführt |
| GroTeck | Denki | GroTeck führt Denki als verwandtes Forschungsprojekt; KiBi Spezial wird als KI-gestützter zweiter Zweig beschrieben | **dokumentierter organisatorischer Bezug**, technische Verknüpfung offen |

### Bewusst nicht als Verbindung angelegt

| Projekte / Dateien | Warum keine Kante angelegt wird |
|---|---|
| deutschlandGeoJSON ↔ datacenters-map | Beide behandeln Geodaten in Deutschland; die geprüften READMEs belegen keine direkte Datenübernahme oder gemeinsame Schnittstelle. deutschlandGeoJSON ist als archiviert gekennzeichnet. |
| deutschland ↔ deutschlandGeoJSON | Gleiches Geografie-Thema reicht nicht; keine konkrete Abhängigkeit im geprüften README belegt. |
| Simply Simplify Language ↔ GroCode / Denki | Es gibt einen sinnvollen Vergleich beim Erhalt von Bedingungen und Bedeutung. Das ist ein übertragbarer Gedanke, aber keine gemeinsame technische Abhängigkeit oder Datenbeziehung. |
| codefor.de ↔ GroTeck-Projekte | Repository beschreibt die Code-for-Germany-Website auf Hugo/Markdown. Die thematische Nähe zu Open Source ist kein Projektbezug. |
| Lean (QuantConnect-Fork) ↔ GroTeckMathe Lean-Beweise | Gleicher Name „Lean“ bezeichnet unterschiedliche Dinge: QuantConnect Lean ist eine Trading-Engine; Lean in GroTeckMathe ist der Theorem-Prover Lean 4. **Namensgleichheit, keine Verbindung.** |
| Blitzbild, Propario, Mathesar | Die geprüften README-Dateien beschreiben eigenständige fremde Upstream-Projekte/Forks. Kein belastbarer funktionaler Bezug zu GroTeck/DenKi/Luna festgestellt. |
| claude-fuer-deutsches-recht | Deutsches Rechts-Plugin-Projekt. Die bloße Nutzung von KI und deutscher Sprache ist kein ausreichender Bezug zu DenKi oder GroCode. |
| GroR-tzel, pixel | README-/Einstiegsinformationen sind für eine fachliche Einordnung unzureichend bzw. verweisen auf eine nicht auffindbare Datei. Bleiben offen statt geraten. |

### Umfang des Repository-Abgleichs

Geprüfte README-/Einstiegsdateien (soweit vorhanden und zugänglich): `Gro`, `Module`, `Anzeige`, `GroTeck`, `GroTeckFuerJeden`, `Wifi`, `wifi-GroTeck`, `Denki`, `Denki-App`, `LunaApp`, `Winzling`, `GroTeckMathe`, `GroTest`, `Wissenschaftsraetsel.md`, `Zettelkasten.md`, `Forschungsregister.md`, `deutschlandGeoJSON`, `deutschland`, `datacenters-map`, `simply-simplify-language`, `codefor.de`, `claude-fuer-deutsches-recht`, `Lean`, `blitzbild-app`, `propario`, `mathesar`, `GroR-tzel` und `pixel`.

**Vollständigkeitsgrenze:** Das ist ein README- und ausgewählter Quelltext-Abgleich der erreichbaren Repositories, keine vollständige Prüfung jeder Datei, jedes Branches, jeder privaten Drive-Quelle oder jedes externen Dienstes. Fehlende README-Dateien und private Außenlager wurden nicht durch Annahmen ersetzt.


## 6. Fachliche Bezüge – geprüft, offen oder bewusst nicht angelegt

### 6.1 Mathematik → Chemie

**Beziehungskandidat:** quantitative mathematische Methoden werden in der Chemie unter anderem für Stoffmengenverhältnisse (Stöchiometrie), Datenauswertung und Vorhersagen eingesetzt.

- Quelle: Royal Society of Chemistry, *Answering the Big Questions: our chemistry curriculum in detail*.
- Quelle: OpenStax, *Chemistry 2e*, Abschnitt 4.3 Reaction Stoichiometry.
- Gegenprobe: gemeinsamer Wurzelbezug allein liefert keinen fachlichen Weg; erst das eigene Beziehungsobjekt stellt den fachlichen Weg her.
- Prüfroutine: `Beziehungsnetzwerk-Chemie-Anschlussprobe.py`.
- Dokumentierter GitHub-Actions-Schritt: Lauf `52424518247`, Schritt „Neue Werkstatt-Gegenproben ausführen“ erfolgreich; der gesamte Lauf scheiterte danach am separaten LunaApp-Checkout. Der Chemie-Prüfschritt selbst war erfolgreich.

**Geltungsgrenze:** bestätigt wird nur der enge Einsatz quantitativer Mathematik in chemischen Modellen und stöchiometrischen Rechnungen. Daraus folgt weder eine Gleichsetzung von Mathematik und Chemie noch, dass jede mathematische Aussage chemisch relevant ist.

**Technische Grenze:** Die aktuelle Wegsuche läuft auch rückwärts. Das ist eine Navigationsmöglichkeit, keine Umkehrung der fachlichen Aussage. Ein echtes Richtungsfeld fehlt im Schema noch.

### 6.2 Mathematik ↔ Physik

Das Wissenschaftskreuznetz enthält Suchgruppen zu Messung/Unsicherheit sowie Modellen/Geltung und benennt Mathematik und Physik als Fachknoten.

**Status: offen als konkreter Fachbezug.** Die allgemeine Nähe der Disziplinen ist kein ausreichender Beleg für eine einzelne Kante. Als nächster Kandidat kann eine präzise Aussage über mathematische Modelle oder Messunsicherheit geprüft werden; vorher muss die konkrete Paarzeile samt Quelle aus dem Original-Paarregister vorliegen.

### 6.3 Biologie ↔ Elektrotechnik

Das Wissenschaftskreuznetz nennt ausdrücklich das Beispiel „biologischer Regelkreis ↔ Elektrotechnik“ und die Frage nach Stabilität, Verzögerung und Verstärkung.

**Status: ausdrücklich offen.** Das Register sagt selbst „bisher nicht ausgeführt“. Daher wird keine bestätigte Beziehung angelegt. Erst zwei konkrete Regelkreise und eine vergleichbare Mess-/Modellbedingung auswählen, dann prüfen.

### 6.4 Weitere Fachknoten

Das Wissenschaftskreuznetz dokumentiert 27 Fachknoten, 351 Fachpaare und 31 offene Querfragen. Es stellt ausdrücklich klar: Die Paare sind Suchbeziehungen zum Navigieren und Fragenführen, kein Nachweis gemeinsamer Wirkmechanismen. Die sechs im `Zettelkasten.md` aufgeführten Querwege sind dokumentarische Registereingänge; Rückverweise sind dort noch offen.

**Folge:** Die 351 Paare werden nicht automatisch als 351 bestätigte fachliche Beziehungen übernommen. Die Original-Paarliste und ihre Quellenzeilen liegen laut Repository im Außenlager. Ohne diese konkreten Zeilen bleibt der einzelne Bezug offen.

## 7. Geprüfte negative Beispiele – Verbindungen, die wir nicht erzwingen

- Mathematik und Chemie nur deshalb verbinden, weil beide unter `DENNIS` hängen: **abgewiesen**.
- Zwei Projekte nur deshalb verbinden, weil beide Python verwenden: **kein fachlicher oder technischer Beleg**.
- Ein Treffer in einer Suchliste als Beweis der inhaltlichen Aussage ausgeben: **abgewiesen**.
- Den Rückweg einer Suchnavigation als Umkehrung einer Kausal- oder Anwendungsbehauptung ausgeben: **abgewiesen**.
- Die bloße Nennung von Winzling in einem App-Projekt als Beweis für portiertes Winzling-Lernen und gespeicherte Gewichte werten: **abgewiesen**.
- Die 351 Fachpaare als 351 bewiesene Wirkzusammenhänge bezeichnen: **abgewiesen**.

## 8. Ausführungs- und Prüfhistorie

| Datum / Lauf | Prüfung | Ergebnis |
|---|---|---|
| 24.12.2026, dokumentierter Bestand | GroCode-Anschlussprobe | 196/196; laut bestehendem Prüfbericht, nicht in diesem Arbeitsgang neu ausgeführt |
| 29.12.2026, Lauf 52423076953 | synthetische Modulwerkstatt | 23/23 in den sichtbaren Laufprotokollen; Gesamtstatus damals nicht separat abschließend geprüft |
| 29.12.2026, Lauf 52424518247 | Konditionalsatz, Modulplaner, Suchkern und Chemie-Anschlussprobe | Werkstatt-Prüfschritt erfolgreich; Gesamtworkflow **failure**, weil der zusätzliche Checkout des separaten LunaApp-Repositories scheiterte; Luna-Probe wurde übersprungen |
| 29.12.2026, Lauf 52424813407 | korrigierter GroTeckMathe-Gesamtworkflow | **success**; Konditionalsatz, 15/15 Modulplaner, 8/8 Suchkern, 8/8 Chemie-Anschlussprobe und vollständiger synthetischer Werkstattlauf erfolgreich |
| 29.12.2026, Lauf 52418068017 | separater LunaApp-Workflow | **success**; Formelbericht, Syntax, Launcher, Modulkern, Kugelweg, HTTP und Werkstatt erfolgreich |
| 29.12.2026 | Korrektur Workflow-Grenze | LunaApp-Checkout aus dem GroTeckMathe-Workflow entfernt; beide Repositories prüfen nun in ihrem eigenen Workflow |

**Wichtig:** Der Gesamtworkflow 52424518247 ist nicht als bestanden zu führen. Die drei Werkstattprüfungen liefen vor dem fehlgeschlagenen LunaApp-Checkout erfolgreich durch. Der Workflow wurde anschließend korrigiert, damit fremde Repository-Berechtigungen nicht den GroTeckMathe-Prüflauf blockieren.

## 9. Noch offene Prüfaufgaben

1. Original-Paarregister der 351 Fachpaare aus dem Außenlager heranziehen; nur konkrete, quellenbelegte Beziehungen einzeln übernehmen.
2. Für Mathematik ↔ Physik einen einzelnen, eng formulierten Bezug mit Quelle und Gegenprobe wählen.
3. Biologie ↔ Elektrotechnik als offene Vergleichsfrage bearbeiten, nicht vorzeitig bestätigen.
4. BeziehungsSuchkern um Richtung, Typ, Bedingung und Geltungsbereich erweitern – erst nach eigenem Schemaentwurf und Gegenproben; bestehende Daten bleiben lesbar.
5. Bereichsfreigabe (privat/Arbeit/öffentlich) getrennt von fachlicher Gültigkeit prüfen.
6. Jede neu bestätigte Beziehung bekommt eine positive und mindestens eine negative Gegenprobe.

## 10. Erhaltungsregel

Dieser Verbindungszettel ergänzt den Bestand. Er ändert keine Originaldateien, importiert keine privaten Quelldaten, schreibt nicht in DenKi oder Luna und behauptet keine Vollständigkeit des gesamten persönlichen Netzwerks. Neue Beziehungen werden nur einzeln, begründet und nachvollziehbar ergänzt.

**Kurzregel:** Zwei Unterschiede. Ein genauer Bezug. Eine Quelle. Eine Gegenprobe. Keine erzwungene Verbindung.

29.12.2026	Verbindungsregeln und Bestandsprüfung angelegt; Gesamtworkflow mit Luna-Checkout-Fehler getrennt dokumentiert	ChatGPT	GroTeckMathe	Beziehungsnetzwerk


## 11. Erste Fachpaar-Gegenprobe – Biologie ↔ Elektrotechnik (29.12.2026)

Das Kreuznetz selbst nennt „Biologischer Regelkreis ↔ Elektrotechnik“ als Beispiel-Rätsel. Die Original-Paarzeile aus dem externen Paarregister lag bei dieser Prüfung nicht vor; deshalb wird ausdrücklich nur der im GitHub-Kartendokument genannte Beispielbezug bearbeitet.

- **Unterschied A:** biologischer Regelkreis (OpenStax: Sensor/Rezeptor, Kontrollzentrum, Effektor; negative und positive Rückkopplung).
- **Unterschied B:** technischer/elektrischer Regelkreis (University of Texas: Messung des Ausgangs, Vergleich mit Referenz, Regler, Aktor/Anlage).
- **Kleinster Bezug:** gemeinsame abstrakte Rückkopplungsstruktur – Zustand erfassen, mit Referenz vergleichen, Prozess beeinflussen und erneut messen.
- **Status:** bestätigt als strukturelle Vergleichsbeziehung, nicht als Gleichheit der Bauteile oder Wirkmechanismen.
- **Gegenproben:** offene Regelung ohne Rückmeldung; biologische positive Rückkopplung; unzulässige Gleichsetzung von Sensor/Rezeptor oder Aktor/Effektor; quantitative Aussagen ohne konkrete Systeme und Einheiten.
- **Quellen:** OpenStax *Anatomy and Physiology 2e*, https://openstax.org/books/anatomy-and-physiology-2e/pages/1-5-homeostasis ; University of Texas at Austin, *Chapter 8: Control Systems*, https://users.ece.utexas.edu/~valvano/EE445L/ebook/Chapter8_ControlSystems.htm ; OpenStax *Biology 2e*, https://openstax.org/books/biology-2e/pages/33-3-homeostasis .
- **Offen:** Stabilität, Verzögerung und Verstärkung können erst nach Auswahl konkreter biologischer und technischer Systeme mit passenden Größen/Einheiten verglichen werden.

Ausführlicher Einzelzettel: `GroCode/werkstatt/Beziehungsnetzwerk-BIO-Elektrotechnik-Anschlussprobe-2026-12-29.md`.

**Grenze:** Dies ist die erste ausgearbeitete Anschlussprobe zu einem ausdrücklich genannten Beispiel des Kreuznetzes. Die vollständige Liste aller 351 Paare und ihre Quellenzeilen liegen weiterhin im externen Paarregister und wurden nicht importiert oder ersetzt.
