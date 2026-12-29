# Modulzettelplan – erste vier Bausteine

**Stand:** 29.12.2026  
**Ablage:** `GroCode/werkstatt/Modulzettelplan-2026-12-29.md`  
**Projektwurzel und fachliche Verantwortung:** Dennis C. Großer  
**Arbeitsstand:** Bestandsabgleich auf Grundlage bereits ausgeführter und dokumentierter Werkstattprüfungen vom 24.12.2026. Für diesen Modulzettelplan wurden keine Quellmodule verändert. Die neu angelegten Gegenproben `ModulModul-Pruefung.py` und `Suchkern-Pruefung.py` wurden am 29.12.2026 separat ausgeführt; beide Ergebnisse sind unten protokolliert.

## Ergänzender Prüflauf – 29.12.2026

**P – Tatsächlich ausgeführt:** GitHub Actions, Lauf [52423076953](https://github.com/dcgrosi/GroTeckMathe/actions/runs/52423076953), Commit `92c091a4d9e507687b0931489095792146877bd4`.

| Prüfung | Ergebnis |
|---|---:|
| GroCode-Konditionalsatz-Prüfung | bestanden |
| Modul-Modul-Gegenproben | 15/15 bestanden |
| Suchkern-Gegenproben | 8/8 bestanden |

Die Protokollausgabe bestätigt alle einzelnen PASS-Meldungen. Die Modul-Modul-Prüfung nutzt künstliche Testmodule; die Suchkern-Prüfung nutzt eine temporäre SQLite-Datei mit synthetischen Einträgen. Es wurden keine persönlichen Nutzerdaten verwendet und keine Originalmodule verändert.

**M – Einordnung:** Die beiden neuen Prüfdateien laufen im vorhandenen Werkstattbestand und ihre beschriebenen Grundfunktionen bestehen die Gegenproben.

**O – Offen:** Die Tests prüfen die ausgewählten Eigenschaften. Sie beweisen weder die vollständige fachliche Richtigkeit aller Module noch eine produktive Zusammenschaltung der vier katalogisierten Bausteine.

## Zweck

Die vorhandenen Module werden mit einem gemeinsamen Zettel beschrieben, damit ihre Aufgaben, Ein- und Ausgänge, Voraussetzungen, Freigaben, Prüfstände und offenen Punkte vergleichbar werden.

Der Modulbauplan in [`GroModulbauplan.lean`](../../GroModulbauplan.lean) nennt vier Prüfkriterien:

1. **Erhaltung:** Bestehende Inhalte und frühere Fassungen bleiben erhalten.
2. **Vollständigkeit:** Die für die beschriebene Aufgabe nötigen Angaben liegen vor.
3. **Freigabe:** Eine Ausführung oder Speicherung geschieht nur mit passender Erlaubnis.
4. **Eindeutigkeit:** Kennung, Aufgabe, Ein- und Ausgang sind unterscheidbar.

Der Lean-Satz belegt im modellierten endlichen Fall die Existenz eines kostenminimalen zulässigen Kandidaten, sofern mindestens ein zulässiger Kandidat existiert. Er prüft **nicht** automatisch, ob ein reales Modul diese vier Kriterien erfüllt. Diese Bestandszettel sind deshalb Dokumentation und Prüfaufträge, keine neuen Beweise.

## Gemeinsames Zettelformat

| Feld | Bedeutung |
|---|---|
| Kennung / Name | Eindeutiger Name des Bausteins |
| Herkunft | Repository und Originaldatei |
| Aufgabe | Was der Baustein leisten soll |
| Eingang | Welche Werte oder Informationen er benötigt |
| Ausgang | Welche Werte oder Zustände er liefert |
| Voraussetzungen | Was vor dem Einsatz erfüllt sein muss |
| Freigabe | Welche ausdrückliche Erlaubnis erforderlich ist |
| Erhaltung | Was unverändert bleiben muss |
| Prüfung | Vorhandene Tests oder dokumentierte Gegenproben |
| Status | Befund, Einordnung und offene Punkte getrennt |

---

## Modulzettel 01 – Durchlass / Modulwahl 0.8

**Herkunft:** [`GroDenKiModulwahl08.gro`](GroDenKiModulwahl08.gro)  
**Prüf- und Einbindungsstelle:** [`werkstatt.py`](werkstatt.py)  
**Art:** Entscheidungs- und Freigabewächter; kein fachlicher Arbeitsbaustein.

### Aufgabe

Entscheidet, ob ein angeforderter Arbeitsschritt weiterlaufen darf. Der Durchlass aktiviert nichts eigenmächtig.

### Eingang

Fünf echte Wahrheitswerte in dieser Reihenfolge:

1. Wurzel vorhanden
2. Bedarf vorhanden
3. Angebot vorhanden
4. Arbeit erlaubt
5. Neuigkeit / tatsächliche Änderung vorhanden

### Ausgang

| Bedingung | Rückgabe |
|---|---|
| Wurzel fehlt | `STOPP:WURZEL` |
| Kein Bedarf | `SCHLAFEN` |
| Kein Angebot | `LUECKE` |
| Keine Arbeitserlaubnis | `VORLEGEN` |
| Keine neue Änderung | `RUHE` |
| Alles erfüllt | `WEITER` |

### Voraussetzungen und Freigabe

- Nur echte Bool-Werte werden akzeptiert.
- Die Wurzelprüfung steht an erster Stelle.
- `WEITER` wird nur bei fünf erfüllten Bedingungen ausgegeben.
- Die Rückgabe `VORLEGEN` bedeutet: erst menschliche Freigabe einholen; nicht automatisch fortfahren.

### Prüfung

**P – Repository-Befund:** Die Werkstattprüfung vom 24.12.2026 ist in `GroCode/BESTAND.md` dokumentiert: 25 neue und 23 bestehende Prüfpunkte, darunter 32 Durchlasskombinationen und 64 Graph-Gegenproben, reproduziert und bestanden. `pruefe09.py` enthält ebenfalls die 32 Durchlasskombinationen. Diese früheren Läufe sind von den neu angelegten Zusatzprüfdateien zu unterscheiden.

**M – Einordnung:** Dieses Modul ist ein guter gemeinsamer Wächter vor der Ausführung anderer Module.

**O – Offen:** Die reale Freigabeinstanz und ihr Nachweis müssen je Zielsystem separat beschrieben werden. Ein Bool-Wert allein beweist keine Identität oder Berechtigung.

---

## Modulzettel 02 – Suchwahl 0.7

**Herkunft:** [`GroDenKiSuchwahl07.gro`](GroDenKiSuchwahl07.gro)  
**Prüf- und Einbindungsstelle:** [`werkstatt.py`](werkstatt.py)  
**Art:** Auswahl der Suchrichtung; keine Suche selbst.

### Aufgabe

Ordnet, welcher Suchgrund oder welcher nächste Prüfpfad Vorrang erhält.

### Eingang

Acht Werte in dieser Reihenfolge:

- Wurzel
- Frage
- Alternative
- Notwendigkeit (`warum`)
- Herkunft
- Wirkung
- Weg
- Lücke

### Ausgang / Vorrang

Die Funktion prüft der Reihe nach:

1. Ohne Wurzel: `STOPP:WURZEL`
2. Ohne Frage: `STOPP:FRAGE`
3. Alternative vorhanden: `ALTERNATIVE`
4. Notwendigkeit vorhanden: `NOTWENDIGKEIT`
5. Herkunft vorhanden: `HERKUNFT`
6. Wirkung vorhanden: `WIRKUNG`
7. Weg vorhanden: `WEG`
8. Lücke vorhanden: `LUECKE`
9. Sonst: `SINN`

Der erste zutreffende Zweig gewinnt. Die Reihenfolge ist daher Teil des Verhaltens.

### Voraussetzungen und Freigabe

- Eine Wurzel und eine konkrete Frage müssen vorliegen.
- Die Suchwahl entscheidet nur über die Richtung. Sie erteilt keine Ausführungs- oder Speicherfreigabe.
- Die Modulwahl / der Durchlass bleibt eine getrennte Prüfung.

### Prüfung

**P – Repository-Befund:** Die Datei wird in `werkstatt.py` zusammen mit der Modulwahl in den GroCode-Interpreter geladen. `GroCode/BESTAND.md` führt sie als eingebunden. Der dokumentierte Gegenhalt vom 24.12.2026 kennzeichnet sie als getestet, aber nicht formal bewiesen.

**M – Einordnung:** Suchwahl und Durchlass haben verschiedene Rollen: Suchwahl fragt „Wohin / warum schauen wir?“, Durchlass fragt „Darf der Schritt weiter?“.

**O – Offen:** Die Prioritätsreihenfolge sollte mit Beispielen für Fälle geprüft werden, in denen mehrere der acht Werte gleichzeitig wahr sind. Ein vollständiger unabhängiger Testlauf wurde für diesen Zettel nicht erneut ausgeführt.

---

## Modulzettel 03 – Winzling / Lernkern

**Herkunft:** [`winzling.py`](winzling.py) in der GroCode-Werkstatt; ergänzend [Winzling-Repository](https://github.com/dcgrosi/Winzling).  
**Art:** Kleiner neuronaler Lern- und Textkern; nicht mit dem Freigabewächter oder dem Luna-Planer gleichzusetzen.

### Aufgabe

Der hier eingesehene Python-Kern lernt auf einem begrenzten Zeichenvorrat Wort- und Satzbaumuster. Die Datei selbst nennt ausdrücklich die Grenze: Stufe 1 ist kein Verstehen und erzeugt keine klugen Antworten im Chat-Sinn.

### Eingang

- Textdateien `.md` und `.txt` im Ordner `Futter`
- Herkunftsinformationen zu den eingelesenen Dateien
- Ein begrenzter Lernlauf mit festgelegten Parametern

### Ausgang

- Ein erzeugter Beispieltext
- Iterationszahl und Verlustmessung
- Parameterzahl
- Nach ausdrücklichem Ja: ein neuer Lernstand und ein Laufprotokoll im SQLite-Speicher

### Voraussetzungen und Freigabe

- Ohne Futter bleibt der Kern schlafend.
- Die Futterauswahl liegt beim Menschen.
- Ein Lernlauf wird erst nach der ausdrücklichen Antwort `ja` gespeichert.
- Frühere Lernstände werden nummeriert ergänzt; vorhandene Stände werden nicht überschrieben.
- Die Werkstattintegration begrenzt den Test auf synthetische Daten und RAM-Lernen; sie speichert dabei keine Gewichte.

### Erhaltung und Grenzen

**P – Repository-Befund:** `winzling.py` hält Texte als Dateien außerhalb der Gewichte. Die SQLite-Tabellen für Läufe und Beziehungen besitzen UPDATE- und DELETE-Sperren. Der Bestandszettel nennt für die Werkstatt Prüfungen mit künstlichen Testdaten.

**M – Einordnung:** Winzling ist ein Arbeitsmodul, das hinter einer separaten Freigabe liegen muss. Es darf nicht selbst entscheiden, welche persönlichen Texte es erhält.

**O – Offen:** Die Stufen 1–6 im separaten Winzling-README sind ein Projektregister. Sie dürfen nicht mit dem hier gelesenen einzelnen Python-Skript Stufe 1 gleichgesetzt werden. Gewichte, Lernstände und produktive Speicherfreigabe bleiben ein eigener Prüfauftrag.

---

## Modulzettel 04 – Luna-Modulkern / Modul-Modul

**Herkunft:** [`LunaApp/app/v4/modulkern.py`](https://github.com/dcgrosi/LunaApp/blob/main/app/v4/modulkern.py), [Prüfprobe](https://github.com/dcgrosi/LunaApp/blob/main/app/v4/modulkern_probe.py), [Vertrag und Grenzen](https://github.com/dcgrosi/LunaApp/blob/main/docs/VERTRAG-UND-GRENZEN.md).  
**Art:** Planer und Vermittler, der mehrere einzelne Module zu einem ausführbaren Plan verbindet.

### Aufgabe

Ermittelt aus vorhandenen Modulen einen passenden Plan, zeigt ihn vor und führt ihn nur nach ausdrücklicher Freigabe aus.

### Im eingesehenen v4-Prüfstand vorhandene Bausteine

| Modul | Eingang | Ausgang | Aufgabe |
|---|---|---|---|
| `DIALOG` | Text | Antwort | Vorhandene Luna-TÜR aufrufen |
| `AUSGABE_DIALOG` | Antwort | Anzeige | Dialogantwort anzeigen |
| `KUGEL` | Knoten | Weg | Vorhandenen Kugelweg abrufen |
| `AUSGABE_KUGEL` | Weg | Weganzeige | Weg anzeigen |
| `ZUSTAND` | keiner | Zustand | Gerätezustand abrufen |
| `AUSGABE_ZUSTAND` | Zustand | Zustandsanzeige | Zustand anzeigen |

### Eingang und Ausgang des Planers

- Eingang: Ziel, passende Eingabedaten und Wurzel `DENNIS`.
- Plan-Ausgang: `VORLEGEN` mit gewähltem Plan und schlafenden Modulen oder `LUECKE`.
- Ausführungs-Ausgang: Ergebnis, aktivierte Module, Quelle und umgekehrter Rückweg; Fehler werden als `FEHLER` zurückgegeben.

### Voraussetzungen und Freigabe

- Unbekannte Ziele oder fehlende Eingaben werden nicht geraten.
- Ein vorhandener Plan ist noch keine Ausführungsfreigabe.
- `ausfuehren(..., freigabe=True)` verlangt die ausdrückliche Freigabe.
- Der Planer aktiviert nur die für das Ziel benötigten Module; andere bleiben schlafend.

### Prüfung und Grenzen

**P – Repository-Befund:** `modulkern_probe.py` dokumentiert zwölf Proben und das Lesen von 28 Kerneinträgen. Die LunaApp-README beschreibt den nativen Android-Prüfstand und grenzt ihn ausdrücklich von einer vollständigen Produktionsumstellung ab. Unter anderem sind der große Dialogkern, der SQLite-Suchkern und Winzling-Lernen dort nicht vollständig portiert.

**M – Einordnung:** Luna-Modulkern ist der naheliegende Verbindungspunkt, um die anderen drei Zettel in einen gemeinsamen Ablauf einzuhängen. Er ist aber nicht automatisch die Quelle oder der Besitzer der jeweiligen Fachmodule.

**O – Offen:** Die hier eingesehene Python-v4-Implementierung, die native Android-Implementierung und der produktive Luna-Zielstand müssen als getrennte Ausführungsumgebungen gekennzeichnet bleiben. Kein Android-Gerätetest oder produktiver Einsatz wird durch diese Bestandsaufnahme behauptet.

---

## Erste Verbindung – nur als Modell, noch keine Aktivierung

Die Rollen lassen sich vorläufig so anordnen:

1. **Suchwahl** bestimmt, welche Suchrichtung oder welcher Prüfgrund betrachtet wird.
2. **Luna-Modulkern** stellt aus verfügbaren Bausteinen einen passenden Plan zusammen.
3. **Modulwahl / Durchlass** prüft Wurzel, Bedarf, Angebot, Erlaubnis und tatsächliche Änderung.
4. **Winzling** kann – falls ausdrücklich freigegeben und mit geeignetem Futter versorgt – einen begrenzten Lernschritt ausführen.
5. Ergebnis und Rückweg werden dokumentiert; nicht benötigte Module bleiben schlafend.

Das ist eine Rollen-Skizze aus den gelesenen Dateien. Es ist **kein neu ausgeführter Verbundtest** und keine Behauptung, dass diese vier Module bereits technisch direkt miteinander verbunden sind.

## Prüfstatus dieser Bestandsaufnahme

| Kriterium des Modulbauplans | Stand für diesen Zettel |
|---|---|
| Erhaltung | **Befund:** Nur eine neue Dokumentationsdatei; Originaldateien bleiben unverändert. |
| Vollständigkeit | **Teilweise:** Vier Zettel mit den aus den gelesenen Dateien erkennbaren Feldern; mehrere Anschlussfragen bleiben offen. |
| Freigabe | **Dokumentation freigegeben:** Keine Module ausgeführt, keine Daten importiert, keine Lerngewichte verändert. |
| Eindeutigkeit | **Teilweise:** Herkunft und Rollen sind benannt; Laufzeitumgebungen und Versionsstände müssen bei der nächsten Runde weiter getrennt werden. |

**Nächster kleinster Schritt:** Den vollständigen synthetischen Werkstattlauf (`python3 werkstatt.py`) zusätzlich in CI ausführen. Luna v4 bleibt ein separater Prüflauf. Winzling wird im Werkstattlauf ausschließlich mit synthetischer, ausdrücklich simuliert freigegebener Testspur geweckt; keine echten Texte und keine Gewichte werden gespeichert.


## Gegenprüfung der vorhandenen Modul-Modul-Methode

**Quelle:** `GroCode/werkstatt/werkstatt.py`, Klasse `ModulModul`.  
**Prüfdatei:** [`ModulModul-Pruefung.py`](ModulModul-Pruefung.py).

### Was die Methode tatsächlich macht

- Sie ermittelt rückwärts, welche Ausgänge und Eingänge für das Ziel relevant sind.
- Danach sucht sie vorwärts mit Breitensuche einen Plan mit möglichst wenigen Modulen.
- Module werden bei der Planung nach ihrem Namen sortiert. Bei gleich langen Wegen wird deshalb reproduzierbar der alphabetisch erste Weg gewählt.
- Module mit `erlaubt=False` werden nicht in den Plan aufgenommen.
- Die Planung selbst ruft die Arbeitsfunktionen der Module nicht auf.
- Die Ausführung verlangt die Wurzelkennung `DENNIS` und meldet aktive sowie schlafende Module.

### Ergebnis der gezielten Gegenprobe

**P – Prüfergebnis:** Die Planungslogik wurde aus der vorhandenen Klasse übernommen und isoliert gegen 14 Fälle ausgeführt: direkter Weg, mehrstufiger Weg, kürzerer Weg statt Umweg, fehlende Eingabe, Zyklus ohne Startwert, gesperrtes Modul, bereits vorhandenes Ziel, keine Ausführung während der Planung, Gleichstand, Wurzelpflicht, Ausführung, aktive Module, doppelte Kennung und Umfangsgrenze. **14/14 bestanden.**

Die reproduzierbare Prüfroutine liegt zusätzlich als `ModulModul-Pruefung.py` in dieser Werkstatt. Die isolierte Gegenprobe ist noch kein vollständiger Lauf des gesamten Repository-Prüfstands.

### Gefundene Grenzen – nicht als Fehler verschweigen

1. **Schrittzahl statt Kosten:** Die Methode minimiert die Anzahl der Module. Sie kennt noch kein Kostenfeld und beweist daher nicht den kostenminimalen Plan aus dem GroModulbauplan.
2. **Ein Weg statt Alternativen:** Gleich gute Wege werden nicht gesammelt oder gemeinsam zur Auswahl vorgelegt. Der alphabetische Tie-Break ist eine technische Reihenfolge, keine fachliche Bewertung.
3. **Suchwahl nicht eingebunden:** `GroDenKiSuchwahl07.gro` wird beim Laden des GroCode-Interpreters eingelesen; die Klasse `ModulModul` ruft die Suchwahl-Funktion aber nicht auf.
4. **Freigabegrenze:** `ModulModul.ausfuehren` prüft Wurzel und das statische Feld `erlaubt`. Die ausdrückliche menschliche Freigabe wird im Luna-Aufrufer ergänzt. Der allgemeine Planer allein ist deshalb kein vollständiger Freigabewächter.
5. **Ein Ausgang je Modul:** Die aktuelle Modulbeschreibung führt einen Ausgangsnamen. Typen, Versionen, Herkunft und mehrere Ausgänge sind noch keine Bestandteile des Planvertrags.

### Werkstatt-Abhängigkeiten

Beim Abgleich fiel auf, dass `werkstatt.py` den Interpreter und die beiden GroCode-Module im selben Werkstattordner erwartet. Diese drei unveränderten Dateien fehlten dort im geprüften Hauptstand. Für diesen getrennten Arbeitszweig wurden deshalb Kopien der vorhandenen Originaldateien in `GroCode/werkstatt/` ergänzt. Die Dateien unter `GroCode/` blieben unverändert.

### Bewertung

**M – Einordnung:** Die vorhandene Methode ist ein brauchbarer, bereits konkret geprüfter Grundkern für „kleinste sinnvolle Verbindung“ im Sinn von *wenigsten Modulschritten*. Sie ist aber noch keine vollständige Umsetzung des GroModulbauplans mit Kosten, mehreren gleich guten Kandidaten und einer einheitlichen menschlichen Freigabe.

**Nächster sinnvoller Ausbau:** Erst die Gleichstände sichtbar machen und eine Kostenangabe ergänzen; danach die Suchwahl als eigenen vorgeschalteten Schritt anbinden. Vor einer Ausführung bleibt die Freigabe getrennt. Winzling bleibt bis dahin ein schlafendes Testmodul.


## Gegenprüfung der Suchmethode im BeziehungsSuchkern

**Quelle:** `GroCode/werkstatt/GroDenKiBeziehungsSuchkern.py`, Methode `Suchkern.suche`.  
**Prüfdatei:** [`Suchkern-Pruefung.py`](Suchkern-Pruefung.py).

### Was sie tatsächlich sucht

- Sie normalisiert Groß-/Kleinschreibung und deutsche Umlaute (`ä → ae`, `ö → oe`, `ü → ue`, `ß → ss`).
- Sie sucht einen eingegebenen Text als Teilzeichenfolge in Name/Kennung.
- Wenn dort nichts passt, sucht sie in Beschreibung, Herkunft und Rückbezug.
- Einträge mit Status `abgehakt` werden ausgelassen.
- Treffer werden in Kennungsreihenfolge geliefert; eine Relevanzbewertung oder semantische Suche gibt es nicht.

### Ergebnis der Gegenprobe

**P – Prüfergebnis:** Die Suchlogik wurde isoliert mit acht synthetischen Fällen geprüft: leere Anfrage, Groß-/Kleinschreibung, Umlautschreibweise, Teilwort im Namen, Texttreffer in der Beschreibung, Ausschluss abgehakter Einträge, Nichttreffer bei einem Synonym und Vorrang des Namensfunds. **8/8 bestanden.**

Die wiederholbare Prüfroutine liegt als `Suchkern-Pruefung.py` in der Werkstatt. Auch hier gilt: Der isolierte Test der übernommenen Suchlogik ersetzt noch keinen vollständigen Lauf des Repository-Prüfstands.

### Bewertung

**M – Einordnung:** Als schneller, nachvollziehbarer Fundstellen-Sucher ist die Methode gut geeignet. Sie behauptet nicht, Bedeutung zu verstehen. Die Bezeichnung `Sinn (Texttreffer)` sollte genau so verstanden werden: ein Treffer in Beschreibung/Herkunft/Rückbezug, kein semantisches Verstehen.

**O – Offen:** Synonyme, Umschreibungen, Schreibfehler, Gewichtung nach Relevanz und fachliche Beziehungen zwischen Treffern werden nicht erkannt. Das ist eine klare Funktionsgrenze, nicht automatisch ein Fehler. Für die erste Modulwerkstatt reicht die einfache Suche, sofern ihre Treffer als Texttreffer gekennzeichnet bleiben.


## Anschlussprobe Beziehungsnetzwerk: Mathematik und Chemie – 29.12.2026

**Zweck:** Einen fachlich belegten Querbezug zwischen zwei getrennten Wissensgebieten anlegen und mit dem vorhandenen BeziehungsSuchkern abfragen. Die Probe verwendet ausschließlich synthetische Knoten in einer temporären SQLite-Datei. Der DenKi-/Luna-Originalspeicher wird nicht geöffnet oder verändert.

### Beziehung

- **Knoten A:** `MATHEMATIK` – quantitative Methoden und Modelle.
- **Knoten B:** `CHEMIE` – Stoffe, Reaktionen und ihre Eigenschaften.
- **Beziehungsobjekt:** `REL-MAT-CHEM-STOICHIOMETRIE`.
- **Fachliche Aussage:** Mathematik wird in der Chemie unter anderem für quantitative Modelle, Stoffmengenverhältnisse (Stöchiometrie), Datenauswertung und Vorhersagen eingesetzt.
- **Status:** `bestätigt` für genau diese eng begrenzte Aussage, gestützt durch die unten genannten Fachquellen. Daraus folgt keine Gleichsetzung der Disziplinen und keine Bestätigung beliebiger weiterer Beziehungen.
- **Rückbezug / Navigation:** Der Suchkern kann die Verbindung in beide Richtungen durchlaufen. Der Rückweg ist eine Navigationsmöglichkeit im Netzwerk; er kehrt die fachliche Aussage nicht um und behauptet nicht, Chemie sei eine Unterart der Mathematik.

### Quellen

1. Royal Society of Chemistry, *Answering the Big Questions: our chemistry curriculum in detail* (Mathematik, quantitative Beziehungen, Daten und Vorhersagen als Teil der Chemie):  
   https://www.rsc.org/getContentAsset/0896fa7e-877d-46a4-98e5-4a97719a2c96/f4c91d86-ac3e-4675-bdf3-f8325ded9710/Answering-the-Big-Questions-our-chemistry-curriculum-in-detail.pdf
2. OpenStax, *Chemistry 2e – 4.3 Reaction Stoichiometry* (ausgeglichene Reaktionsgleichungen und quantitative Beziehungen zwischen Edukten und Produkten):  
   https://openstax.org/books/chemistry/pages/4-3-reaction-stoichiometry

### Prüflauf

Prüfdatei: [`Beziehungsnetzwerk-Chemie-Anschlussprobe.py`](Beziehungsnetzwerk-Chemie-Anschlussprobe.py)

Die Gegenprobe prüft:
- Gemeinsame Wurzel ist noch kein fachlicher Zusammenhang.
- Ein neuer Querbezug kann als Kandidat vorgeschlagen werden.
- Nach Eintrag ist ein fachlicher Weg über das Beziehungsobjekt vorhanden.
- Die Navigation ist in Gegenrichtung möglich, ohne die fachliche Aussage umzukehren.
- Quelle und Status bleiben am Beziehungsobjekt erhalten.
- Der Zusammenhang ist über seinen Inhalt auffindbar.
- Derselbe Querbezug wird nicht doppelt vorgeschlagen.
- Alle synthetischen Objekte bleiben über die Wurzel erreichbar.

**O – Grenze:** Der Test prüft die gespeicherte Verbindung und die Suchkern-Navigation, nicht den produktiven Import in DenKi. Die bestehende Datenstruktur modelliert die Kante für die Wegsuche ungerichtet; fachliche Richtung wird derzeit nur in Text und Rückbezug beschrieben. Für gerichtete Beziehungen braucht es später ein eigenes Richtungsfeld oder einen expliziten Beziehungstyp.

**Erhaltungsregel:** Keine Originalmodule geändert, kein echter Speicher importiert, keine persönlichen Daten verwendet. Die Probe ist ein neuer, separater Werkstattzettel.


### Tatsächlicher CI-Status dieser Anschlussprobe

**P – Lauf:** GitHub Actions `52424518247` auf dem Arbeitszweig. Der Schritt **„Neue Werkstatt-Gegenproben ausführen“** wurde von GitHub mit `success` abgeschlossen; dieser Schritt führt nacheinander `ModulModul-Pruefung.py`, `Suchkern-Pruefung.py` und `Beziehungsnetzwerk-Chemie-Anschlussprobe.py` aus.

**O – Gesamtworkflow:** Zum Zeitpunkt dieses Eintrags lief der Gesamtjob noch. Der anschließende separate LunaApp-Checkout war noch nicht abgeschlossen. Deshalb wird hier ausdrücklich nur der erfolgreiche Werkstatt-Prüfschritt festgehalten, nicht ein erfolgreicher Gesamtworkflow oder ein LunaApp-Prüfergebnis.
