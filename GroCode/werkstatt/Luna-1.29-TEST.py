#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
LUNA                                                              Version 1.29
Lokales, selbstlernendes KI-Grundsystem von Dennis Christian Grosser / GroTeck.
Grundlage: "LUNA – Gesamtprogrammierplan", Blaupause "Superverbindungspunkt"
(14.09.2026) und DenKi v2.0 (Speicher, TÜR, Abruf werden übernommen).

    Mensch -> BEDIENOBERFLÄCHE (Fenster) -> TÜR -> SPEICHER (Beziehungsnetz)
                                              |
                     ABRUF · VERSTEHEN · FORMULIEREN · KONTEXT · SPRACHZENTRUM
                     MODULVERWALTUNG (weitere Module aus dem Ordner 'module')

Luna ist die äußere Box. Innen liegen Module (Eingang -> Verarbeitung ->
Ausgang), Module können Untermodule haben; "zeige module" zeigt sie mit
Abhängigkeiten, Wichtigkeit, Ausfallrisiko und Ersetzbarkeit.

SPEICHER (Gesamtplan Punkt 7-9)
  Bezugspunkte und Beziehungen mit Herkunft, Zeitpunkt und Zustand
  (bestätigt, vermutet, widerlegt, veraltet ...). Zu jeder Änderung bleibt
  dein Originalsatz als Beleg erhalten ("Woher weißt du das?"). Nichts wird
  überschrieben: Änderungen sind neue Einträge, das Alte bleibt "veraltet".
  Beim Start legt Luna eine Schattenkopie (technische Sicherung) an.

SO ARBEITET LUNA (Ergebnis der Probe vom 29.09.2026)
  1. Feste Satzformen zuerst - schnell und zuverlässig (wie DenKi v2.0).
  2. Nicht erkannt? Das Sprachzentrum (lokales Sprachmodell) macht einen
     VORSCHLAG, was der Satz bedeutet. Die TÜR zeigt ihn und fragt.
     Gespeichert wird nur nach deinem "ja".
  3. Fragen beantwortet Luna aus dem Speicher mit festen Sätzen. Das
     Sprachmodell formuliert KEINE Tatsachen - in der Probe hat es dabei
     das Gegenteil erfunden.
  4. Plaudern ("Wie geht's dir?") übernimmt das Sprachzentrum. Solche
     Antworten stehen grau im Fenster und werden nie gespeichert.
  Ohne Sprachzentrum läuft Luna weiter - dann nur mit festen Satzformen.

DATEIEN NEBEN Luna.exe (bzw. Luna.py)
  rechenteil\llama-server.exe  offizielles llama.cpp (läuft auch ohne AVX)
  modell\*.gguf                Sprachmodell (z. B. Boldt-1B-IT-Preview)
  module\*.py                  weitere Module (nur nach deinem "ja" aktiv)
  luna-einstellungen.json      gewählter Speicherort, eingeschaltete Module
Das Sprachzentrum läuft nur auf diesem PC (127.0.0.1), ohne Internet.

GESPROCHENES VERSTEHEN (ab 1.14, nach Dennis' erstem Test)
  - Hörfehler-Liste (deine Daten): "Hörfehler: lunar = Luna" - danach wird
    "lunar" im erkannten Text immer zu "Luna". "zeige hörfehler" zeigt alle.
  - Namen aus dem Speicher bekommen ihre Schreibweise ("dennis" -> "Dennis").
  - "fertig" nach einer kurzen Pause gesagt = Zuhören beenden (wird nicht Text).
  - "Hi, bin Dennis" (ohne "ich") wird als "Ich bin Dennis" verstanden.
  - Plaudern: Sätze, in denen das Sprachzentrum behauptet, es sei du
    ("Ich bin Dennis"), oder seine Anweisung wiederholt, werden gestrichen.

OBERFLÄCHE "EINGANG – GESPRÄCH – UNIVERSUM" (ab 1.29 - Bauauftrag Teil B, Entwurf vom 04.10.2026)
  Links: "+ Lernen aus Text / Foto" · WARTET AUF DICH (Prüfliste, Eingang, Vermutungen, Lücken, ⚠ Widerspruch -
  je mit Zähler) · MEINE KNOTENPUNKTE. Mitte: nur das Gespräch (Systemmeldungen klein und grau, Fragen farbig).
  Rechts: Universum mit Datum und Uhrzeit, Zahlen, ZUSTAND, HEUTE (mit Protokoll), BEREICHE. Unten der
  Entscheidungs-Tresen, das Eingabefeld und die Zeile "Mehr" (Lernen · Texte · Fotos · Netz · Regeln · Module ·
  Wörter · Satzformen · Einstellungen). Speicherort und Sprachzentrum stehen unter Einstellungen.
  KNOTENPUNKTE (links) sind nur eine ANZEIGE-Auswahl - im Netz ändert sich dadurch nichts:
    "zeige Box-1 links" · "neuer Knotenpunkt Buch" · "nimm Box-1 links weg" · "schiebe Buch nach oben"
    Verschachtelt (Box in Box: "gehört zu", "ist ein"), beliebig tief, auf-/zuklappbar. Ein Eintrag darf unter
    mehreren Knotenpunkten stehen - ohne Kopie ("↗ auch: …"). Kreise (A in B, B in C, C in A) speichere ich nicht:
    ich zeige sie und höre dort auf (STOPP).
    Klick auf einen Knotenpunkt (oder "was hängt an GroTeck?") = alles, was daran hängt (Box in Box, alle Ebenen)
    und alles, was sonst direkt damit verbunden ist - beide Richtungen, jedes Beziehungswort (z. B. Herr Müller,
    Arbeitgeber GroTeck). Im Universum leuchtet dieser Teil orange ("markiert: GroTeck").
    VON HAND VERBINDEN: "+ neuer Knotenpunkt" öffnet ein Fenster für den Namen. ⊕ neben einem Knotenpunkt =
    Einträge suchen und anklicken oder einen neuen Namen tippen - alles in EINER Vorlage, ein "speichern".
    Getippt: "verbinde Kapitel 1, Kapitel 2 und Kapitel 3 mit Buch".
  BEREICH AM KNOTENPUNKT: "Bereich von Box-1: Arbeit" (oder Doppelklick links, Haken setzen). Alles darunter erbt
  ihn durch alle Ebenen - neue Einträge darunter brauchen keine Bereichsfrage mehr. Ein Unterknoten darf strenger
  sein (privat unter Arbeit), nie lockerer. Verschiedene Bereiche (zwei Knotenpunkte oder lockerer als darüber)
  stehen unter "⚠ Widerspruch" - bis du entscheidest, gilt der strengere (privat vor Arbeit vor öffentlich).
  Reine Werte eines Eintrags in einer Box (z. B. der Wortlaut einer Regel unter Box-1) haben ohne eigenen Bereich
  den Bereich ihres Eintrags.
  "Bereich" heißt weiter nur privat / Arbeit / öffentlich (Freigabe) - Knotenpunkte sind Ordnung, keine Freigabe.
  ZUSAMMENZIEHEN: Zu einem Knotenpunkt suche ich passende Einträge (gleiche Wörter, gleiche Quelle, gleiche
  Nachbarn im Netz) und lege sie als VORSCHLAG in die Prüfliste ("Buch: +4 Vorschläge") - mit dem Grund, warum
  sie passen. Nie automatisch verknüpft (Box-B3); "nicht gut" schlage ich für diesen Knotenpunkt nicht wieder
  vor. Von selbst beim Anlegen eines Knotenpunkts, sonst: "suche passendes zu Buch".
  PROTOKOLL: "zeige protokoll" (auch: "zeige protokoll laut Claude" · "zeige protokoll zu Box-1") - jede
  Änderung von heute mit Zeitpunkt und Quelle; "Protokoll 5 zurücknehmen" setzt sie auf "veraltet"
  (nichts gelöscht). Rechts unter HEUTE: "Protokoll ansehen" mit Filtern.
  Alles, was ein Knopf kann, geht auch als Satz im Eingabefeld (fürs Diktieren).
  TESTFASSUNG: Heißt die Datei "Luna-1.29-TEST.py", arbeite ich mit einer frischen KOPIE von Speicher und
  Einstellungen im Ordner "Test-1.29" (bei jedem Start neu). Das Desktop-Symbol startet weiter die normale Luna.
  UNIVERSUM ALS NETZ (Dennis, 04.10.2026: "ein Beziehungsnetzwerk, keine starre Baumstruktur"): keine Ringe mehr -
  verbundene Punkte ziehen sich an wie Gummibänder, alle anderen stoßen sich ab, jede Verbindung ist gleich gut
  zu sehen. Groß: Punkt anfassen und ziehen (Verbundene gehen mit, er bleibt dann dort - "Ordnen" = alle wieder
  frei), Mausrad = Zoom zur Maus (ab etwa doppelter Größe stehen die Beziehungswörter an den Linien), freie Fläche
  ziehen = Bild schieben, Klick = in die Mitte, Doppelklick = Einzelheiten.
  BEREICH = FREIGABE: Es bleibt EIN Netz - der Rand eines Punkts zeigt nur, wem du ihn freigibst (rot privat ·
  gelb Arbeit · grün öffentlich · ohne Rand = nicht freigegeben). "Ansehen als: ich / Arbeit / öffentlich" zeigt,
  was jemand sähe, dem du nur Arbeit oder nur Öffentliches freigibst (nur Anzeige).
  DOPPELT?: Einträge mit gleichem Namen ohne Anrede (z. B. "Müller" und "Herr Müller") stehen links unter
  "Doppelt?" ("prüfe doppelte"). Du sagst derselbe / verschieden / später. "derselbe" = Zusammenführung (Regel 2:
  beide Einträge bleiben unverändert) - im Universum dann mit "dasselbe" verbunden; "verschieden" frage ich nicht
  wieder.

EINGANG SICHER UND SCHNELL (ab 1.28 - nach Dennis' Test mit von-claude-1-regeln am 04.10.2026)
  "prüfe eingang <Datei>" legt die Vorschläge anderer KIs nicht mehr einzeln vor, sondern in die
  PRÜFLISTE (wie bei "lerne aus"): alle nummeriert sehen, dann "alle gut", "alle gut außer 3",
  "1 bis 20 gut", "4 nicht gut" - oder "einzeln" (speichern · nicht speichern · später · stopp).
  Dein "gut" ist das "ja" - kein zweites Mal fragen. Rückfragen nur noch bei echten Zweifeln.
  - Im Eingang abgehakt wird eine Zeile erst NACH deiner Entscheidung. "abbrechen" = sie bleibt
    offen und kommt beim nächsten "prüfe eingang" wieder (vorher war sie verloren).
  - Bereich EINMAL pro Datei: am Ende des Laufs eine Frage für alles Neue; die Antwort gilt für
    die ganze Datei, auch beim nächsten Lauf.
  - "Meinst du dasselbe?" entfällt, wenn der Name exakt gleich ist UND aus derselben Eingang-Datei
    stammt. Was wortgleich schon im Speicher steht, wird nur gezählt ("4 schon bekannt").
  - Im Eingang zählen nur Dateien "von-….txt" (Lizenzen, Tor, Firefox … nicht).
  - Mehr als 30 Vorschläge: "noch N übrig - weiter?" - das "ja" danach zeigt die nächsten 30
    (es geht nicht ans Sprachzentrum).
  - "letzte Entscheidung zurücknehmen" (auch als Link im Entscheidungs-Tresen): das zuletzt
    Gespeicherte wird "veraltet" (bleibt sichtbar, mit Grund und Zeitpunkt), der Vorschlag steht
    wieder in der Prüfliste. Auch ein "nicht gut" lässt sich so zurücknehmen.
  - "nimm alles aus <Datei> zurück": alles, was aus dieser Datei gespeichert wurde, wird
    "veraltet" - nichts gelöscht. "zeige zurückgenommen" zeigt, was wann warum zurückging.
  - Fenster: unten der ENTSCHEIDUNGS-Tresen - die offene Frage bleibt stehen, Klartext-Knöpfe
    ([speichern] [nicht speichern] · [gleicher Eintrag] [neuer Eintrag]) auf festen Plätzen,
    "abbrechen" rechts abgesetzt, "Satz x von y". Nach einer neuen Frage reagieren die Knöpfe erst
    nach 0,4 Sekunden (ein Doppelklick beantwortet sonst gleich die nächste Frage mit).
  - Quelle heißt jetzt "Claude" statt "Claude-1-regeln" (von-claude-1-regeln.txt -> laut Claude).

UNIVERSUM (ab 1.27 - dein Beziehungsnetz als Bild, wie im Jarvis-Bild)
  Rechts unter der Übersicht: das kleine Universum - du in der Mitte, drumherum, was mit dir verbunden
  ist, außen, was wiederum damit verbunden ist. Anklicken = groß. Es nimmt nur den freien Platz unter
  der Übersicht (die Übersicht bleibt ganz lesbar).
  Im großen Fenster: Punkt anklicken = er kommt in die Mitte (so suchst du von jedem Punkt aus
  weiter) · Doppelklick = Einzelheiten (Texte und Fotos: öffnen) · Maus darüber = seine Verbindungen
  leuchten · oben suchen (Name eintippen, Enter) · Zurück · Ich in die Mitte · 2 oder 3 Ringe.
  Farben: ohne Bereich türkis · privat blau · Arbeit orange · öffentlich grün · Texte und Fotos lila.
  Nur Anzeige - geändert wird dort nichts. Denkt Luna gerade, wartet das Bild kurz.

GANZE SÄTZE BEIM LERNEN (ab 1.26 - nach Dennis' Probe mit „Was ist GroTeck“)
  Umbrochene Zeilen setze ich wieder zu ganzen Sätzen zusammen („Pro Punkt wird“ + „entschieden:“),
  und in die Erklär-Liste kommt immer der GANZE Satz - keine halben Sätze mehr. Diktierte Texte
  (alles klein) bleiben Zeile für Zeile.
  Nicht jeder Satz ist eine Tatsache. Erklären lohnt nur bei Tatsachen:
    "Satz 1 heißt: GroTeck ist ein regionales Unternehmen."
  Den Rest weglassen: "Satz 3 weglassen" · "Satz 10 bis 19 weglassen" · "Satz 3, 5 und 7 weglassen"
  "alle Sätze weglassen" (kommen nicht wieder) · "erklärliste leeren" (kommen beim nächsten Lernen wieder)
  Jedes Baum-Fenster (Wörter, Lernen, Texte …) gibt es nur einmal - ein zweiter Klick holt es frisch nach vorn.

TEXTE FINDEN (ab 1.25 - Datum, Unterstriche und Kopien im Dateinamen stören nicht mehr)
  Sag den Titel einfach so, wie du ihn sprichst:
    "lies vor Was ist GroTeck"          findet  Was ist Groteck_260909_220646.txt
    "lerne aus Kontext und Regeln"      findet  2026-09-07_06_Notizen_Kontext-und-Regeln.txt
    "öffne Notes vom 9. September"      (auch: vom 9.9. · vom neunten September · um 22 Uhr)
  Unterstriche, Bindestriche, groß/klein, ä/ae, „(1)“ und „- Kopie“ zählen nicht; kleine Hörfehler
  („grow teck“) verzeihe ich. Passen mehrere Texte, zeige ich sie nummeriert - du sagst die Nummer,
  ein Datum, mehr vom Namen oder „die neueste“. "zeige texte" nummeriert alle: "lies vor 12",
  "lerne aus 12", "öffne 12", "Ich brauche Text 12 für Facebook".
  Sagt die Spracheingabe einen Namen immer falsch: "Hörfehler: grow text = GroTeck".

LERNEN AUS TEXTEN (ab 1.24 - du gibst mir einen Text, ich schlage vor, du entscheidest)
  "lerne aus Brief" - ich lese den Text Satz für Satz mit meinen festen und gelernten
  Satzformen (ohne Sprachzentrum, nichts geht nach außen). Was ich speichern würde, kommt in
  die PRÜFLISTE: je Vorschlag, was ich speichern würde, und darunter der Satz aus dem Text.
  Du sagst je Nummer gut oder nicht gut: "1 gut, 2 gut, 3 nicht gut" (auch "1 bis 5 gut",
  "alle gut außer 3", Zahlwörter gehen auch) - oder Knopf "Prüfliste" und anklicken.
  Oder "einzeln": ich lege dir einen Vorschlag nach dem anderen vor, du sagst nur
  "das ist gut" · "nicht gut" · "später" · "stopp" (gut fürs Diktieren).
  Gut = gespeichert mit Beleg (Text, Zeile) - Rückfragen wie "ersetzen oder dazu?" kommen
  wie sonst, nur kein zweites "ja"; am Ende einmal die Bereichsfrage für alles Neue.
  Nicht gut = ich merke es mir und schlage es nicht wieder vor. Schon Bekanntes lasse ich weg,
  Fragen, Befehle und "Ich heiße …" aus einem Text nehme ich nie. "ich" und "mein" im Text
  lese ich als dich - stimmt das nicht (Text von jemand anderem): nicht gut.
  Was ich nicht verstehe, kommt (die besten 10 je Text, höchstens 100) in die ERKLÄR-LISTE:
  "zeige erklärliste" - "Satz 3 heißt: Tim wohnt in Hagen." -> ich lerne die Satzform und
  lese deine Texte damit noch einmal: neue Vorschläge landen in der Prüfliste.
  "Satz 3 weglassen" nimmt einen Satz heraus. Tipp: "Diktat: Notizen" … "Diktat Ende",
  dann "lerne aus Notizen".

REGELBOX (ab 1.23, Plan A + M - deine Regeln als Daten, Form U–B–U)
  "Regel: privat nur mit ja an Facebook."  ->  [privat] --nur mit ja--> [Facebook]
  "Regel: Kinder nie an Facebook."  ·  "zeige regeln"  ·  "prüfe regeln"
  "Darf Foto 1 an Facebook?" - Probe: Luna prüft, handelt aber nicht.
  Geprüft werden nur die passenden Regeln, aber alle (Grundregel 6): der Eintrag, sein
  Bereich und jede Box, in der er steckt ("gehört zu", beliebig tief; bei Fotos auch, was
  sie zeigen). Ohne passende Regel gilt der Bereich: öffentlich = nur nach deinem "ja",
  sonst bleibt es drin (Grundregel 12: keine Freigabe = kein Weitergeben).
  Widersprüche ("nie" gegen "nur mit ja", auch Box gegen Box) und Kreise (A vor B, B vor C,
  C vor A) zeigt Luna - entscheiden tust du; bis dahin gilt beim Handeln die strengere Regel.
  "Regel 1 gehört zu Datenschutz." (bündeln) · "Was gehört zu Datenschutz?" (zerlegen)
  "Regel 1 gilt nicht mehr." - sie bleibt sichtbar mit wer/wann/was (Grundregel 11).
  Nach "zeige regeln": "Das gilt bis 31.12.2026." - danach ist die Regel abgelaufen.
  Gelesen werden die Regeln über die Übergabestelle (Plan E) - in jeder Box gleich.

AUSGANG (ab 1.23 - einmalige Freigabe, Luna bleibt offline)
  "Ich brauche Foto 1 für Facebook." -> Prüfstelle -> dein "ja" -> eine KOPIE kommt nach
  ausgang\Facebook\, das Original bleibt. Hochladen tust du selbst.
  "Foto 1 für Facebook brauche ich nicht mehr." -> die Kopie wird gelöscht, der Vermerk
  (was, wann, an wen) bleibt. Was schon hochgeladen ist, holt Luna nicht zurück.
  "zeige ausgang" · "öffne ausgang"

BÄUME REGELN, BEREICHE, FOTOS, TEXTE (ab 1.23)
  Zweite Knopfreihe unten links. "Bereiche" zeigt, was in privat, Arbeit, öffentlich (oder
  in keinem) steckt - anklicken, Haken setzen oder zuordnen. Der Knopf neben "Foto" heißt
  jetzt "Texte-Ordner" (öffnet den Ordner 'texte').

EINGANG-SCHUTZ (ab 1.23)
  Liegen im Eingang sehr viele neue Zeilen, zeigt "prüfe eingang" erst eine Übersicht je
  Datei; dann "prüfe eingang <Datei>" (höchstens 30 Zeilen auf einmal). Zeilen ohne feste
  Satzform werden übersprungen - das Sprachzentrum wird dafür nicht gefragt (es brauchte bis
  zu einer Minute pro Zeile; 1.22 stand deshalb stundenlang).

SÄTZE, WÖRTER, LERNEN ALS BAUM (ab 1.22)
  Unten links zusätzlich: "Sätze" (was Luna versteht, nach Themen; Doppelklick
  setzt das Beispiel ins Eingabefeld), "Wörter" (Beziehungswörter mit "gleich
  wie", Gegenrichtung, Regeln; Vorrang, Messgrößen, Quellen) und "Lernen"
  (Vermutungen, Ziele, gelernte Satzformen, Eingang; Doppelklick schickt den
  passenden Befehl - gespeichert wird weiter nur nach deinem "ja").

NETZ UND MODULE ALS BAUM (ab 1.21)
  Unten links: Knopf "Netz" zeigt alle Bezugspunkte (meistverbundene oben);
  aufklappen zeigt die Unterverbindungen, beliebig tief - von Kugel zu Kugel.
  Knopf "Module" zeigt alle Module mit Wichtigkeit und Zustand; anklicken zeigt
  Einzelheiten, Ein-/Ausschalten nur nach deinem "ja".

BEREICHE (ab 1.20, Plan B)
  Entsteht beim Speichern ein neuer Bezugspunkt, fragt Luna einmal: privat,
  Arbeit, öffentlich - auch mehrere zusammen ("privat öffentlich", "alle drei").
  Der Bereich ist eine Beziehung [Eintrag] --bereich--> [privat]. Ändern: im
  Fenster eines Bezugspunkts die Haken setzen. "zeige öffentlich" listet alles.
  Öffentlich = darf an soziale Dienste usw. weitergegeben werden; ohne Bereich
  gilt nichts als öffentlich.

ZUORDNEN (ab 1.19, Plan R - Beziehungen statt Ordner)
  Leiste unten rechts im Fenster: deine Bezugspunkte (meistbenutzte zuerst) und
  ein Feld für ein neues Wort. Klick oder "ordne zu: Theoriebuch" -> Luna zeigt,
  was schon dazugehört, und nummeriert Texte und Fotos -> "1, 3, 4" -> nach "ja"
  gehören sie dazu. Dateien bleiben einzeln liegen; ein Text kann zu mehreren
  Bezugspunkten gehören (Kugel: jeder Strahl ist Ein- und Ausgang).

VERGLEICHBARKEIT (ab 1.18, Plan C2)
  Messen zwei Werte überhaupt dasselbe? "..., gemessen als Montagezeit." hängt
  an die Beziehung [Wert] --misst--> [Montagezeit] (Tüte in Tüte). Nachträglich
  nach einer Antwort: "Das ist gemessen als Einsatzzeit." Verschiedene
  Messgrößen sind kein Widerspruch; ein Ziel kann sagen, welche es braucht:
  "Ziel Festpreis braucht Dauer von Möbelmontage, gemessen als Einsatzzeit."
  Weiß Luna nicht, was gemessen wurde, fragt sie nach statt zu raten.

MITLERNEN: SATZFORMEN (ab 1.17, Plan H - "wie ein Kind")
  Versteht Luna einen Satz nicht, erklärst du ihn einfacher:
    "Unsere Katze heißt Mimi."  ->  nicht erkannt
    "Das heißt: Meine Katze heißt Mimi."  ->  Luna lernt die Satzform
  Ab dann versteht sie "Unsere Hund heißt Bello" ohne Sprachzentrum. Auch wenn
  das Sprachzentrum einen Satz richtig gedeutet hat, merkt sie sich die Form.
  Gespeichert wird alles nur nach deinem "ja"; jede Erkennung über eine gelernte
  Form wird dir vorgelegt. "zeige satzformen" · "vergiss satzform 2".

FOTOS (ab 1.16)
  Knopf "Foto" (oder sagen/tippen: ich möchte ein Foto geben) - ein Fenster geht
  auf, du wählst das Foto. Luna legt eine Kopie in den Ordner 'bilder' und fragt:
  "Was ist auf dem Foto?" - gespeichert nach "ja" als [Foto] --zeigt--> [Inhalt].
  Luna kann Bilder nicht selbst sehen; sie weiß nur, was du ihr sagst und wo das
  Foto liegt (Grundregel 3). "zeige fotos" listet alle, "zeige foto voliere"
  (oder Nummer) öffnet es wieder.

EINGANG FÜR ANDERE KIs (ab 1.16, Plan H)
  Andere KIs (Claude, ChatGPT ...) legen Vorschläge als Textdatei in den Ordner
  'eingang', z. B. von-chatgpt.txt - ein Satz pro Zeile, in Lunas Satzformen.
  "prüfe eingang" legt sie dir einzeln vor; gespeichert wird nur nach deinem
  "ja", mit Quelle ("laut ChatGPT"). Die Datei bleibt unverändert, Luna merkt
  sich nur, welche Zeilen schon vorgelegt wurden.

ÖFFNEN (ab 1.15)
  Knopf "Texte-Ordner" unten öffnet den Ordner 'texte' im Explorer - dort kannst du
  jede Datei anklicken. "öffne <Titel>" öffnet eine Textdatei im Editor,
  "öffne texte" den Ordner.

LOKALE SPRACHEINGABE (ab 1.13, Plan G)
  Knopf "Diktieren" unten (oder tippen: hör zu) - Luna hört zu, bis du eine
  kurze Pause machst. Der erkannte Text landet im Eingabefeld: prüfen, ändern,
  dann Enter. Erkannt wird mit Vosk und dem deutschen Modell im Ordner
  'sprache' - komplett offline, nichts geht nach außen (anders als Win+H).
  Im Beleg steht dann "(diktiert)". Eigennamen erkennt Vosk oft falsch.

VORLESEN UND DIKTAT (ab 1.12, Plan J)
  Textdateien (.txt, z. B. ein Buch) liegen im Ordner 'texte' neben Luna.
  "zeige texte" · "lies vor <Titel>" · "stopp" · "lies weiter" · "wo war ich?"
  Gelesen wird mit der Windows-eigenen deutschen Stimme (offline, nichts geht
  nach außen). Der Text kommt NICHT in den Speicher; gemerkt wird nur die
  Stelle (Lesezeichen in luna-einstellungen.json) - Grundregel 3.
  "Diktat: Einkaufsliste" ... Text ... "Diktat Ende" schreibt eine Textdatei in
  'texte' (gibt es sie schon, wird hinten angehängt). Ein Diktat ist Text,
  keine Tatsache - nichts davon kommt ungefragt in den Speicher.

BEZIEHUNG ALS BEZUGSPUNKT (ab 1.11, Plan E - "ein Bezug kann wieder ein Unterschied sein")
  Jede Beziehung hat eine feste Kennung, die bei einem Zustandswechsel
  (vermutet -> bestätigt ...) gleich bleibt. Damit kann eine Beziehung selbst
  wieder Anfang einer Beziehung sein - Tüte in Tüte. Nach einer Antwort:
    "Das gilt seit 2015."  ->  [Frau von Dennis: Stefanie] – Seit: 2015
    "Das steht in der Heiratsurkunde."  ·  "Dazu: Anlass ist Hochzeit."
    "Was weißt du darüber?" zeigt, was an der letzten Beziehung hängt.
  "zeige übergabe" zeigt die Übergabestelle (in jeder Box gleich, ohne
  Speicherort): Kennung · Art · Inhalt (U–B–U) · Zustand · Herkunft · Zeit ·
  Bedingung. Ältere Speicher bekommen die Kennung beim Öffnen nachgetragen.

VORRANG (ab 1.11, Blaupause §5 "Vorrangregeln")
  "Vorrang: eigene Erfahrung vor Hersteller." - gibt es für dieselbe Sache
  Werte aus beiden Quellen, schlägt Luna zuerst den Wert aus der Quelle mit
  Vorrang vor und sagt warum. Luna entscheidet nicht: gespeichert oder ersetzt
  wird weiter nur nach deinem "ja". "..., laut eigener Erfahrung." ist eine
  Quelle (Ursprung: du). Widerspricht eine neue Regel einer alten ("B vor A"),
  zeigt Luna das (Kontrolle auch bei dir selbst). "zeige vorrang" zeigt alle.

PLAUDER-FILTER (ab 1.10)
  Wiederholt das Sprachzentrum beim Plaudern seine eigene Anweisung ("Erfinde
  keine Tatsachen ..."), streicht Luna diese Sätze. Bleibt nichts übrig, sagt
  sie das ehrlich. Gestrichenes kommt nicht in den Gesprächsverlauf.

ZIELE (ab 1.9, Blaupause Regel 9 und 10, Gesamtplan Punkt 25)
  "Ziel Festpreis Möbelmontage braucht Dauer von Möbelmontage, wenn normal,
  mit 2 Ursprüngen." - was ein Ziel braucht, legst du fest (Regel 5).
  "prüfe Ziel Festpreis Möbelmontage" vergleicht mit dem Speicher und nennt
  Lücken (fehlt, widersprüchlich, unsicher, zu wenig belegt) mit der nächsten
  sinnvollen Aktion. Ist alles erfüllt: "Ziel erreicht - STOPP" (Regel 10).
  Dieselben Daten können für ein Ziel reichen und für ein anderes nicht (Regel 9).
  Einen neuen Zustand (offen/erreicht) speichert Luna erst nach deinem "ja".

RECHTE (ab 1.8, Blaupause Regel 8)
  Lesen, ändern, weitergeben sind getrennt. Ändern darf nur die TÜR nach deinem
  "ja" - Module und Sprachzentrum dürfen nur vorschlagen. Ein Modul nennt in
  MODUL "liest" die Auftragsfelder, die es braucht, und bekommt nur diese.
  Weitergeben an ein anderes Modul nur nach Freigabe ("X darf an Y weitergeben.").
  "zeige rechte" zeigt alles. Grenze: ein eingeschaltetes Modul ist Python-Code
  mit vollen Rechten auf dem PC - die Rechte regeln, was Luna ihm gibt.

ZUSAMMENFÜHRUNG (ab 1.7, Blaupause Regel 2)
  "Müller ist vermutlich dasselbe wie Müller Köln, weil gleiche Telefonnummer."
  Nichts wird verschmolzen: es entsteht ein eigener Eintrag "Zusammenführung N"
  (vermutet, mit Grund und entstanden_aus); beide Originale bleiben unverändert.
  "... ist dasselbe wie ..." = bestätigt, "... ist nicht dasselbe wie ..."
  nimmt sie zurück (widerlegt, Grund bleibt abrufbar).

QUELLEN (ab 1.6, Blaupause Regel 6)
  "Die Dauer von Möbelmontage ist 2 h, laut Hersteller A." - die Quelle wird
  vermerkt ("laut unbekannt" = Herkunft unbekannt). "Blog C hat es von
  Hersteller A." legt eine Quellenkette an. Antworten zeigen, wie viele
  unabhängige Ursprünge einen Wert stützen: mehrere Quellen mit demselben
  Ursprung zählen einmal. Ein Wert aus einer anderen Quelle ersetzt nie
  automatisch - du entscheidest.

BEDINGUNGEN (ab 1.5, Blaupause Regel 7)
  "Die Dauer von Möbelmontage ist 5 h, wenn komplex." - die Bedingung gehört
  zur Beziehung. Werte unter verschiedenen Bedingungen ersetzen sich nicht,
  sie stehen nebeneinander (aufspalten statt Mittelwert). Fragen mit
  ", wenn komplex" zeigen nur, was unter dieser Bedingung gilt.

RÜCKFRAGEN VON MODULEN (ab 1.4)
  Fehlt einem Modul eine Angabe (z. B. das Verkehrsmittel), fragt es nach;
  deine nächste Eingabe geht an das Modul ("bike" reicht dann). Dafür hat
  das Modul die freiwillige Funktion ergaenze(eingang, antwort).

AUFTRÄGE IM BEZIEHUNGSNETZ (ab 1.3, Gesamtplan Punkt 5 und 6)
  Kunde, Leistung und Ort eines Auftrags werden Bezugspunkte mit Beziehung
  zum Auftrag ("Kunde von Auftrag 1: Müller"). Gibt es den Namen schon genau
  so im Speicher, zeigt die TÜR den vorhandenen Eintrag vor dem Speichern;
  passen mehrere, fragt sie, welcher gemeint ist. Zahlen (Entfernung, Zeit ...) bleiben
  Felder im Auftrag. Aufträge aus Version 1.2 bleiben unverändert.

DIKTIEREN (ab 1.2)
  Unter Windows ist das Eingabefeld ein echtes Windows-Feld (wie im Editor).
  Dort schreibt die Windows-Spracheingabe (Win+H) hinein; Enter schickt ab.
  Achtung: Win+H ist Teil von Windows, nicht von Luna. Es nutzt Microsofts
  Online-Spracherkennung - das Gesprochene geht übers Internet an Microsoft.
  Macht das Windows-Feld Probleme: in luna-einstellungen.json die Zeile
  "eingabefeld": "einfach" eintragen - dann nimmt Luna das einfache Feld.

MARKIERUNGEN
  [TE]          technische Entscheidung, nicht aus Plan oder Blaupause
  [LLM-STELLE]  Stelle, an der das Sprachmodell arbeitet oder später mehr
                übernehmen kann

START    Doppelklick auf Luna.exe  (oder Luna.py - dann zuerst die Bau-Frage)
"""
import ast
import base64
import difflib
import hashlib
import math
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import types
import uuid
from datetime import datetime
from pathlib import Path
import queue
import socket
import threading
import time
import urllib.request

# =============================================================================
#  FESTLEGUNGEN  (hier änderbar)
# =============================================================================
KI_NAME = "Luna"
VERSION = "1.29"
SCHEMA_VERSION = 3          # [TE] Kennzeichen im Speicher (SQLite "user_version")
SCHEMA_LESBAR = (2, 3)      # [TE] Version 2 wird beim Öffnen ergänzt (nur neue Tabellen)
SCHATTENKOPIEN = 20         # [TE] so viele technische Sicherungen bleiben liegen
MAX_EINGABE = 3000          # [TE] längste Eingabe auf einmal (Zeichen)

# [TE] Pflichtfelder pro Vorgangsart (Blaupause Regel 5; Felder sind ein Vorschlag)
PFLICHTFELDER = {
    "auftrag": ["datum", "kunde", "leistung", "geplante_zeit"],
}
# [TE] Felder eines Auftrags, die als Bezugspunkte ins Beziehungsnetz gehen (ab 1.3).
#      Zahlen wie Entfernung oder Zeit bleiben Felder (Gesamtplan Punkt 24).
AUFTRAG_BEZUEGE = ("kunde", "leistung", "ort")
FELD_FRAGEN = {
    "datum": "Welches Datum?",
    "kunde": "Welcher Kunde?",
    "leistung": "Welche Leistung?",
    "geplante_zeit": "Wie viel Zeit ist geplant?",
}

# Statuswerte laut Blaupause
STATUS_WERTE = ("beobachtet", "vermutet", "bestätigt", "widerlegt", "veraltet", "abgeleitet")
BESTAETIGT = "bestätigt"        # [TE] was du mit "ja" freigibst, gilt als bestätigt
VERMUTET = "vermutet"           # [TE] "Ich glaube, ..." - gespeichert, später prüfbar
VERALTET = "veraltet"
WIDERLEGT = "widerlegt"         # [TE] "Das stimmt nicht" - bleibt im Verlauf sichtbar
GILT_NICHT = (VERALTET, WIDERLEGT)
QUELLE_INHABER = "Inhaber"      # [TE]
QUELLE_SYSTEM = "System"        # [TE]
QUELLE_UNBEKANNT = "Herkunft unbekannt"   # [TE] ab 1.6 (Regel 6): "laut unbekannt"
QUELLE_TYP = "quelle"           # [TE] ab 1.6: Eintrag für eine Quelle (Hersteller A, Blog C ...)
HAT_VON = "hat_von"             # [TE] ab 1.6: Quellenkette "Blog C hat es von Hersteller A"
QUELLE_ERFAHRUNG = "eigene Erfahrung"   # [TE] ab 1.11: "laut eigener Erfahrung" (Vorrangregeln)
VORRANG = "vorrang_vor"         # [TE] ab 1.11: Vorrangregel zwischen Quellen ("A vor B")

# Gesamtplan Punkt 9: was ein Beleg (Evidenz) bewirkt - getrennt vom Zustand
ERGAENZT, BESTAETIGT_WIRKUNG, PRAEZISIERT = "ergänzt", "bestätigt", "präzisiert"
WIDERSPRICHT, MACHT_VERALTET = "widerspricht", "macht veraltet"
BELEG_GUELTIG, BELEG_VERWORFEN = "gültig", "verworfen"

# [TE] Typen von Einträgen
INHABER_TYP = "inhaber"         # du selbst; solange dein Name fehlt, heißt der Eintrag "ich"
INHABER_PLATZHALTER = "ich"
UNBESTIMMT = "unbestimmt"       # Bezugspunkt, von dem noch nicht gesagt wurde, was er ist
NAME_TYP = "name"               # Wert eines Namensworts (Spitzname, Vorname ...)
KATEGORIE = "kategorie"         # Ziel von "ist ein" (Vogel, Person ...)
WORT_TYP = "beziehungswort"     # gelerntes Beziehungswort (Frau, Spitzname ...)
AUFTRAG_TYP = "auftrag"
# [TE] Beziehungswörter der festen Satzformen für Wohnen, Arbeit und Herkunft
WOHNORT, ORT, ARBEITGEBER, BERUF, HERKUNFT = "wohnort", "ort", "arbeitgeber", "beruf", "herkunft"
FESTE_WOERTER = {WOHNORT, ORT, ARBEITGEBER, BERUF, HERKUNFT}   # nie "ähnlich" zu anderen Wörtern
BEDEUTUNG = "bedeutung"         # [TE] Feld im Inhalt: deine Erklärung zu einem Begriff

# [TE] Eingebaute Beziehungen (dürfen immer mehrere Werte haben)
GEHOERT_ZU = "gehört_zu"
IST_EIN = "ist_ein"
EINGEBAUT = {GEHOERT_ZU: "gehört zu", IST_EIN: "ist ein"}
# [TE] Beziehungen zwischen Beziehungswörtern
GLEICH_WIE = "gleich_wie"          # Ehefrau gleich_wie Frau
RUECKRICHTUNG = "rückrichtung"     # Frau/Mann: "Frau von X: Y" heißt auch "Mann von Y: X"
UMFASST = "umfasst"                # [TE] ab 1.7: Zusammenführung -> ihre beiden Originale (Regel 2)
META = {GLEICH_WIE, RUECKRICHTUNG, UMFASST, VORRANG, "bereich"}   # "bereich" = BEREICH (ab 1.20)
ZIEL_TYP = "ziel"                  # [TE] ab 1.9: Ziel mit Anforderungen (Blaupause ZIEL, Regel 9/10)
ZUSAMMEN_TYP = "zusammenführung"   # [TE] ab 1.7: eigener Eintrag, die Originale bleiben unverändert
NAME_WORT = "name"                 # "Name" ist die Bezeichnung selbst, keine Beziehung

ICH_WOERTER = {"ich", "mir", "mich", "meiner"}
# [TE] Fürwörter brauchen den Zusammenhang (später Sprachmodell) - ohne: nicht erkannt
PRONOMEN = {"er", "sie", "es", "das", "dies", "dieser", "diese", "dieses", "der", "die",
            "den", "dem", "ihm", "ihn", "ihr", "wir", "du", "man", "jemand"}
# [TE] Hinter diesen Abkürzungen endet kein Satz
ABKUERZUNGEN = {"bzw", "usw", "ca", "nr", "dr", "hr", "fr", "st", "str", "etc", "evtl",
                "ggf", "inkl", "tel", "prof", "vgl", "zb"}

JA = {"ja", "j", "jo", "jep", "jawohl", "klar", "yes", "y"}
NEIN = {"nein", "n", "nee", "ne", "no"}
ABBRECHEN = {"abbrechen", "abbruch", "stopp", "stop"}
ENDE = {"ende", "beenden", "exit", "quit"}
ERSETZEN = {"ersetzen", "ersetze", "ersetzt", "e"}
DAZU = {"dazu", "d", "beide", "beides", "zusätzlich", "hinzufügen"}

# Bausteine für die Satzformen (auch ohne ß und ohne Umlaute tippbar)
HEISS = r"hei(?:ß|ss|s)(?:e|t|en)?"
VERB = rf"(?:ist|sind|war|waren|lautet|lauten|{HEISS})"
VERB_MEHRZAHL = r"(?:sind|waren|lauten|hei(?:ß|ss|s)en)"
W_WORT = r"(?:wer|was|wie|wo|wann|warum|weshalb|wieso|welche[rsnm]?)"
MEIN = r"mein(?:e|en|er|es|em)?"
ARTIKEL = r"(?:der|die|das|den|dem|des)"
EIN = r"(?:ein|eine|einen|einem|einer)"
GEHOERT = r"geh(?:ö|oe)r(?:t|en)"
UEBER = r"(?:über|ueber)"
WEISST = r"wei(?:ß|ss|s)t"
HAENGT = r"h(?:ä|ae)ng(?:t|en)"
GEAENDERT = r"ge(?:ä|ae)ndert"
AENDER = r"(?:ä|ae)nder(?:n|e)?"
WOHNT = r"(?:wohnt|wohnen|lebt|leben)"
LIEGT = r"(?:liegt|liegen|sitzt|sitzen|befindet\s+sich|befinden\s+sich)"
# [TE] Ein Wert, der mit einem Verhältniswort beginnt ("in Letmathe"), ist kein Name
PRAEP = (r"(?:in|im|aus|bei|beim|mit|von|vom|nach|seit|für|fuer|auf|an|am|zu|zum|zur|über|ueber"
         r"|unter|neben|hinter|vor|zwischen|ohne|gegen|um|durch)")
ZEITANGABE = (r"(?:\d|montag|dienstag|mittwoch|donnerstag|freitag|samstag|sonntag|wochenende"
              r"|januar|jänner|februar|märz|maerz|april|mai|juni|juli|august|september|oktober"
              r"|november|dezember|frühling|sommer|herbst|winter)")
# [TE] Füllwörter vor einem Wert ("heißt jetzt Anna", "ist eigentlich Denni") - nur klein geschrieben
FUELLWORT = (r"(?:jetzt|nun|eigentlich|übrigens|uebrigens|auch|doch|wirklich|ja|halt|eben|inzwischen"
             r"|mittlerweile|neuerdings|schon|bereits|noch|wieder|seit\s+\S+)")
VERNEINUNG = r"\b(?:nicht|kein(?:e|en|er|em|es)?|nie|niemals)\b"
# [TE] Fragen über dich, die ohne Eintrag im Speicher NICHT ans Sprachzentrum gehen (es würde raten)
PERSOENLICH = (rf"\b(?:bin|habe|hab|war|wohne|arbeite|hei(?:ß|ss)e)\s+ich\b|\bich\s+(?:bin|habe|hab|war)\b"
               rf"|\b{MEIN}\s+\w+")
# [TE] Diese Wörter machen aus einer Aussage eine Vermutung ("Ich glaube, ...")
HECKE_HINTEN = re.compile(r"\s*,?\s*(?:glaube|denke|vermute|schätze|schaetze)\s+ich\s*(?=[.!]*$)", re.I)
HECKE_INNEN = re.compile(r"\b(?:vielleicht|vermutlich|wahrscheinlich|anscheinend|angeblich|eventuell)\s+",
                         re.I)

HILFE = """Du kannst mit mir in normalen Sätzen schreiben. Feste Formen verstehe ich sicher:
  Ich bin Dennis Christian Grosser.      Mein Spitzname ist Dennis.
  Meine Frau heißt Stefanie.             Stefanie ist eine Person.
  Ich wohne in Letmathe.                 Ich arbeite bei GroTeck.   Ich bin Schmied von Beruf.
  GroTeck gehört zu mir.                 Die Website von GroTeck ist GroTeck.de.
  Meine Kinder heißen Max und Lea.       Ich habe einen Kater namens Felix.
  Ich glaube, meine Nachbarin heißt Erika.   (dann speichere ich es als Vermutung)
  Merk dir Herr Wölkchen.                (ich frage: Was meinst du damit?)
Andere Sätze versucht mein Sprachzentrum zu verstehen - ich zeige dir dann,
wie ich es verstanden habe, und frage, bevor ich etwas speichere.
So kannst du fragen:
  Wer bin ich?                Wie ist mein Spitzname?       Wer ist meine Frau?
  Wo wohne ich?               Was weißt du über Stefanie?   Welche Kinder habe ich?
  Wem gehört GroTeck?         Was hängt mit GroTeck zusammen?
  Was hat sich bei mir geändert?
Nach einer Antwort:  Woher weißt du das?  ·  Das stimmt nicht.  ·  Das stimmt.
                     Wie bist du darauf gekommen?
Vermutungen:         zeige vermutungen  ·  prüfe vermutungen
Rückfrage abstellen: frag nicht mehr bei Spitzname   (wieder an: frag wieder bei Spitzname)
Aufträge:   Auftrag: kunde=Müller; leistung=Schrankaufbau; entfernung=7,8 km; verkehrsmittel=Fahrrad
            ändern Auftrag 1: geplante zeit=90
            Wer ist Kunde von Auftrag 1?  ·  Was weißt du über Müller?
Bedingung:  Die Dauer von Möbelmontage ist 5 h, wenn komplex.
Quellen:    Die Dauer von Möbelmontage ist 2 h, laut Hersteller A.  ·  Blog C hat es von Hersteller A.
Dasselbe?   Müller ist vermutlich dasselbe wie Müller Köln, weil gleiche Telefonnummer.
            (… ist dasselbe wie … = bestätigt · … ist nicht dasselbe wie … = zurücknehmen)
Rechte:     zeige rechte  ·  Fahrtzeitberechnung darf an Auftragspreis weitergeben.
Ziele:      Ziel Festpreis Möbelmontage braucht Dauer von Möbelmontage, wenn normal, mit 2 Ursprüngen.
            prüfe Ziel Festpreis Möbelmontage  ·  zeige ziele
Vorrang:    Vorrang: eigene Erfahrung vor Hersteller.  ·  zeige vorrang
            (Quelle eigene Erfahrung:  …, laut eigener Erfahrung.)
Beziehung:  nach einer Antwort:  Das gilt seit 2015.  ·  Das steht in der Heiratsurkunde.
            Dazu: Anlass ist Hochzeit.  ·  Was weißt du darüber?  ·  zeige übergabe
Vorlesen:   zeige texte  ·  lies vor <Titel>  ·  stopp  ·  lies weiter  ·  wo war ich?
Titel:      wie gesprochen – lies vor Was ist GroTeck · lies vor Notes vom 9. September · lies vor 12 (Nummer aus
            „zeige texte“) · passen mehrere: Nummer, Datum oder „die neueste“ sagen
            (Textdateien liegen im Ordner 'texte' neben Luna)
Diktat:     Diktat: Einkaufsliste   … dein Text …   Diktat Ende
Öffnen:     Mehr: Texte (Knopf „Ordner öffnen“) oder Einstellungen  ·  öffne <Titel>  ·  öffne texte
Lernen:     verstehe ich etwas nicht:  Das heißt: <Satz in fester Form>  ·  zeige satzformen  ·  vergiss satzform <Nr>
Messgröße:  …, gemessen als Montagezeit.  ·  nach einer Antwort: Das ist gemessen als …  ·  im Ziel: …, gemessen als Einsatzzeit
Zuordnen:   ordne zu: <Wort>  ·  Was gehört zu <Wort>?  ·  links bei den Knotenpunkten: Doppelklick = Bereich-Haken
Bereiche:   beim Speichern: privat · Arbeit · öffentlich (auch mehrere)  ·  ändern: Wort anklicken, Haken setzen  ·  zeige öffentlich
Fotos:      Knopf „Foto“ (oder: ich möchte ein Foto geben)  ·  zeige fotos  ·  zeige foto <Nr oder Stichwort>
Eingang:    prüfe eingang <Datei>  (Vorschläge anderer KIs „von-….txt“ kommen in die Prüfliste)  ·  dann: alle gut · alle gut außer 3 · 1 bis 20 gut · einzeln
            Zurück: letzte Entscheidung zurücknehmen  ·  nimm alles aus <Datei> zurück  ·  zeige zurückgenommen
Knotenpunkte: zeige Box-1 links  ·  neuer Knotenpunkt Buch  ·  nimm Box-1 links weg  ·  schiebe Buch nach oben
            was hängt an Box-1?  ·  Bereich von Box-1: Arbeit  ·  suche passendes zu Buch  ·  zeige widersprüche
            verbinde Kapitel 1, Kapitel 2 mit Buch  (oder ⊕ neben dem Knotenpunkt)
Protokoll:  zeige protokoll  ·  zeige protokoll laut Claude  ·  zeige protokoll zu Box-1  ·  Protokoll 5 zurücknehmen
Sprechen:   Knopf „Diktieren“ (oder: hör zu) – offline; der Text kommt erst ins Eingabefeld
            Hörfehler: lunar = Luna  ·  zeige hörfehler   (Wörter, die oft falsch erkannt werden)
Regeln:     Regel: privat nur mit ja an Facebook.  ·  Regel: Kinder nie an Facebook.  ·  zeige regeln  ·  prüfe regeln
            Darf Foto 1 an Facebook?  ·  Regel 1 gehört zu Datenschutz.  ·  Regel 1 gilt nicht mehr.
Ausgang:    Ich brauche Foto 1 für Facebook.  ·  Foto 1 für Facebook brauche ich nicht mehr.  ·  zeige ausgang
Aus Texten: lerne aus <Titel>  ·  zeige prüfliste  ·  1 gut, 2 gut, 3 nicht gut  ·  1 bis 5 gut  ·  alle gut
            einzeln (dann je Vorschlag: gut · nicht gut · später · stopp)
            zeige erklärliste  ·  Satz 3 heißt: <Satz in fester Form>  ·  Satz 3 weglassen  ·  Knopf „Prüfliste“
            Satz 10 bis 19 weglassen  ·  alle Sätze weglassen  ·  erklärliste leeren
Anzeigen:   zeige GroTeck · zeige alles · zeige wörter · zeige module · zeige modul Speicher
Universum:  Feld rechts oben anklicken = groß  ·  dort: Punkt anklicken = in die Mitte
            Doppelklick = Einzelheiten  ·  oben: Mitte suchen  ·  Zurück  ·  Ich in die Mitte  ·  2 oder 3 Schritte
            Punkt ziehen (Verbundene gehen mit)  ·  Mausrad = Zoom  ·  freie Fläche ziehen = schieben  ·  Ordnen
            Ansehen als: ich / Arbeit / öffentlich (Rand = Freigabe)  ·  prüfe doppelte
Module:     modul einschalten Fahrtzeitberechnung · modul ausschalten Fahrtzeitberechnung
Bei Rückfragen: ja / nein / abbrechen - oder die Knöpfe über dem Eingabefeld.
Graue Antworten kommen vom Sprachzentrum (Plaudern). Sie können falsch sein
und werden nie gespeichert."""

NICHT_ERKANNT = ("Das habe ich nicht erkannt. Ich rate nicht.\n"
                 "('hilfe' zeigt, welche Sätze ich verstehe)")

# ---------------------------------------------------------------- Luna
# [TE] Speicherort: beim ersten Start wählbar, gemerkt in dieser Datei
EINSTELLUNGEN_DATEI = "luna-einstellungen.json"
SPEICHER_DATEI = "luna.db"
QUELLE_SPRACHZENTRUM = "Inhaber (Satz vom Sprachzentrum verstanden)"   # [TE]

# [TE] Sprachzentrum = offizielles llama.cpp (llama-server) + Modelldatei.
#      Beides liegt neben Luna.exe. Es läuft nur auf diesem PC (127.0.0.1).
ORDNER_RECHENTEIL = "rechenteil"
ORDNER_MODELL = "modell"
ORDNER_MODULE = "module"            # [TE] weitere Module (Gesamtplan Punkt 27)
ORDNER_BILDER = "bilder"            # [TE] ab 1.16: Kopien deiner Fotos
ORDNER_EINGANG = "eingang"          # [TE] ab 1.16: Vorschläge anderer KIs (Plan H)
SATZFORM_TYP = "satzform"           # [TE] ab 1.17: gelernte Satzform (Plan H)
BEREICH_TYP = "bereich_name"        # [TE] ab 1.20: die Bereiche privat / Arbeit / öffentlich
BEREICH = "bereich"                 # [TE] ab 1.20: [Eintrag] --bereich--> [privat]
BEREICHE = ("privat", "Arbeit", "öffentlich")
# [TE] ab 1.23: Regelbox (Plan A + M) - deine Regeln als Daten, Form U–B–U
NUR_MIT_JA, NIE = "nur_mit_ja", "nie"   # [privat] --nur mit ja--> [Facebook] · [Kinder] --nie--> [Facebook]
REGEL_WOERTER = {NUR_MIT_JA: "nur mit ja", NIE: "nie"}
FREIGEGEBEN = "freigegeben_für"       # [TE] ab 1.23: Ausgang-Vermerk [Foto] --freigegeben für--> [Facebook]
ANZEIGE_NEU = {**REGEL_WOERTER, FREIGEGEBEN: "freigegeben für"}
META |= {NUR_MIT_JA, NIE, FREIGEGEBEN}  # [TE] Regeln und Vermerke sind keine Tatsachen über die Welt
REGELBUENDEL_TYP = "regelbündel"      # [TE] ab 1.23: "Regel 1 gehört zu Datenschutz."
DRIN = "drin"                         # [TE] ab 1.23: Ergebnis der Prüfstelle ohne Freigabe (bleibt drin)
ORDNER_AUSGANG = "ausgang"            # [TE] ab 1.23: Kopien für außen (einmalige Freigabe)
EINGANG_GRENZE = 30                   # [TE] ab 1.23: mehr neue Zeilen im Eingang -> erst Übersicht
EINGANG_MAX_ZEILEN = 500              # [TE] ab 1.28: so viele neue Zeilen je Datei lese ich auf einmal in die Prüfliste
ENTSCHEIDUNGEN_MAX = 30               # [TE] ab 1.28: so viele Entscheidungen merke ich mir zum Zurücknehmen
KNOTEN_VORSCHLAEGE_MAX = 20           # [TE] ab 1.29 (B2): so viele Vorschläge je Knotenpunkt auf einmal
KNOTEN_ZEILEN_MAX = 60                # [TE] ab 1.29: „was hängt an …“ zeigt höchstens so viele Zeilen
BAUM_WOERTER = (GEHOERT_ZU, IST_EIN)  # [TE] ab 1.29: Box in Box - woran etwas hängt (Knotenpunkte, Bereich)
OFFENHEIT = {"privat": 0, "Arbeit": 1, "öffentlich": 2}   # [TE] ab 1.29: kleiner = strenger
NACHBAR_GRENZE = 15                   # [TE] ab 1.29 (B2): Punkte mit mehr Verbindungen zählen nicht als „gleicher Nachbar“
TEST_ORDNER = "Test-1.29"             # [TE] ab 1.29: Testfassung - Kopie von Speicher und Einstellungen
# [TE] ab 1.29: Knotenpunkte links (nur Anzeige), Bereich am Knotenpunkt, Zusammenziehen, Widerspruch, Protokoll
KNOTEN_WEG = re.compile(r"^(?:(?:nimm|lösche|loesche|entferne)\s+(?P<name>.+?)\s+links\s+(?:weg|raus)"
                        r"|(?:entferne|lösche|loesche)\s+(?:den\s+)?knotenpunkt\s+(?P<name2>.+?))\s*[.!]?$", re.I)
KNOTEN_NEU = re.compile(r"^(?:(?:neuer|neuen)\s+knotenpunkt|knotenpunkt)\s*:?(?:\s+(?P<name>.+?))?\s*[.!]?$", re.I)
VERBINDE_SATZ = re.compile(r"^verbinde\s+(?P<was>.+?)\s+mit\s+(?P<ziel>.+?)\s*[.!]?$", re.I)
DOPPELT_SATZ = re.compile(r"^(?:prüfe|pruefe|zeige|suche)\s+(?:die\s+)?doppelten?(?:\s+eintr(?:ä|ae)ge)?\s*[.!?]?$", re.I)
DOPPELT_TITEL = re.compile(r"^(?:herr|frau|hr\.?|fr\.?|dr\.?|prof\.?)\s+", re.I)   # [TE] ab 1.29: Anrede weglassen
KNOTEN_LINKS = re.compile(r"^(?:zeige?|nimm|setze?|stelle?)\s+(?P<name>.+?)\s+links(?:\s+(?:an|dazu|auf|hin))?\s*[.!]?$", re.I)
KNOTEN_SCHIEBEN = re.compile(r"^(?:schiebe?|setze?|stelle?)\s+(?P<name>.+?)\s+(?:links\s+)?(?:nach|ganz\s+nach)\s+"
                             r"(?P<wohin>oben|unten)\s*[.!]?$", re.I)
KNOTEN_DARAN = re.compile(r"^was\s+h(?:ä|ae)ngt\s+(?:alles\s+)?an\s+(?P<name>.+?)\s*[?.!]?$", re.I)
KNOTEN_SUCHEN = re.compile(r"^(?:(?:suche?|such|finde?)\s+(?:passendes|passende\s+einträge|passende\s+eintraege|vorschläge|"
                           r"vorschlaege)\s+(?:zu|für|fuer)\s+(?P<name>.+?)|(?:zusammenziehen|ziehe?\s+zusammen)\s*:?\s+"
                           r"(?P<name2>.+?))\s*[.!?]?$", re.I)
BEREICH_SETZEN = re.compile(r"^(?:der\s+)?bereich\s+(?:von\s+|für\s+|fuer\s+)?(?P<name>.+?)\s*(?::|=|\bist\b|\bsoll\s+sein\b)\s*"
                            r"(?P<b>[^:=]+?)\s*[.!]?$", re.I)
WIDERSPRUECHE_ZEIGEN = re.compile(r"^zeige?\s+(?:die\s+|alle\s+)?widerspr(?:ü|ue)ch(?:e)?\s*[.!?]?$", re.I)
PROTOKOLL_ZEIGEN = re.compile(r"^zeige?\s+(?:das\s+|mir\s+das\s+)?protokoll(?:\s+(?P<filter>.+?))?\s*[.!?]?$", re.I)
PROTOKOLL_ZURUECK = re.compile(r"^(?:nimm\s+)?protokoll\s*(?:nr\.?\s*|nummer\s+)?(?P<nr>\d+)\s+zur(?:ü|ue)ck(?:nehmen|\s+nehmen)?"
                               r"\s*[.!]?$", re.I)
# [TE] ab 1.28: zurücknehmen - die letzte Entscheidung oder alles aus einer Datei (nichts wird gelöscht)
LETZTE_ZURUECK = re.compile(r"^(?:↶\s*)?(?:(?:die\s+)?letzte\s+(?:entscheidung|antwort)\s+zur(?:ü|ue)ck(?:nehmen|\s+nehmen)"
                            r"|nimm\s+(?:die\s+)?letzte\s+(?:entscheidung|antwort)\s+zur(?:ü|ue)ck"
                            r"|r(?:ü|ue)ckg(?:ä|ae)ngig(?:\s*:?\s*letzte\s+(?:entscheidung|antwort))?"
                            r"|mach\s+(?:das|die\s+letzte\s+entscheidung)\s+r(?:ü|ue)ckg(?:ä|ae)ngig"
                            r"|zur(?:ü|ue)cknehmen)\s*[.!]?$", re.I)
ALLES_ZURUECK = re.compile(r"^nimm\s+alles\s+aus\s+(?P<datei>.+?)\s+zur(?:ü|ue)ck\s*[.!]?$", re.I)
ZEIGE_ZURUECK = re.compile(r"^zeige?\s+(?:das\s+|die\s+)?zur(?:ü|ue)ckgenommene?n?(?:\s+entscheidungen)?\s*[.!]?$", re.I)
# [TE] ab 1.28: Klartext-Knöpfe - gelten nur bei der passenden Frage („nicht speichern“ heißt nie „neuer Eintrag“)
KLARTEXT_JA_NEIN = {"speichern": True, "nicht speichern": False, "übernehmen": True, "nicht übernehmen": False}
KLARTEXT_DIESELBE = {"gleicher eintrag": True, "neuer eintrag": False, "derselbe eintrag": True, "anderer eintrag": False}
BILD_ENDUNGEN = (".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".heic")
# [TE] ab 1.24: Lernen aus Texten - Prüfliste (du sagst je Vorschlag gut / nicht gut) und Erklär-Liste
LERN_GRENZE_ZEILEN = 20000            # [TE] so viele Zeilen eines Textes lese ich auf einmal
LERN_ANZEIGE = 30                     # [TE] so viele Punkte zeige ich im Chat auf einmal
ERKLAER_JE_TEXT = 10                  # [TE] so viele unverstandene Sätze je Text kommen in die Erklär-Liste
ERKLAER_MAX = 100                     # [TE] und höchstens so viele insgesamt (sonst wird sie unübersichtlich)
LERN_WORTE_MAX = 4                    # [TE] Bezugspunkt und Wert aus einem Text: höchstens so viele Wörter
LERN_SATZ_MAX = 16                    # [TE] längere Sätze sind selten eine klare Tatsache
ZAHLWOERTER = {"eins": 1, "zwei": 2, "zwo": 2, "drei": 3, "vier": 4, "fünf": 5, "fuenf": 5, "sechs": 6,
               "sieben": 7, "acht": 8, "neun": 9, "zehn": 10, "elf": 11, "zwölf": 12, "zwoelf": 12,
               "dreizehn": 13, "vierzehn": 14, "fünfzehn": 15, "fuenfzehn": 15, "sechzehn": 16, "siebzehn": 17,
               "achtzehn": 18, "neunzehn": 19, "zwanzig": 20, "dreißig": 30, "dreissig": 30, "vierzig": 40,
               "fünfzig": 50, "fuenfzig": 50, "sechzig": 60, "siebzig": 70, "achtzig": 80, "neunzig": 90}
PRUEF_GUT = {"gut", "ja", "richtig", "passt", "stimmt", "ok", "okay", "korrekt", "übernehmen", "uebernehmen",
             "speichern"}
PRUEF_NICHT = {"nichtgut", "schlecht", "falsch", "nein", "nicht", "weg", "verwerfen", "streichen"}
PRUEF_FUELL = {"nummer", "nr", "punkt", "die", "der", "das", "ist", "sind", "und", "auch", "bitte", "sowie", "beide",
               "beides", "vorschlag", "vorschläge", "vorschlaege"}
# Dennis' Grundsätze in seinem Wortlaut (Plan A und M) - fest eingebaut: sie beschreiben, WIE Luna
# arbeitet. Als Daten änderbar wären sie nur scheinbar: Luna baut ihren Code nicht selbst um.
GRUNDSAETZE_A = [
    "U – B – U (Unterschied – Bezug – Unterschied)",
    "Ohne 2 keine 3, ohne 3 keine 2.",
    "Ich muss nicht alles wissen, ich muss nur wissen, wo es steht.",
    "Vertrauen ist gut, Kontrolle ist besser – auch bei sich selbst.",
    "Vom Kleinsten zum Größten, vom Größten zum Kleinsten.",
    "So wenig wie nötig, so viel wie benötigt.",
    "Einer für alle, alle für einen – Box in Box in Box (Tüte in Tüte).",
    "Zeit ist Bezug – und kann auch Unterschied sein.",
    "Ziel erreicht – STOPP, auch bei Rückkopplung (STOPP beendet die Suche, der Weg bleibt).",
    "In jeder Lüge steckt auch ein Fünkchen Wahrheit.",
    "Eine Lüge ist auch eine Wahrheit.",
    "Keine Information ist auch eine Information.",
]
GRUNDSAETZE_M = [
    "Gleiche Grundsprache / gleiches Grundsystem in jeder Box – jede Box darf ihre eigene Fachsprache haben",
    "So wenig wie nötig, so viel wie benötigt",
    "Ich muss nicht alles wissen, ich muss nur wissen, wo es steht",
    "Vertrauen ist gut, Kontrolle ist besser – auch bei sich selbst",
    "Der Weg ist das Ziel",
    "Vom Kleinsten zum Größten, vom Größten zum Kleinsten",
    "Auf jeder Ebene beliebig viele Boxen/Module (1 → 1000 → 1 Million und zurück)",
    "Schattenkopien; wie und wo gespeichert wird, ist egal – an der Übergabestelle muss es gleich sein",
    "Nicht hierarchisch, sondern Beziehungsnetzwerk",
    "Kleinste sinnvolle Verbindung · U–B–U",
    "Zeit ist Bezug und Unterschied; ein Bezugs-/Beziehungspunkt kann wieder Bezug oder Unterschied sein, "
    "ein Unterschied ein Bezug und ein Bezug ein Unterschied",
]
TEXT_TYP = "text"                   # [TE] ab 1.19: Eintrag für eine Textdatei (Wegweiser)
FOTO_TYP = "foto"                   # [TE] ab 1.16: Eintrag für ein Foto (Wegweiser zur Datei)
MISST = "misst"                     # [TE] ab 1.18: [Beziehung] --misst--> [Messgröße] (C2)
ZEIGT = "zeigt"                     # [TE] ab 1.16: [Foto] --zeigt--> [Inhalt]
ORDNER_TEXTE = "texte"              # [TE] ab 1.12: Textdateien zum Vorlesen und Diktate (Plan J)
ORDNER_SPRACHE = "sprache"          # [TE] ab 1.13: libvosk.dll + deutsches Modell (Plan G)
ORDNER_SPRACHMODELL = "modell-de"   # [TE] ab 1.13: Unterordner von 'sprache'
ORDNER_SCHATTEN = "Schattenkopien"  # [TE] liegt im gewählten Speicherort
SPRACHZENTRUM_KONTEXT = 2048        # [TE] so klein wie möglich (Arbeitsspeicher)
SPRACHZENTRUM_LADEZEIT = 300        # [TE] Sekunden, bis "Laden fehlgeschlagen"
# [TE] Feste Plätze im Rechenteil: jeder behält seinen vorgerechneten Anfang
PLATZ_VERSTEHEN, PLATZ_PLAUDERN = 0, 1
# [LLM-STELLE] Chat-Format des Modells Boldt-1B-IT-Preview (laut Modellbeschreibung).
#              Ein anderes Modell kann ein anderes Format brauchen - nur hier ändern.
CHAT_FORMAT = {"system": "<|system|>\n{}<|endoftext|>",
               "user": "<|user|>\n{}<|endoftext|>",
               "assistant": "<|assistant|>\n{}<|endoftext|>",
               "antwort": "<|assistant|>\n",
               "stopp": ["<|endoftext|>", "<|user|>", "<|system|>"]}
SONDERZEICHEN = ("<|endoftext|>", "<|user|>", "<|assistant|>", "<|system|>", "<|pad|>")
OHNE_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))

# [TE] ab 1.6: Quelle am Satzende ("..., laut Hersteller A.") - Blaupause Regel 6
QUELLE_SATZ = re.compile(r",?\s*\(?\s*(?:laut|lt\.|gem(?:ä|ae)(?:ß|ss))\s+(?P<q>[^,()!?]+?)\s*\)?\s*(?P<ende>[.!?]*)$",
                         re.I)
# [TE] ab 1.10: Sätze, mit denen das Sprachzentrum seine Anweisung wiederholt (beobachtet 01.10.2026)
ANWEISUNG_MARKER = re.compile(r"erfinde\s+keine\s+tatsachen|antworte\s+kurz|ein\s+bis\s+zwei\s+s(?:ä|ae)tze"
                              r"|nur\s+(?:den|seinen|ihren|deinen|meinen)\s+namen|wei(?:ß|ss)\s+(?:nichts|nur)\s+(?:über|ueber)"
                              r"|du\s+bist\s+" + KI_NAME + r"\b|freundliche\s+ki\s+auf\s+dem\s+pc"
                              r"|(?:meine|deine)[nr]?\s+(?:anweisung|vorgabe)n?", re.I)
ANWEISUNG_ANTEIL = 0.7      # [TE] so viel Wortgleichheit mit der Anweisung = Wiederholung
# [TE] ab 1.9: Ziele (Blaupause Regel 9 und 10)
ZIEL_SATZ = re.compile(r"^ziel\s+(?P<name>[^,.!?]+?)\s+braucht\s+(?P<rest>.+?)\s*[.!]?$", re.I)
ZIEL_PRUEFEN = re.compile(r"^(?:pr(?:ü|ue)fe\s+(?:das\s+)?ziel\s+(?P<a>[^?.!]+?)"
                          r"|ist\s+(?:das\s+)?ziel\s+(?P<b>[^?.!]+?)\s+erreicht)\s*[.!?]?$", re.I)
ZAHLWORT = {"ein": 1, "einem": 1, "eins": 1, "einen": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5, "fuenf": 5}
# [TE] ab 1.8: "Fahrtzeitberechnung darf an Auftragspreis weitergeben." (Regel 8)
WEITERGEBEN_SATZ = re.compile(r"^(?P<von>[^,.!?]+?)\s+darf\s+(?P<nicht>nicht(?:s)?\s+)?(?:mehr\s+)?an\s+(?P<an>[^,.!?]+?)"
                              r"\s+weitergeben\s*[.!]?$", re.I)
# [TE] ab 1.7: "A ist vermutlich dasselbe wie B, weil ..." - Zusammenführung (Regel 2)
GLEICH_SATZ = re.compile(r"^(?P<a>[^,.!?]+?)\s+(?:ist|sind)\s+(?P<nicht>nicht\s+)?(?P<vermutet>(?:vermutlich|wahrscheinlich"
                         r"|vielleicht|wohl)\s+)?(?:dasselbe|derselbe|dieselbe|das\s+gleiche|der\s+gleiche|die\s+gleiche)"
                         r"\s+wie\s+(?P<b>[^,.!?]+?)(?:\s*,?\s*weil\s+(?P<grund>[^.!?]+?))?\s*[.!]?$", re.I)
# [TE] ab 1.6: "Blog C hat es von Hersteller A." - Quellenkette
KETTE_SATZ = re.compile(r"^(?P<a>[^,.!?]+?)\s+(?:hat\s+(?:es|das|dies|die\s+angabe|den\s+wert)\s+(?:von|aus)"
                        r"|beruft\s+sich\s+auf|zitiert|(?:ü|ue)bernimmt\s+(?:es\s+)?von)\s+(?P<b>[^,.!?]+?)\s*[.!]?$",
                        re.I)
# [TE] ab 1.5: Bedingung am Satzende ("..., wenn komplex.") - Blaupause Regel 7
BEDINGUNG_SATZ = re.compile(r",?\s+(?:wenn|falls|sofern)\s+(?P<b>[^,.!?]+?)\s*(?P<ende>[.!?]*)$", re.I)
# [TE] ab 1.11: Vorrangregel ("Vorrang: eigene Erfahrung vor Hersteller." - Blaupause §5)
VORRANG_SATZ = re.compile(r"^(?:vorrang(?:regel)?\s*:\s*(?P<a>[^,.!?:]+?)\s+vor\s+(?P<b>[^,.!?]+?)"
                          r"|(?P<a2>[^,.!?:]+?)\s+(?:hat|haben)\s+(?:den\s+)?vorrang\s+vor\s+(?P<b2>[^,.!?]+?))"
                          r"\s*[.!]?$", re.I)
# [TE] ab 1.11: "laut eigener Erfahrung" = Quelle "eigene Erfahrung"
ERFAHRUNG_LAUT = re.compile(r"(?:meiner\s+|meine\s+)?(?:eigene[nr]?\s+)?erfahrung(?:en)?", re.I)
# [TE] ab 1.11: Beziehung als Bezugspunkt (Plan E) - Sätze über die zuletzt gezeigte Beziehung
UEBER_BEZIEHUNG = [
    (re.compile(r"^(?:das|dies)\s+(?:ist|wurde|war)\s+gemessen\s+als\s+(?P<wert>.+?)\s*[.!]?$", re.I), "misst"),
    (re.compile(r"^(?:das|dies)\s+misst\s+(?:die\s+|den\s+|das\s+)?(?P<wert>.+?)\s*[.!]?$", re.I), "misst"),
    (re.compile(r"^(?:das|dies)\s+gilt\s+(?P<wort>seit|bis|ab)\s+(?P<wert>.+?)\s*[.!]?$", re.I), None),
    (re.compile(r"^(?:das|dies)\s+steht\s+(?:in|im|auf|bei)\s+(?:der\s+|dem\s+|den\s+|einer\s+|einem\s+)?"
                r"(?P<wert>.+?)\s*[.!]?$", re.I), "steht in"),
    (re.compile(r"^dazu\s*:\s*(?P<wort>[^,.!?:]+?)\s+(?:ist|sind|war|waren|lautet)\s+(?P<wert>.+?)\s*[.!]?$",
                re.I), None),
]
DARUEBER = re.compile(r"^(?:und\s+)?(?:was\s+(?:wei(?:ß|ss|s)t\s+du\s+(?:noch\s+)?(?:dar(?:ü|ue)ber|dazu)"
                      r"|h(?:ä|ae)ngt\s+(?:noch\s+)?(?:da)?ran)|zeige?\s+(?:mir\s+)?(?:das|dazu))\s*[?.!]?$", re.I)
UEBERGABE_SATZ = re.compile(r"^zeige?\s+(?:die\s+)?(?:ü|ue)bergabe(?:stelle)?\s*[.!?]?$", re.I)
# [TE] ab 1.12: Vorlesen und Diktat (Plan J)
LIES_VOR = re.compile(r"^(?:lies|lese)\s+(?:mir\s+)?(?:bitte\s+)?vor\s*:?\s*(?P<titel>.*?)\s*[.!]?$"
                      r"|^(?:lies|lese)\s+(?:mir\s+)?(?:bitte\s+)?(?P<titel2>.+?)\s+vor\s*[.!]?$", re.I)
LIES_WEITER = re.compile(r"^(?:lies\s+weiter|lese\s+weiter|weiter\s*lesen|weiterlesen|weiter)\s*[.!]?$", re.I)
LIES_VORNE = re.compile(r"^(?:(?:lies|lese)\s+von\s+vorne(?:\s+vor)?|von\s+vorne\s+(?:vor)?lesen)\s*[.!]?$", re.I)
LIES_STOPP = re.compile(r"^(?:stopp|stop|halt|pause|h(?:ö|oe)r\s+auf|sei\s+still|ruhe|aufh(?:ö|oe)ren)\s*[.!]?$", re.I)
WO_WAR_ICH = re.compile(r"^wo\s+(?:war|bin|waren)\s+(?:ich|wir)(?:\s+stehen\s+geblieben)?\s*\??$", re.I)
ZEIGE_TEXTE = re.compile(r"^zeige?\s+(?:die\s+|meine\s+)?(?:texte|b(?:ü|ue)cher|diktate)\s*[.!?]?$", re.I)
DIKTAT_START = re.compile(r"^diktat\s*:?\s*(?P<titel>[^.!?]+?)\s*[.!]?$", re.I)
DIKTAT_ENDE = re.compile(r"^(?:diktat\s+(?:ende|beenden|fertig|aus|stopp)|ende\s+(?:des\s+)?diktats?|diktatende)\s*[.!]?$",
                         re.I)
# [TE] ab 1.20: Bereiche (Plan B)
BEREICH_ZEIGEN = re.compile(r"^zeige?\s+(?:alles\s+)?(?:aus\s+|in\s+|im\s+)?(?:dem\s+)?(?:bereich\s+)?"
                            r"(?P<b>privat|arbeit|(?:ö|oe)ffentlich)\s*[.!?]?$", re.I)
# [TE] ab 1.23: Regelbox - "Regel: privat nur mit ja an Facebook." / "Regel: Kinder nie an Facebook."
REGEL_SATZ = re.compile(r"^regel\s*:?\s+(?P<von>[^,.!?:]+?)\s+(?P<wort>nur\s+mit\s+(?:(?:meinem|deinem|einem|dem)\s+)?"
                        r"(?:ja|zustimmung|freigabe|erlaubnis)|nie(?:mals)?|nicht)\s+(?:an|zu|nach|auf|f(?:ü|ue)r|in|bei)\s+"
                        r"(?P<nach>[^,.!?]+?)(?:\s+(?:geben|weitergeben|schicken|hochladen|posten))?\s*[.!]?$", re.I)
REGEL_WEG = re.compile(r"^(?:regel\s+(?P<nr>\d+)\s+(?:gilt\s+nicht\s+mehr|zur(?:ü|ue)cknehmen|aufheben|l(?:ö|oe)schen)"
                       r"|(?:vergiss|nimm|hebe?)\s+(?:die\s+)?regel\s+(?P<nr2>\d+)(?:\s+(?:zur(?:ü|ue)ck|auf))?)\s*[.!]?$", re.I)
REGEL_BUENDEL = re.compile(r"^regeln?\s+(?P<nrn>\d+(?:\s*(?:,|und|\+)\s*\d+)*)\s+(?:geh(?:ö|oe)r(?:t|en)\s+zu|kommt\s+in"
                           r"|kommen\s+in)\s+(?P<box>[^.!?]+?)\s*[.!]?$", re.I)
REGELN_ZEIGEN = re.compile(r"^zeige?\s+(?:die\s+|meine\s+|alle\s+)?regeln(?:\s+(?:von\s+|zu\s+|in\s+|im\s+)?"
                           r"(?P<box>[^.!?]+?))?\s*[.!?]?$", re.I)
REGELN_PRUEFEN = re.compile(r"^(?:(?:pr(?:ü|ue)fe|kontrolliere)\s+(?:die\s+|meine\s+|alle\s+)?regeln"
                            r"|regeln\s+pr(?:ü|ue)fen)\s*[.!?]?$", re.I)
DARF_SATZ = re.compile(r"^darf\s+(?:ich\s+)?(?P<was>.+?)\s+(?:an|zu|nach|auf|in|f(?:ü|ue)r)\s+(?P<ziel>[^?.!]+?)"
                       r"(?:\s+(?:geben|weitergeben|schicken|hochladen|posten|gehen|raus))?\s*[?.!]?$", re.I)
# [TE] ab 1.23: Ausgang - "Ich brauche Foto 1 für Facebook." / "Foto 1 für Facebook brauche ich nicht mehr."
BRAUCHE_SATZ = re.compile(r"^(?:ich\s+)?(?:brauche?|ben(?:ö|oe)tige)\s+(?P<was>.+?)\s+f(?:ü|ue)r\s+(?P<ziel>[^.!?]+?)"
                          r"(?P<nicht>\s+nicht\s+mehr)?\s*[.!]?$", re.I)
NICHT_MEHR_SATZ = re.compile(r"^(?P<was>.+?)\s+f(?:ü|ue)r\s+(?P<ziel>[^.!?]+?)\s+(?:brauche?\s+ich|ben(?:ö|oe)tige\s+ich)"
                             r"\s+nicht\s+mehr\s*[.!]?$", re.I)
GIB_WEITER_SATZ = re.compile(r"^(?:gib|gebe)\s+(?:weiter\s*:\s*)?(?P<was>.+?)\s+an\s+(?P<ziel>[^.!?]+?)(?:\s+weiter)?\s*[.!]?$"
                             r"|^weitergeben\s*:\s*(?P<was2>.+?)\s+an\s+(?P<ziel2>[^.!?]+?)\s*[.!]?$", re.I)
AUSGANG_ZEIGEN = re.compile(r"^zeige?\s+(?:mir\s+)?(?:den\s+)?ausgang\s*[.!?]?$", re.I)
AUSGANG_OEFFNEN = re.compile(r"^(?:ö|oe)ffne\s+(?:den\s+)?(?:ordner\s+)?ausgang(?:\s+ordner)?\s*[.!]?$", re.I)
EINGANG_DATEI = re.compile(r"^pr(?:ü|ue)fe\s+(?:den\s+)?eingang\s*:?\s+(?P<datei>.+?)\s*[.!?]?$", re.I)
# [TE] ab 1.24: Lernen aus Texten - "lerne aus Brief", Prüfliste ("1 gut, 3 nicht gut"), Erklär-Liste
LERNE_AUS = re.compile(r"^(?:lerne?|lern)\s+(?:aus|von|mit)\s+(?:dem\s+|der\s+|den\s+|meinem\s+|meiner\s+|meinen\s+)?"
                       r"(?:(?:text|datei)\b\s*:?\s*)?(?P<titel>[^?!]+?)\s*[.!]?$", re.I)
PRUEFLISTE_ZEIGEN = re.compile(r"^(?:zeige?\s+(?:mir\s+)?(?:die\s+|deine\s+|meine\s+)?|(?:ö|oe)ffne\s+(?:die\s+)?)?"
                               r"(?:pr(?:ü|ue)f\s*-?\s*liste|vorschlags\s*-?\s*liste)\s*[.!?]?$", re.I)
ERKLAERLISTE_ZEIGEN = re.compile(r"^(?:zeige?\s+(?:mir\s+)?(?:die\s+|deine\s+|meine\s+)?)?erkl(?:ä|ae)r(?:ungs)?\s*-?\s*"
                                 r"liste\s*[.!?]?$|^was\s+verstehst\s+du\s+(?:noch\s+)?nicht\s*[?.!]?$", re.I)
ERKLAERE_SATZ = re.compile(r"^(?:erkl(?:ä|ae)re?n?\s+(?:mir\s+)?(?:den\s+)?(?:satz\s+)?(?P<nr>\S+?)"
                           r"|(?:den\s+)?satz\s+(?P<nr2>\S+?)\s+erkl(?:ä|ae)ren)\s*[.!]?$", re.I)
SATZ_HEISST = re.compile(r"^(?:(?:satz|nummer|nr\.?)\s*(?P<nr>\S+?)\s+(?:hei(?:ß|ss)t|bedeutet)\s*:?"
                         r"|(?P<nr2>\d+)\s+(?:hei(?:ß|ss)t|bedeutet)\s*:)\s*(?P<satz>\S.*)$", re.I)
SATZ_WEG = re.compile(r"^(?:(?:den\s+)?satz\s+(?P<nr>\S+?)\s+(?:weglassen|streichen|(?:ist\s+)?unwichtig"
                      r"|(?:ü|ue)berspringen|ignorieren|weg)|(?:streiche|vergiss|ignoriere)\s+(?:den\s+)?satz\s+"
                      r"(?P<nr2>\S+?))\s*[.!]?$", re.I)
PRUEF_EINZELN = re.compile(r"^(?:(?:die\s+)?pr(?:ü|ue)f\s*-?\s*liste\s+)?(?:einzeln(?:\s+(?:durchgehen|pr(?:ü|ue)fen))?"
                           r"|durchgehen|(?:einen|eins|einer)\s+nach\s+dem\s+anderen)\s*[.!]?$"
                           r"|^geh(?:e|en)?\s+(?:mit\s+mir\s+)?(?:die\s+)?pr(?:ü|ue)f\s*-?\s*liste\s+(?:einzeln\s+)?durch\s*[.!]?$"
                           r"|^frag\s+mich\s+(?:einzeln|einen\s+nach\s+dem\s+anderen)\s*[.!]?$", re.I)
# [TE] ab 1.19: Zuordnen (Plan R)
ZUORDNEN = re.compile(r"^(?:ordne\s+zu|zuordnen|f(?:ü|ue)ge\s+zusammen)\s*:?\s*(?P<box>[^?!]+?)\s*[.!?]?$", re.I)
# [TE] ab 1.18: Vergleichbarkeit (C2) - "..., gemessen als Montagezeit"
MESS_SATZ = re.compile(r",?\s*gemessen\s+als\s+(?P<m>[^,.!?]+)", re.I)
# [TE] ab 1.17: Satzformen lernen ("Das heißt: ...") und verwalten
LEHREN = re.compile(r"^(?:das\s+hei(?:ß|ss)t|gemeint\s+ist|damit\s+meine\s+ich|anders\s+gesagt|richtig\s+w(?:ä|ae)re)"
                    r"\s*:?\s*(?P<satz>.+)$", re.I)
SATZFORMEN_ZEIGEN = re.compile(r"^zeige?\s+(?:die\s+|meine\s+|gelernte[n]?\s+)*satzformen\s*[.!?]?$", re.I)
SATZFORM_VERGESSEN = re.compile(r"^vergiss\s+(?:die\s+)?satzform\s+(?P<nr>\d+)\s*[.!]?$", re.I)
# [TE] ab 1.16: Fotos geben und wiedersehen, Eingang für andere KIs
FOTO_GEBEN = re.compile(r"^(?:ich\s+(?:m(?:ö|oe)chte|will)\s+)?(?:dir\s+)?(?:ein(?:e)?\s+|das\s+)?(?:foto|bild)\s+"
                        r"(?:geben|speichern|ablegen|hinzuf(?:ü|ue)gen|reingeben|reinlegen|hochladen)\s*[.!]?$", re.I)
FOTOS_LISTE = re.compile(r"^zeige?\s+(?:mir\s+)?(?:alle\s+|meine\s+)?(?:fotos|bilder)\s*[.!?]?$", re.I)
FOTO_ZEIGEN = re.compile(r"^(?:zeige?\s+(?:mir\s+)?(?:das\s+)?(?:foto|bild)|ich\s+(?:m(?:ö|oe)chte|will)\s+(?:das\s+)?"
                         r"(?:foto|bild)\s+(?:wieder\s*)?sehen)(?:\s+(?:von|vom|mit|der|die|das)?\s*(?P<was>[^?.!]+?))?\s*[.!?]?$",
                         re.I)
EINGANG_PRUEFEN = re.compile(r"^(?:pr(?:ü|ue)fe\s+(?:den\s+)?eingang|eingang\s+pr(?:ü|ue)fen|zeige?\s+(?:den\s+)?eingang"
                             r"|eingang)\s*[.!?]?$", re.I)
KI_NAMEN = {"claude": "Claude", "chatgpt": "ChatGPT", "gpt": "ChatGPT", "gemini": "Gemini", "kimi": "Kimi"}
# [TE] ab 1.15: Textdateien und den Ordner 'texte' öffnen
ORDNER_OEFFNEN = re.compile(r"^(?:ö|oe)ffne\s+(?:den\s+)?(?:ordner\s+)?(?:texte|textordner|texte-ordner)"
                            r"(?:\s+ordner)?\s*[.!]?$", re.I)
DATEI_OEFFNEN = re.compile(r"^(?:ö|oe)ffne\s+(?:die\s+datei\s+)?(?P<titel>.+?)\s*[.!]?$", re.I)
# [TE] ab 1.13: "hör zu" startet die lokale Spracheingabe (Plan G)
HOER_ZU = re.compile(r"^(?:h(?:ö|oe)r\s+(?:mir\s+)?zu|diktieren|mikrofon(?:\s+an)?)\s*[.!]?$", re.I)
# [TE] ab 1.14: Hörfehler-Liste für die Spracheingabe ("Hörfehler: lunar = Luna")
HOERFEHLER_SATZ = re.compile(r"^h(?:ö|oe)rfehler\s*:?\s*(?P<falsch>[^=→]+?)\s*(?:=|->|→|\bist\b|\bhei(?:ß|ss)t\b)\s*"
                             r"(?P<richtig>[^.!?]+?)\s*[.!]?$", re.I)
ZEIGE_HOERFEHLER = re.compile(r"^zeige?\s+(?:die\s+|meine\s+)?h(?:ö|oe)rfehler\s*[.!?]?$", re.I)
# [TE] Gruß am Satzanfang ("Hi Luna, ...") wird erkannt und abgetrennt
GRUSS = r"(?:hallo|hi|hey|moin|servus|tach|na|guten\s+(?:morgen|tag|abend))"
# [TE] Nur Aussagen mit einem dieser Verben gehen zum Verstehen ans Sprachzentrum
#      ("Mir geht es gut" oder "Erzähl mir was" sind Plaudern, keine Tatsache)
FAKT_VERB = re.compile(r"\b(?:ist|sind|war|waren|hei(?:ß|ss)t|hei(?:ß|ss)en|hat|habe|haben|hab"
                       r"|geh(?:ö|oe)rt|geh(?:ö|oe)ren|wohnt|wohne|wohnen|arbeitet|arbeite"
                       r"|lautet|lauten|namens)\b", re.I)


def jetzt():
    """[TE] Millisekunden, damit die Reihenfolge im Verlauf eindeutig ist."""
    return datetime.now().isoformat(timespec="milliseconds")


def kurzzeit(zeitpunkt):
    return (zeitpunkt or "")[:19].replace("T", " ")


def neue_id():
    return uuid.uuid4().hex[:12]


def woerter(text):
    return re.findall(r"\w+", text.lower())


def schoen(feld):
    return feld.replace("_", " ")


def artikel_norm(artikel):
    return "eine" if artikel in ("eine", "einer") else "ein"


def bedingung_von(b):
    """[TE] ab 1.5: Bedingung einer Beziehung (Blaupause Regel 7) oder None."""
    return b["gilt_unter"] if "gilt_unter" in b.keys() and b["gilt_unter"] else None


def bedingung_norm(text):
    return re.sub(r"\s+", " ", text or "").strip() or None


def gleiche_bedingung(b, text):
    """[TE] ab 1.5: Gilt die Beziehung unter genau dieser Bedingung? (ohne Groß/klein)"""
    return (bedingung_von(b) or "").lower() == (text or "").lower()


def kennung_von(b):
    """[TE] ab 1.11: feste Kennung einer Beziehung (ältere Zeilen ohne Kennung: ihre id)."""
    return b["kennung"] if "kennung" in b.keys() and b["kennung"] else b["id"]


def tag(zeitpunkt):
    """[TE] ab 1.23: "2026-10-03T12:00:00" -> "03.10.2026"."""
    t = (zeitpunkt or "")[:10]
    return f"{t[8:10]}.{t[5:7]}.{t[0:4]}" if re.fullmatch(r"\d{4}-\d\d-\d\d", t) else t


def datum_lesen(text, ende=False):
    """[TE] ab 1.23: Datum aus "31.12.2026", "31.12.26", "31.12.", "2026-12-31", "Ende 2026" oder "2027"
    (ein Jahr allein: bei ende=True der 31.12., sonst der 1.1.). Liefert ein date oder None (nicht raten)."""
    from datetime import date
    t = re.sub(r"\s+", " ", (text or "").strip().lower()).rstrip(".").strip()
    try:
        m = re.fullmatch(r"(\d{1,2})\.\s?(\d{1,2})\.?\s?(\d{4}|\d{2})?", t)
        if m:
            jahr = int(m.group(3)) if m.group(3) else date.today().year
            return date(jahr + 2000 if jahr < 100 else jahr, int(m.group(2)), int(m.group(1)))
        m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
        if m:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        m = re.fullmatch(r"(ende\s+)?(\d{4})", t)
        if m:
            return date(int(m.group(2)), 12, 31) if (ende or m.group(1)) else date(int(m.group(2)), 1, 1)
    except ValueError:
        return None
    return None


def zahl_lesen(wort):
    """[TE] ab 1.24: "3", "drei", "einundzwanzig" -> Zahl (für das Diktat) oder None."""
    w = (wort or "").strip().strip(".:)").lower()
    if w.isdigit():
        return int(w) if len(w) <= 5 else None
    if w in ZAHLWOERTER:
        return ZAHLWOERTER[w]
    m = re.fullmatch(r"(ein|zwei|drei|vier|fünf|fuenf|sechs|sieben|acht|neun)und(\w+)", w)
    if m and ZAHLWOERTER.get(m.group(2), 0) >= 20 and ZAHLWOERTER[m.group(2)] % 10 == 0:
        return ZAHLWOERTER[m.group(2)] + (1 if m.group(1) == "ein" else ZAHLWOERTER[m.group(1)])
    return None


def pruef_entscheidung(text):
    """[TE] ab 1.24: Deine Entscheidung zur Prüfliste - "1 gut, 2 gut, 3 nicht gut", "1 bis 5 gut",
    "alle gut außer 3", auch mit Zahlwörtern ("eins gut, zwei nicht gut"). Liefert
    {"gut": {…}, "nicht": {…}, "alle": None | "gut" | "nicht", "ausser": {…}} - oder None: dann ist es
    kein Satz für die Prüfliste (ein anderes Wort, eine Frage, ein Urteil ohne Nummer)."""
    t = (text or "").strip().lower()
    if not t or len(t) > 300 or t.endswith("?"):
        return None
    t = re.sub(r"(?<=\d)\s*(?:-|–)\s*(?=\d)", " bis ", t)
    t = re.sub(r"\bnicht\s+(?:so\s+)?(?:gut|richtig|korrekt|okay|ok)\b|\b(?:passt|stimmt)\s+nicht\b", " nichtgut ", t)
    t = re.sub(r"\b(?:au(?:ß|ss)er|bis\s+auf|ohne)\b", " ausser ", t)
    teile = re.findall(r"[a-zäöüß]+|\d+", t)
    e = {"gut": set(), "nicht": set(), "alle": None, "ausser": set()}
    gruppe, alle, ausser, urteile, i = [], False, False, 0, 0
    while i < len(teile):
        w = teile[i]
        n = zahl_lesen(w)
        if n is not None:
            zahlen = [n]
            if i + 2 < len(teile) and teile[i + 1] == "bis" and zahl_lesen(teile[i + 2]) is not None:
                letzte = zahl_lesen(teile[i + 2])
                if letzte < n or letzte - n > 500:
                    return None
                zahlen, i = list(range(n, letzte + 1)), i + 2
            gruppe += zahlen
            if ausser:
                e["ausser"].update(zahlen)
        elif w == "alle":
            alle = True
        elif w == "ausser":
            if e["alle"] is None:
                return None
            ausser = True
        elif w in PRUEF_GUT or w in PRUEF_NICHT:
            urteil = "gut" if w in PRUEF_GUT else "nicht"
            if gruppe:
                e[urteil].update(gruppe)
                gruppe = []
            elif alle:
                e["alle"] = urteil
            else:
                return None
            alle, ausser, urteile = False, False, urteile + 1
        elif w not in PRUEF_FUELL:
            return None
        i += 1
    if not urteile or alle or (gruppe and not ausser):
        return None
    return e


# [TE] ab 1.25: Texte finden - gesprochene Daten, Füllwörter, Auswahl-Liste
MONATE = {"januar": 1, "jänner": 1, "jaenner": 1, "jan": 1, "februar": 2, "feb": 2, "märz": 3, "maerz": 3,
          "april": 4, "apr": 4, "mai": 5, "juni": 6, "jun": 6, "juli": 7, "jul": 7, "august": 8, "aug": 8,
          "september": 9, "sept": 9, "sep": 9, "oktober": 10, "okt": 10, "november": 11, "nov": 11,
          "dezember": 12, "dez": 12}
ORDNUNGSZAHLEN = {"erst": 1, "zweit": 2, "dritt": 3, "viert": 4, "fünft": 5, "fuenft": 5, "sechst": 6, "siebt": 7,
                  "siebent": 7, "acht": 8, "neunt": 9, "zehnt": 10, "elft": 11, "zwölft": 12, "zwoelft": 12}
TEXT_FUELL = {"vom", "von", "am", "um", "uhr", "zum", "zur", "im"}       # [TE] zählen beim Suchen nicht
TEXT_FUELL_VORNE = {"den", "dem", "der", "die", "das", "des", "text", "texte", "datei", "titel", "mein", "meinen",
                    "meine"}                                              # [TE] nur am Anfang ohne Bedeutung
TEXTWAHL_MAX = 30                     # [TE] so viele Texte zeige ich in der Auswahl nummeriert


def ordnungszahl_lesen(wort):
    """[TE] ab 1.25: „9.“, „neunten“, „zweiundzwanzigsten“, „die zweite“ -> 9, 9, 22, 2 - oder None."""
    w = re.sub(r"^(?:die|der|das|den|dem)\s+", "", (wort or "").strip().lower())
    if re.fullmatch(r"\d{1,2}\.?", w):
        return int(w.rstrip("."))
    m = re.fullmatch(r"([a-zäöüß]+?)(?:e|en|er|es|em)", w)
    if not m:
        return None
    stamm = m.group(1)
    if stamm in ORDNUNGSZAHLEN:
        return ORDNUNGSZAHLEN[stamm]
    if stamm.endswith("st"):                    # zwanzigst, einundzwanzigst, dreißigst
        return zahl_lesen(stamm[:-2])
    if stamm.endswith("t"):                     # dreizehnt … neunzehnt
        return zahl_lesen(stamm[:-1])
    return None


def falten(text):
    """[TE] ab 1.25: zum Vergleichen von Namen - klein, ä -> ae, ß -> ss, alle Trennzeichen -> Leerzeichen."""
    t = (text or "").lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def _zeit_gueltig(z):
    return ((z.get("t") is None or 1 <= z["t"] <= 31) and (z.get("m") is None or 1 <= z["m"] <= 12)
            and (z.get("h") is None or 0 <= z["h"] <= 23) and (z.get("mi") is None or 0 <= z["mi"] <= 59))


def text_zeit_aus(text):
    """[TE] ab 1.25: Datum und Uhrzeit aus einem gesagten Titel herausnehmen: „Notes vom 9. September“,
    „vom 9.9.“, „vom neunten September 2026“, „2026-09-09“, „um 22 Uhr“, „22:06“, „zweiundzwanzig Uhr“.
    Liefert (Rest des Titels, {"t", "m", "j", "h", "mi"} - nur was genannt ist)."""
    t, z = f" {text or ''} ", {}
    mon = "|".join(sorted(MONATE, key=len, reverse=True))
    wort = r"[a-zäöüß]+"

    def nimm(muster, werte):
        nonlocal t
        for m in re.finditer(muster, t, re.I):
            neu = {k: v for k, v in werte(m).items() if v is not None}
            if neu and _zeit_gueltig(neu) and not any(k in z for k in neu):
                z.update(neu)
                t = t[:m.start()] + " " + t[m.end():]
                return True
        return False

    def jahr(s):
        return None if not s else int(s) + (2000 if len(s) == 2 else 0)
    nimm(r"(?<!\d)(\d{1,2}):(\d{2})(?:\s*uhr)?(?!\d)", lambda m: {"h": int(m.group(1)), "mi": int(m.group(2))})
    nimm(r"(?<![\d.])(\d{1,2})\.(\d{2})\s*uhr\b", lambda m: {"h": int(m.group(1)), "mi": int(m.group(2))})
    nimm(rf"(?<![\w.])(\d{{1,2}}|{wort})\s+uhr\b(?:\s+(\d{{1,2}}|{wort})\b)?",
         lambda m: {"h": zahl_lesen(m.group(1)),
                    "mi": zahl_lesen(m.group(2)) if m.group(2) and zahl_lesen(m.group(2)) is not None else None})
    nimm(r"(?<!\d)(20\d\d)-(\d{1,2})-(\d{1,2})(?!\d)",
         lambda m: {"j": int(m.group(1)), "m": int(m.group(2)), "t": int(m.group(3))})
    nimm(r"(?<![\d.])(\d{1,2})\.\s?(\d{1,2})\.?(?:\s?(\d{4}|\d{2})(?![\d.]))?",
         lambda m: {"t": int(m.group(1)), "m": int(m.group(2)), "j": jahr(m.group(3))})
    nimm(rf"(?<![\w.])(\d{{1,2}})\.?\s*({mon})\b(?:\s+(\d{{4}}))?",
         lambda m: {"t": int(m.group(1)), "m": MONATE[m.group(2).lower()], "j": jahr(m.group(3))})
    nimm(rf"(?<![\w.])({wort})\s+({mon})\b(?:\s+(\d{{4}}))?",
         lambda m: {"t": ordnungszahl_lesen(m.group(1)), "m": MONATE[m.group(2).lower()], "j": jahr(m.group(3))}
         if ordnungszahl_lesen(m.group(1)) else {})
    nimm(rf"\b(?:im|vom|von|aus\s+dem)\s+({mon})\b(?:\s+(\d{{4}}))?",
         lambda m: {"m": MONATE[m.group(1).lower()], "j": jahr(m.group(2))})
    return re.sub(r"\s+", " ", t).strip(), z


def text_name_zerlegen(datei):
    """[TE] ab 1.25: Dateiname -> Titel, Datum und Uhrzeit, Kopie. Erkannt werden u. a.:
    Notes_260907_192623 (Handy: JJMMTT_HHMMSS) · 2026-09-07_06_Notizen · 23-02-2024_05-45-54 ·
    22.09.2026 · 20260922 · „(1)“ und „- Kopie (2)“ am Ende."""
    s = datei[:-4] if datei.lower().endswith(".txt") else datei
    d = {"kopie": None}
    m = re.search(r"\s*(?:-\s*Kopie\s*)?\((\d+)\)\s*$", s, re.I)
    if m:
        d["kopie"], s = int(m.group(1)), s[:m.start()]
    m = re.search(r"\s*-\s*Kopie\s*$", s, re.I)
    if m:
        d["kopie"], s = d["kopie"] or 1, s[:m.start()]
    muster = [
        (r"_(\d{2})(\d{2})(\d{2})_(\d{2})(\d{2})(\d{2})(?!\d)", ("yy", "m", "t", "h", "mi", None)),
        (r"(?<!\d)(\d{4})-(\d{2})-(\d{2})(?:[_ T](\d{2})[-:.](\d{2})(?:[-:.](\d{2}))?)?(?!\d)",
         ("j", "m", "t", "h", "mi", None)),
        (r"(?<!\d)(\d{2})-(\d{2})-(\d{4})(?:[_ ](\d{2})-(\d{2})(?:-(\d{2}))?)?(?!\d)", ("t", "m", "j", "h", "mi", None)),
        (r"(?<!\d)(\d{1,2})\.(\d{1,2})\.(\d{4}|\d{2})(?!\d)", ("t", "m", "j")),
        (r"(?<!\d)(20\d{2})(\d{2})(\d{2})(?:[_-]?(\d{2})(\d{2})(\d{2})?)?(?!\d)", ("j", "m", "t", "h", "mi", None)),
    ]
    for regel, namen in muster:
        m = re.search(regel, s)
        if not m:
            continue
        werte = {k: int(v) for k, v in zip(namen, m.groups()) if k and v is not None}
        if "yy" in werte:
            werte["j"] = 2000 + werte.pop("yy")
        elif "j" in werte and werte["j"] < 100:
            werte["j"] += 2000
        if _zeit_gueltig(werte):
            d.update(werte)
            s = s[:m.start()] + " " + s[m.end():]
            break
    titel = re.sub(r"\s+", " ", s.replace("_", " ")).strip(" -.,")
    d["titel"] = titel
    d["woerter"] = falten(titel).split()
    d["zahlen"] = {int(x) for x in re.findall(r"\d+", titel)} | {d[k] for k in ("t", "m", "j", "h", "mi") if k in d} \
        | ({d["j"] % 100} if "j" in d else set()) | ({d["kopie"]} if d["kopie"] else set())
    return d


def text_anzeige(datei):
    """[TE] ab 1.25: „Notes_260907_192623 (1).txt“ -> „Notes · 07.09.2026 19:26 (Kopie)“."""
    d = text_name_zerlegen(datei)
    teile = [d["titel"]] if d["titel"] else []
    if "t" in d:
        datum = f"{d['t']:02d}.{d['m']:02d}." + (str(d["j"]) if "j" in d else "")
        if "h" in d:
            datum += f" {d['h']:02d}:{d.get('mi', 0):02d}"
        teile.append(datum)
    s = " · ".join(teile) or (datei[:-4] if datei.lower().endswith(".txt") else datei)
    if d["kopie"]:
        s += " (Kopie)" if d["kopie"] == 1 else f" (Kopie {d['kopie']})"
    return s


def _wort_passt(q, w, schwelle=0.8):
    """[TE] ab 1.25: 3 = gleich, 2 = Anfang (ab 3 Buchstaben), 1 = fast gleich (kleiner Hörfehler), 0 = nein."""
    if q == w:
        return 3
    if len(q) >= 3 and w.startswith(q):
        return 2
    if len(q) >= 4 and len(w) >= 4 and difflib.SequenceMatcher(None, q, w).ratio() >= schwelle:
        return 1
    return 0


def _woerter_wertung(q, woerter, schwelle=0.8):
    """[TE] ab 1.25: Passt jedes gesagte Wort (oder zwei zusammen: „gro teck“ -> groteck) zu einem Wort des
    Namens? Liefert die Punkte - oder None, wenn ein Wort nirgends passt."""
    beste = [None] * (len(q) + 1)
    beste[len(q)] = 0
    for i in range(len(q) - 1, -1, -1):
        moeglich = []
        p = max((_wort_passt(q[i], w, schwelle) for w in woerter), default=0)
        if p and beste[i + 1] is not None:
            moeglich.append(p + beste[i + 1])
        if i + 1 < len(q):
            p = max((_wort_passt(q[i] + q[i + 1], w, schwelle) for w in woerter), default=0)
            if p and beste[i + 2] is not None:
                moeglich.append(p + beste[i + 2])
        beste[i] = max(moeglich) if moeglich else None
    return beste[0]


def text_suchen(anfrage, namen, locker=False):
    """[TE] ab 1.25: Texte zu einem gesagten Titel - Datum/Uhrzeit, Unterstriche, Bindestriche, Kopien und kleine
    Hörfehler stören nicht. Jedes gesagte Wort muss im Namen vorkommen (auch als Anfang oder fast gleich),
    jede Zahl und jedes Datum muss passen. Stimmt der Titel genau, nehme ich nur die genauen.
    locker = ähnlicher Klang reicht (für „meinst du …?“). Liefert die Dateinamen, beste zuerst ([] = keiner)."""
    rest, zeit = text_zeit_aus(anfrage)
    q = [w for w in falten(rest).split() if w not in TEXT_FUELL]
    while q and q[0] in TEXT_FUELL_VORNE:
        q = q[1:]
    zahlen = {int(w) for w in q if w.isdigit()}
    q = [w for w in q if not w.isdigit()]
    if not q and not zahlen and not zeit:
        return []
    gewertet = []
    for f in namen:
        d = text_name_zerlegen(f)
        if any(d.get(k) != v for k, v in zeit.items()) or not zahlen <= d["zahlen"]:
            continue
        punkte = _woerter_wertung(q, d["woerter"], 0.6 if locker else 0.8)
        if punkte is None:
            continue
        genau = bool(q) and " ".join(q) == " ".join(w for w in d["woerter"] if not w.isdigit())
        stempel = tuple(d.get(k, 0) for k in ("j", "m", "t", "h", "mi"))
        gewertet.append((genau, punkte, stempel, f))
    if any(g[0] for g in gewertet):
        gewertet = [g for g in gewertet if g[0]]
    gewertet.sort(key=lambda g: (-g[1], tuple(-x for x in g[2]), g[3]))
    return [g[3] for g in gewertet]


# [TE] ab 1.26: mehrere Sätze der Erklär-Liste auf einmal weglassen, Liste leeren
SAETZE_WEG = re.compile(r"^(?:den\s+|die\s+)?(?:satz|s(?:ä|ae)tze)\s+(?P<liste>\S.*?)\s+(?:weglassen|streichen|"
                        r"(?:ü|ue)berspringen|ignorieren|weg)\s*[.!]?$", re.I)
ALLE_SAETZE_WEG = re.compile(r"^alle\s+s(?:ä|ae)tze\s+(?:weglassen|streichen|weg)\s*[.!]?$", re.I)
ERKLAERLISTE_LEEREN = re.compile(r"^(?:die\s+)?erkl(?:ä|ae)r(?:ungs)?\s*-?\s*liste\s+(?:leeren|leer\s+machen|"
                                 r"l(?:ö|oe)schen)\s*[.!]?$|^leere\s+(?:die\s+)?erkl(?:ä|ae)r(?:ungs)?\s*-?\s*liste"
                                 r"\s*[.!]?$", re.I)


def nummern_lesen(text):
    """[TE] ab 1.26: „10 bis 19“, „3, 5 und 7“, „drei bis fünf“ -> {…} - oder None (kein reiner Nummern-Text)."""
    t = re.sub(r"(?<=\d)\s*(?:-|–)\s*(?=\d)", " bis ", (text or "").lower())
    teile = re.findall(r"[a-zäöüß]+|\d+", t)
    zahlen, i = set(), 0
    while i < len(teile):
        n = zahl_lesen(teile[i])
        if n is not None:
            if i + 2 < len(teile) and teile[i + 1] == "bis" and zahl_lesen(teile[i + 2]) is not None:
                m = zahl_lesen(teile[i + 2])
                if m < n or m - n > 500:
                    return None
                zahlen.update(range(n, m + 1))
                i += 3
                continue
            zahlen.add(n)
        elif teile[i] not in ("und", "sowie", "nummer", "nr", "satz", "saetze", "sätze"):
            return None
        i += 1
    return zahlen or None


TESTFASSUNG = (not getattr(sys, "frozen", False)) and "-test" in os.path.basename(__file__).lower()
#   [TE] ab 1.29: „Luna-1.29-TEST.py“ = Testfassung (Kopie von Speicher und Einstellungen, nichts installiert)


def programmordner():
    """[TE] Ordner der laufenden Programmdatei. Bei der EXE ist das der Ordner
    der EXE, nicht der Temp-Ordner, in den PyInstaller sich entpackt."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


# =============================================================================
#  SPEICHER  (Beziehungsnetz = Bestand)
# =============================================================================
SCHEMA = """
CREATE TABLE IF NOT EXISTS eintrag(
    fassung        TEXT PRIMARY KEY,  -- [TE] Kennung genau dieser Fassung
    id             TEXT NOT NULL,     -- stabil, bleibt für immer gleich
    bezeichnung    TEXT NOT NULL,     -- darf sich ändern (Blaupause)
    inhalt         TEXT NOT NULL,     -- [TE] Felder als JSON
    typ            TEXT,
    status         TEXT,
    quelle         TEXT,
    zeitpunkt      TEXT,
    gilt_unter     TEXT,              -- noch ungenutzt
    entstanden_aus TEXT NOT NULL,     -- [TE] Liste von Fassungs-Kennungen (JSON)
    vorher         TEXT               -- [TE] ab Version 3: Zustand, bevor sie veraltet wurde
);
CREATE TABLE IF NOT EXISTS beziehung(
    id             TEXT PRIMARY KEY,  -- [TE] technische Kennung
    von            TEXT NOT NULL,     -- stabile id eines Eintrags
    typ            TEXT NOT NULL,     -- Beziehungswort, z. B. "frau" oder "gehört_zu"
    nach           TEXT NOT NULL,     -- stabile id eines Eintrags
    status         TEXT NOT NULL,     -- Entscheidung 1
    quelle         TEXT,              -- Entscheidung 1
    zeitpunkt      TEXT,              -- Entscheidung 1
    entstanden_aus TEXT NOT NULL,     -- Entscheidung 1: Liste von Beziehungs-Kennungen (JSON)
    vorher         TEXT,              -- [TE] ab Version 3: Zustand, bevor sie veraltet wurde
    gilt_unter     TEXT               -- [TE] ab Luna 1.5: Bedingung (Blaupause Regel 7), sonst leer
);
CREATE TABLE IF NOT EXISTS beleg(     -- Evidenz (Gesamtplan Punkt 7-9), ab Version 3
    id             TEXT PRIMARY KEY,
    original       TEXT NOT NULL,     -- dein Originalsatz, bleibt unverändert
    quelle         TEXT,
    zeitpunkt      TEXT,
    status         TEXT NOT NULL      -- gültig / verworfen
);
CREATE TABLE IF NOT EXISTS wirkung(   -- was ein Beleg bewirkt (getrennt vom Zustand)
    beleg          TEXT NOT NULL,     -- id des Belegs
    ziel           TEXT NOT NULL,     -- id einer Beziehung oder stabile id eines Eintrags
    art            TEXT NOT NULL      -- ergänzt / bestätigt / präzisiert / widerspricht / macht veraltet
);
CREATE INDEX IF NOT EXISTS wirkung_ziel ON wirkung(ziel);
"""


class Schutzregel(Exception):
    """"vermutet" würde etwas "bestätigt" ungültig machen - das ist verboten."""


class Speicher:
    """[TE] Technik: eine SQLite-Datei (gehört zu Python, kein Zusatzprogramm).
    Jede Fassung eines Eintrags ist eine eigene Zeile; die stabile id bleibt
    über alle Fassungen gleich. Beziehungen verbinden stabile ids."""

    def __init__(self, pfad):
        self.db = sqlite3.connect(pfad, check_same_thread=False)  # [TE] Arbeit im Hintergrund
        self.db.row_factory = sqlite3.Row
        self.db.executescript(SCHEMA)               # Version 2 bekommt hier nur die neuen Tabellen
        for tabelle in ("eintrag", "beziehung"):    # ... und die Spalte "vorher"
            spalten = [z[1] for z in self.db.execute(f"PRAGMA table_info({tabelle})")]
            if "vorher" not in spalten:
                self.db.execute(f"ALTER TABLE {tabelle} ADD COLUMN vorher TEXT")
        # [TE] ab Luna 1.5: Bedingung an der Beziehung. Ältere Fassungen öffnen den
        #      Speicher weiter (sie lesen die Spalte nur nicht).
        if "gilt_unter" not in [z[1] for z in self.db.execute("PRAGMA table_info(beziehung)")]:
            self.db.execute("ALTER TABLE beziehung ADD COLUMN gilt_unter TEXT")
        # [TE] ab Luna 1.11: feste Kennung jeder Beziehung (Plan E). Ältere Fassungen
        #      öffnen den Speicher weiter; fehlende Kennungen werden hier ergänzt.
        if "kennung" not in [z[1] for z in self.db.execute("PRAGMA table_info(beziehung)")]:
            self.db.execute("ALTER TABLE beziehung ADD COLUMN kennung TEXT")
        self.db.execute("CREATE INDEX IF NOT EXISTS beziehung_kennung ON beziehung(kennung)")
        self._kennungen_ergaenzen()
        if self.db.execute("PRAGMA user_version").fetchone()[0] != SCHEMA_VERSION:
            self.db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
        if self.inhaber() is None:
            self.neu(INHABER_PLATZHALTER, INHABER_TYP, {}, BESTAETIGT, QUELLE_SYSTEM)
        self.festschreiben()

    @staticmethod
    def pruefe_datei(pfad):
        """[TE] "passt" = Luna-Speicher (Version 2 oder 3), "neu" = leer,
        "alt" = fremde Datenbank (z. B. anderer Stand), "beschädigt" = lässt
        sich nicht lesen. Geöffnet wird zum Lesen und Schreiben, damit SQLite
        nach einem Absturz sein Journal zurückspielen kann; geändert wird nichts."""
        if os.path.getsize(pfad) == 0:
            return "beschädigt" if neueste_schattenkopie(pfad) else "neu"
        try:
            db = sqlite3.connect(pfad)
            try:
                version = db.execute("PRAGMA user_version").fetchone()[0]
                tabellen = db.execute("SELECT COUNT(*) FROM sqlite_master").fetchone()[0]
                gesund = db.execute("PRAGMA quick_check").fetchone()[0] == "ok"
            finally:
                db.close()
        except sqlite3.Error:
            return "beschädigt"
        if not gesund:
            return "beschädigt"
        if version in SCHEMA_LESBAR:
            return "passt"
        return "neu" if tabellen == 0 else "alt"

    # ---------------------------- lesen ----------------------------
    def aktuelle(self, ohne=(), nur=None):
        zeilen = self.db.execute(
            "SELECT * FROM eintrag WHERE status != ? ORDER BY rowid", (VERALTET,)).fetchall()
        return [e for e in zeilen if e["typ"] not in ohne and (nur is None or e["typ"] == nur)]

    def aktuell(self, eid):
        return self.db.execute(
            "SELECT * FROM eintrag WHERE id = ? AND status != ? ORDER BY rowid DESC LIMIT 1",
            (eid, VERALTET)).fetchone()

    def inhaber(self):
        return self.db.execute(
            "SELECT * FROM eintrag WHERE typ = ? AND status != ? ORDER BY rowid DESC LIMIT 1",
            (INHABER_TYP, VERALTET)).fetchone()

    def fassungen(self, eid):
        """Alle Fassungen eines Eintrags, älteste zuerst."""
        return self.db.execute(
            "SELECT * FROM eintrag WHERE id = ? ORDER BY rowid", (eid,)).fetchall()

    def wort(self, w):
        """Knoten eines gelernten Beziehungsworts (Wörter sind klein gespeichert)."""
        return self.db.execute(
            "SELECT * FROM eintrag WHERE typ = ? AND bezeichnung = ? AND status != ?"
            " ORDER BY rowid DESC LIMIT 1", (WORT_TYP, w.lower(), VERALTET)).fetchone()

    def beziehung(self, bid):
        return self.db.execute("SELECT * FROM beziehung WHERE id = ?", (bid,)).fetchone()

    def beziehung_aktuell(self, kennung):
        """[TE] ab 1.11: neuester Stand der Beziehung mit dieser festen Kennung."""
        return self.db.execute("SELECT * FROM beziehung WHERE kennung = ? ORDER BY rowid DESC LIMIT 1",
                               (kennung,)).fetchone()

    def _kennungen_ergaenzen(self):
        """[TE] ab 1.11: feste Kennung nachtragen. Ein neuer Zustand derselben Beziehung
        (gleiches von, typ, nach) behält die Kennung seines Vorgängers, sonst ist die
        Kennung die eigene id. Geändert wird nur die neue Spalte."""
        for b in self.db.execute("SELECT * FROM beziehung WHERE kennung IS NULL ORDER BY rowid").fetchall():
            kennung = b["id"]
            for h in json.loads(b["entstanden_aus"] or "[]"):
                v = self.beziehung(h)
                if v is not None and v["kennung"] and (v["von"], v["typ"], v["nach"]) == (b["von"], b["typ"], b["nach"]):
                    kennung = v["kennung"]
                    break
            self.db.execute("UPDATE beziehung SET kennung = ? WHERE id = ?", (kennung, b["id"]))

    def uebergabe(self, pid):
        """[TE] ab 1.11: die Übergabestelle (Dennis, 01.10.2026) - in jeder Box gleich,
        ohne Speicherort: Kennung, Art, Inhalt, Zustand, Herkunft, Zeit, Bedingung."""
        e = self.aktuell(pid)
        if e is not None:
            erste = self.fassungen(e["id"])[0]
            inhalt = dict(json.loads(e["inhalt"]), bezeichnung=e["bezeichnung"])
            return {"kennung": e["id"], "art": "Eintrag", "inhalt": inhalt, "zustand": e["status"],
                    "herkunft": e["quelle"], "zeit": erste["zeitpunkt"], "stand": e["zeitpunkt"],
                    "bedingung": e["gilt_unter"]}
        b = self.beziehung_aktuell(pid)
        if b is None:
            alt = self.beziehung(pid)
            b = self.beziehung_aktuell(kennung_von(alt)) if alt is not None else None
        if b is None:
            return None
        erste = self.db.execute("SELECT zeitpunkt FROM beziehung WHERE kennung = ? ORDER BY rowid LIMIT 1",
                                (kennung_von(b),)).fetchone()
        return {"kennung": kennung_von(b), "art": "Beziehung",
                "inhalt": {"von": b["von"], "bezug": b["typ"], "nach": b["nach"]}, "zustand": b["status"],
                "herkunft": b["quelle"], "zeit": erste[0] if erste else b["zeitpunkt"], "stand": b["zeitpunkt"],
                "bedingung": bedingung_von(b)}

    def beziehungen(self, von=None, nach=None, typen=None, alle=False):
        """Beziehungen nach von/nach/typ. alle=True: auch veraltete und widerlegte."""
        sql, werte = "SELECT * FROM beziehung WHERE 1 = 1", []
        if von is not None:
            sql, werte = sql + " AND von = ?", werte + [von]
        if nach is not None:
            sql, werte = sql + " AND nach = ?", werte + [nach]
        if typen is not None:
            typen = list(typen)
            if not typen:
                return []
            sql += f" AND typ IN ({','.join('?' * len(typen))})"
            werte += typen
        if not alle:
            sql, werte = sql + " AND status NOT IN (?, ?)", werte + list(GILT_NICHT)
        return self.db.execute(sql + " ORDER BY rowid", werte).fetchall()

    def anzahl_typ(self, typ):
        return self.db.execute(
            "SELECT COUNT(DISTINCT id) FROM eintrag WHERE typ = ?", (typ,)).fetchone()[0]

    # --------------------- schreiben (nur über die TÜR) ---------------------
    def neu(self, bezeichnung, typ, inhalt, status, quelle, entstanden_aus=None, eid=None):
        eid = eid or neue_id()
        self.db.execute(
            "INSERT INTO eintrag (fassung, id, bezeichnung, inhalt, typ, status, quelle,"
            " zeitpunkt, gilt_unter, entstanden_aus) VALUES (?,?,?,?,?,?,?,?,?,?)",
            (neue_id(), eid, bezeichnung, json.dumps(inhalt, ensure_ascii=False), typ,
             status, quelle, jetzt(), None, json.dumps(entstanden_aus or [])))
        return eid

    def neue_fassung(self, alt, bezeichnung, inhalt, status, quelle):
        """Nichts überschreiben: die alte Fassung bleibt vollständig erhalten
        und bekommt nur den Status "veraltet". Die neue Fassung behält die
        stabile id und verweist per entstanden_aus auf die alte."""
        if status == VERMUTET and alt["status"] == BESTAETIGT:
            raise Schutzregel("„vermutet“ darf „bestätigt“ nicht ungültig machen.")
        self.db.execute("UPDATE eintrag SET vorher = status, status = ? WHERE fassung = ?",
                        (VERALTET, alt["fassung"]))
        self.neu(bezeichnung, alt["typ"], inhalt, status, quelle,
                 entstanden_aus=[alt["fassung"]], eid=alt["id"])

    def neue_beziehung(self, von, typ, nach, status, quelle, entstanden_aus=None, gilt_unter=None, kennung=None):
        """[TE] ab 1.11: kennung = feste Kennung (bei einem neuen Zustand die des Vorgängers)."""
        bid = neue_id()
        self.db.execute(
            "INSERT INTO beziehung (id, von, typ, nach, status, quelle, zeitpunkt, entstanden_aus, gilt_unter, kennung)"
            " VALUES (?,?,?,?,?,?,?,?,?,?)",
            (bid, von, typ, nach, status, quelle, jetzt(), json.dumps(entstanden_aus or []), gilt_unter or None,
             kennung or bid))
        return bid

    def ersetze_beziehungen(self, alte, neue, status, quelle, gilt_unter=None):
        """Entscheidung 3 "ersetzen": die alten Beziehungen bleiben erhalten
        (Status "veraltet"), die neuen verweisen per entstanden_aus darauf.
        Schutzregel: "vermutet" macht nichts "bestätigt" ungültig - dann
        kommt das Neue nur dazu und das Bestätigte gilt weiter."""
        if status == VERMUTET:
            alte = [b for b in alte if b["status"] != BESTAETIGT]
        for b in alte:
            self.db.execute("UPDATE beziehung SET vorher = status, status = ? WHERE id = ?", (VERALTET, b["id"]))
        herkunft = [b["id"] for b in alte]
        return [self.neue_beziehung(v, t, n, status, quelle, herkunft, gilt_unter) for v, t, n in neue]

    def neuer_zustand(self, b, status, quelle):
        """Zustand einer Beziehung ändern, ohne zu überschreiben: die alte
        Beziehung bleibt ("veraltet"), die neue verweist per entstanden_aus
        darauf. Schutzregel: aus "bestätigt" wird nie "vermutet"."""
        if status == VERMUTET and b["status"] == BESTAETIGT:
            raise Schutzregel("„vermutet“ darf „bestätigt“ nicht ungültig machen.")
        self.db.execute("UPDATE beziehung SET vorher = status, status = ? WHERE id = ?", (VERALTET, b["id"]))
        return self.neue_beziehung(b["von"], b["typ"], b["nach"], status, quelle, [b["id"]],
                                   bedingung_von(b), kennung=kennung_von(b))

    def veralten(self, b):
        """"Stimmt nicht mehr": die Beziehung bleibt erhalten, gilt aber nicht mehr."""
        self.db.execute("UPDATE beziehung SET vorher = status, status = ? WHERE id = ?", (VERALTET, b["id"]))

    def nach_status(self, status):
        return self.db.execute("SELECT * FROM beziehung WHERE status = ? ORDER BY rowid", (status,)).fetchall()

    def gleiche_kette(self, bid):
        """[TE] Die Beziehung und ihre Vorgänger mit gleichem Inhalt (nur der
        Zustand hat sich geändert) - deren Belege gehören zusammen."""
        kette, b = [], self.beziehung(bid)
        while b is not None and b["id"] not in kette:
            kette.append(b["id"])
            vorher = [self.beziehung(h) for h in json.loads(b["entstanden_aus"])]
            vorher = [v for v in vorher if v is not None and (v["von"], v["typ"], v["nach"])
                      == (b["von"], b["typ"], b["nach"])]
            b = vorher[0] if vorher else None
        return kette

    # ------------------------------ Belege (Evidenz) ------------------------------
    def neuer_beleg(self, original, quelle, wirkungen):
        """Dein Originalsatz und was er bewirkt hat: wirkungen = [(ziel_id, art)]."""
        bid = neue_id()
        self.db.execute("INSERT INTO beleg (id, original, quelle, zeitpunkt, status) VALUES (?,?,?,?,?)",
                        (bid, original, quelle, jetzt(), BELEG_GUELTIG))
        self.db.executemany("INSERT INTO wirkung (beleg, ziel, art) VALUES (?,?,?)",
                            [(bid, ziel, art) for ziel, art in wirkungen])
        return bid

    def belege_verwerfen(self, ziele):
        """Gesamtplan Punkt 9: Belege, die nur diese (widerlegte) Angabe stützten,
        gelten als "verworfen" - sie bleiben erhalten."""
        ziele = list(ziele)
        if not ziele:
            return
        platz = ",".join("?" * len(ziele))
        self.db.execute(f"UPDATE beleg SET status = ? WHERE id IN (SELECT beleg FROM wirkung WHERE ziel IN ({platz}))"
                        f" AND id NOT IN (SELECT beleg FROM wirkung WHERE ziel NOT IN ({platz}))",
                        [BELEG_VERWORFEN] + ziele + ziele)

    def belege(self, ziele):
        """Belege zu Beziehungen oder Einträgen (ids) mit ihrer Wirkung, älteste zuerst."""
        ziele = list(dict.fromkeys(ziele))
        if not ziele:
            return []
        return self.db.execute(
            "SELECT beleg.id AS id, beleg.original AS original, beleg.quelle AS quelle,"
            " beleg.zeitpunkt AS zeitpunkt, beleg.status AS status, wirkung.ziel AS ziel,"
            " wirkung.art AS art FROM wirkung JOIN beleg ON beleg.id = wirkung.beleg"
            f" WHERE wirkung.ziel IN ({','.join('?' * len(ziele))})"
            " ORDER BY beleg.zeitpunkt, beleg.rowid", ziele).fetchall()

    def zaehle(self):
        """Für die Übersicht: Bezugspunkte, Beziehungen, heute neu, Vermutungen, Aufträge."""
        heute = datetime.now().date().isoformat()
        eins = lambda sql, *w: self.db.execute(sql, w).fetchone()[0]  # noqa: E731
        meta = ",".join("?" * len(META))        # [TE] ab 1.10: META hat seit 1.7 drei Wörter
        return {
            "bezugspunkte": eins("SELECT COUNT(DISTINCT id) FROM eintrag WHERE status != ? AND typ"
                                 " NOT IN (?, ?, ?, ?)", VERALTET, WORT_TYP, AUFTRAG_TYP, ZIEL_TYP, ZUSAMMEN_TYP),
            "beziehungen": eins("SELECT COUNT(*) FROM beziehung WHERE status NOT IN (?, ?)"
                                f" AND typ NOT IN ({meta})", *GILT_NICHT, *META),
            "heute": eins("SELECT COUNT(*) FROM beziehung WHERE zeitpunkt >= ? AND status NOT IN (?, ?)"
                          f" AND typ NOT IN ({meta})", heute, *GILT_NICHT, *META),
            "vermutungen": eins("SELECT COUNT(*) FROM beziehung WHERE status = ?", VERMUTET),
            "auftraege": eins("SELECT COUNT(DISTINCT id) FROM eintrag WHERE typ = ?", AUFTRAG_TYP),
        }

    def festschreiben(self):
        self.db.commit()

    def verwerfen(self):
        self.db.rollback()

    def schliessen(self):
        self.db.close()


def _schattenkopien(ordner):
    if not os.path.isdir(ordner):
        return []
    return sorted(f for f in os.listdir(ordner) if re.fullmatch(r"luna-[\d_-]+\.db", f))


def schattenkopie(pfad, anzahl=SCHATTENKOPIEN):
    """Gesamtplan Punkt 8: technische Sicherung ("Schattenkopie") des Speichers
    beim Start - nur wenn sich seit der letzten etwas geändert hat. Sie liegt
    im Ordner 'Schattenkopien' neben luna.db; die ältesten über 'anzahl' fallen
    weg. [TE] Geschrieben wird erst unter einem vorläufigen Namen; klappt es
    nicht, bleibt keine halbe Kopie liegen. Liefert den Zeitpunkt der neuesten
    Schattenkopie (oder None)."""
    if not os.path.exists(pfad) or os.path.getsize(pfad) == 0:
        return None
    ordner = os.path.join(os.path.dirname(os.path.abspath(pfad)), ORDNER_SCHATTEN)
    os.makedirs(ordner, exist_ok=True)
    merkdatei = os.path.join(ordner, "letzte.json")
    stand = [os.path.getsize(pfad), int(os.path.getmtime(pfad))]
    try:
        with open(merkdatei, encoding="utf-8") as f:
            letzte = json.load(f)
    except Exception:
        letzte = {}
    if letzte.get("stand") == stand and letzte.get("datei") in _schattenkopien(ordner):
        return letzte.get("zeitpunkt")
    name = f"luna-{datetime.now():%Y-%m-%d_%H%M%S}.db"
    ziel = os.path.join(ordner, name)
    vorlaeufig = ziel + ".neu"
    quelle = sqlite3.connect(pfad)
    try:
        kopie = sqlite3.connect(vorlaeufig)
        try:
            quelle.backup(kopie)                             # [TE] sicherer Weg, auch bei offener Datei
        finally:
            kopie.close()
        os.replace(vorlaeufig, ziel)
    except Exception:
        try:
            os.remove(vorlaeufig)
        except OSError:
            pass
        raise
    finally:
        quelle.close()
    zeitpunkt = jetzt()
    with open(merkdatei, "w", encoding="utf-8") as f:
        json.dump({"stand": stand, "zeitpunkt": zeitpunkt, "datei": name}, f)
    for alt in _schattenkopien(ordner)[:-anzahl]:
        try:
            os.remove(os.path.join(ordner, alt))
        except OSError:
            pass
    return zeitpunkt


def neueste_schattenkopie(pfad):
    """Die neueste Schattenkopie, die sich einwandfrei lesen lässt (oder None)."""
    ordner = os.path.join(os.path.dirname(os.path.abspath(pfad)), ORDNER_SCHATTEN)
    for name in reversed(_schattenkopien(ordner)):
        kopie = os.path.join(ordner, name)
        try:
            if os.path.getsize(kopie) == 0:
                continue
            db = sqlite3.connect(Path(kopie).resolve().as_uri() + "?mode=ro", uri=True)
            try:
                if db.execute("PRAGMA quick_check").fetchone()[0] == "ok":
                    return kopie
            finally:
                db.close()
        except (sqlite3.Error, OSError):
            continue
    return None


def wiederherstellen(pfad, kopie):
    """Beschädigten Speicher beiseitelegen (nicht löschen) und die
    Schattenkopie zurückholen. Liefert den Namen der beiseitegelegten Datei."""
    beiseite = os.path.splitext(pfad)[0] + f"-beschaedigt-{datetime.now():%Y-%m-%d_%H%M%S}.db"
    os.replace(pfad, beiseite)
    shutil.copy2(kopie, pfad)
    return beiseite


# =============================================================================
#  ABRUF  (ein Weg für alle Fragen; liest nur)
# =============================================================================
class Abruf:
    """Frage/Ziel -> Bezugspunkt finden -> passende Beziehung -> verbundenen
    Knoten holen. Jede Frage ist nur ein anderer Eingang in diese Schritte.
    Beziehungen werden in beide Richtungen gelesen, ohne Kopien (Entscheidung 4)."""

    def __init__(self, speicher):
        self.s = speicher

    # -------------------------- Beziehungswörter --------------------------
    def bekannt(self, w):
        return w.lower() in EINGEBAUT or self.s.wort(w) is not None

    def kanonisch(self, w):
        """Grundwort: "ehefrau" -> "frau", wenn du das so bestätigt hast."""
        w = w.lower()
        knoten = None if w in EINGEBAUT else self.s.wort(w)
        if knoten is None:
            return w
        for b in self.s.beziehungen(von=knoten["id"], typen=[GLEICH_WIE]):
            ziel = self.s.aktuell(b["nach"])
            if ziel is not None:
                return ziel["bezeichnung"]
        return w

    def gruppe(self, w):
        """Das Grundwort und alle Wörter, die dasselbe bedeuten."""
        grund = self.kanonisch(w)
        gruppe = {grund}
        knoten = None if grund in EINGEBAUT else self.s.wort(grund)
        if knoten is not None:
            for b in self.s.beziehungen(nach=knoten["id"], typen=[GLEICH_WIE]):
                e = self.s.aktuell(b["von"])
                if e is not None:
                    gruppe.add(e["bezeichnung"])
        return gruppe

    def rueckwoerter(self, w):
        """Gelernte Gegenrichtung(en), z. B. Frau <-> Mann."""
        ergebnis = set()
        for g in self.gruppe(w):
            knoten = None if g in EINGEBAUT else self.s.wort(g)
            if knoten is None:
                continue
            for b in self.s.beziehungen(von=knoten["id"], typen=[RUECKRICHTUNG]):
                e = self.s.aktuell(b["nach"])
                if e is not None:
                    ergebnis.add(self.kanonisch(e["bezeichnung"]))
            for b in self.s.beziehungen(nach=knoten["id"], typen=[RUECKRICHTUNG]):
                e = self.s.aktuell(b["von"])
                if e is not None:
                    ergebnis.add(self.kanonisch(e["bezeichnung"]))
        return ergebnis

    def ist_namenswort(self, w):
        """[TE] Wörter auf "-name" (Spitzname, Vorname ...) sind Namen: ihr Wert
        zeigt beim Suchen auf den, der so heißt."""
        w = self.kanonisch(w)
        return w != NAME_WORT and w.endswith("name") and w not in EINGEBAUT

    def aehnliche(self, w):
        """[TE] Entscheidung 2: ähnliche bekannte Grundwörter über Wortteile,
        z. B. "Ehefrau" enthält "Frau". Nur dann fragt die TÜR nach."""
        w = w.lower()
        if len(w) < 3 or w in FESTE_WOERTER:
            return []
        ergebnis = []
        for k in self.s.aktuelle(nur=WORT_TYP):
            kw = k["bezeichnung"]
            if kw == w or len(kw) < 3 or self.kanonisch(kw) != kw or kw in FESTE_WOERTER:
                continue
            if kw in w or w in kw:
                ergebnis.append(kw)
        return ergebnis

    @staticmethod
    def anzeige_wort(w):
        return EINGEBAUT.get(w) or ANZEIGE_NEU.get(w) or (w[:1].upper() + w[1:])

    # -------------------------- Bezugspunkt finden --------------------------
    def finde(self, text):
        """Erst genaue Bezeichnung, sonst ganze Wörter daraus ("Dennis" findet
        "Dennis Christian Grosser"). Ein Name (z. B. Spitzname) zeigt auf den,
        der so heißt. Liefert alle Treffer - ob einer eindeutig ist, prüft die TÜR."""
        t = re.sub(r"\s+", " ", text.strip().strip("\"'„“”‚‘")).strip()
        tl = t.lower()
        if not tl:
            return []
        if tl in ICH_WOERTER:
            return [self.s.inhaber()]
        m = re.fullmatch(rf"({MEIN}) (\w+)", tl)
        if m:                                   # [TE] "meine Frau" = wer bei dir "Frau" ist
            if not self.bekannt(m.group(2)):
                return []
            return [e for e, b in self.folge(self.s.inhaber()["id"], m.group(2))]
        kandidaten = [e for e in self.s.aktuelle(ohne=(WORT_TYP,))
                      if not (e["typ"] == INHABER_TYP and e["bezeichnung"] == INHABER_PLATZHALTER)]
        treffer = [e for e in kandidaten if e["bezeichnung"].lower() == tl]
        if not treffer:
            gesucht = set(woerter(tl))
            treffer = [e for e in kandidaten
                       if gesucht and gesucht <= set(woerter(e["bezeichnung"]))]
        if not treffer:
            m = re.fullmatch(rf"(?:{ARTIKEL}\s+)?(\w+) von (.+)", t, re.I)
            if m and self.bekannt(m.group(1)):  # [TE] "die Nachbarin von Tim"
                wer = self.finde(m.group(2))
                if len(wer) == 1:
                    return [e for e, b in self.folge(wer[0]["id"], m.group(1))]
            ohne = re.sub(rf"^(?:{ARTIKEL}|{EIN})\s+", "", tl)     # "der Vogel" -> "Vogel"
            return self.finde(ohne) if ohne != tl else []
        ergebnis, gesehen = [], set()
        for e in treffer:
            liste = [e]
            if e["typ"] == NAME_TYP:
                traeger = [self.s.aktuell(b["von"]) for b in self.s.beziehungen(nach=e["id"])
                           if self.ist_namenswort(b["typ"])]
                liste = [x for x in traeger if x is not None] or [e]
            for x in liste:
                if x["id"] not in gesehen:
                    gesehen.add(x["id"])
                    ergebnis.append(x)
        return ergebnis

    # ---------------------- Beziehungen und Nachbarn ----------------------
    def nachbarn(self, eid, alle=False):
        """Alle Beziehungen eines Knotens in beiden Richtungen (ohne Kopien).
        Liefert Einträge {wort, richtung ("vor"/"rueck"), anderer, b}."""
        ergebnis = []
        for b in self.s.beziehungen(von=eid, alle=alle):
            if b["typ"] not in META:
                ergebnis.append({"wort": b["typ"], "richtung": "vor", "anderer": b["nach"], "b": b})
        for b in self.s.beziehungen(nach=eid, alle=alle):
            if b["typ"] not in META and b["von"] != eid:
                ergebnis.append({"wort": b["typ"], "richtung": "rueck", "anderer": b["von"], "b": b})
        return ergebnis

    def folge(self, eid, wort, rueckwaerts=False, alle=False):
        """KERN DES ABRUFS: vom Bezugspunkt über eine Beziehung zum verbundenen
        Knoten. Vorwärts über das Wort (und Wörter gleicher Bedeutung),
        rückwärts über eine gelernte Gegenrichtung.
        rueckwaerts=True: wer diese Beziehung ZU eid hat ("Wessen Frau ist X?").
        Liefert [(eintrag, beziehung)]."""
        hin = self.gruppe(wort)
        gegen = set()
        for r in self.rueckwoerter(wort):
            gegen |= self.gruppe(r)
        if rueckwaerts:
            hin, gegen = gegen, hin
        ergebnis = []
        for n in self.nachbarn(eid, alle=alle):
            if ((n["richtung"] == "vor" and n["wort"] in hin)
                    or (n["richtung"] == "rueck" and n["wort"] in gegen)):
                e = self.s.aktuell(n["anderer"])
                if e is not None:
                    ergebnis.append((e, n["b"]))
        return ergebnis

    def namen(self, eid):
        """Alle Namen eines Knotens (Spitzname, Vorname ...): [(eintrag, beziehung)]."""
        ergebnis = []
        for n in self.nachbarn(eid):
            if n["richtung"] == "vor" and self.ist_namenswort(n["wort"]):
                e = self.s.aktuell(n["anderer"])
                if e is not None:
                    ergebnis.append((e, n["b"]))
        return ergebnis

    def zugehoerig(self, eid):
        """Was zu eid gehört: seine Beziehungen (außer "ist ein"/"gehört zu")
        und alles, was beliebig tief "gehört zu" eid - mit dessen Beziehungen.
        Kreise werden erkannt. Liefert [(tiefe, wort, eintrag, beziehung)]."""
        zeilen, besucht = [], {eid}

        def besuche(knoten, tiefe):
            for n in self.nachbarn(knoten):
                if n["richtung"] == "vor" and n["wort"] not in EINGEBAUT:
                    e = self.s.aktuell(n["anderer"])
                    if e is not None:
                        zeilen.append((tiefe, n["wort"], e, n["b"]))
            for n in self.nachbarn(knoten):
                if (n["richtung"] == "rueck" and n["wort"] == GEHOERT_ZU
                        and n["anderer"] not in besucht):
                    besucht.add(n["anderer"])
                    e = self.s.aktuell(n["anderer"])
                    if e is not None:
                        zeilen.append((tiefe, GEHOERT_ZU, e, n["b"]))
                        besuche(e["id"], tiefe + 1)

        besuche(eid, 0)
        return zeilen

    def umgebung(self, eid, tiefe=2):
        """[TE] Was mit eid zusammenhängt: alle Beziehungen bis 'tiefe' Schritte
        weit, in beide Richtungen. Liefert [(stufe, über_knoten, beziehung)]."""
        ergebnis, gesehen, besucht, rand = [], set(), {eid}, [eid]
        for stufe in range(1, tiefe + 1):
            naechster = []
            for knoten in rand:
                for n in self.nachbarn(knoten):
                    if n["b"]["id"] in gesehen:
                        continue
                    gesehen.add(n["b"]["id"])
                    ergebnis.append((stufe, knoten, n["b"]))
                    if n["anderer"] not in besucht:
                        besucht.add(n["anderer"])
                        naechster.append(n["anderer"])
            rand = naechster
        return ergebnis

    def verlauf(self, eid):
        """Was sich bei eid geändert hat: Fassungen und Beziehungen mit Zeitpunkt.
        Liefert [(zeitpunkt, art, alt, neu)], älteste zuerst."""
        ereignisse = []
        fassungen = self.s.fassungen(eid)
        for i, f in enumerate(fassungen):
            if i == 0:
                ereignisse.append((f["zeitpunkt"], "angelegt", f, None))
            else:
                ereignisse.append((f["zeitpunkt"], "fassung", fassungen[i - 1], f))
        alle = {}
        for b in self.s.beziehungen(von=eid, alle=True) + self.s.beziehungen(nach=eid, alle=True):
            if b["typ"] not in META:
                alle[b["id"]] = b
        for b in alle.values():
            herkunft = [alle.get(h) or self.s.beziehung(h) for h in json.loads(b["entstanden_aus"])]
            herkunft = [h for h in herkunft if h is not None]
            if herkunft:
                ereignisse.append((b["zeitpunkt"], "ersetzt", herkunft, b))
            else:
                ereignisse.append((b["zeitpunkt"], "neu", None, b))
        ereignisse.sort(key=lambda x: x[0] or "")
        return ereignisse

    def zusammenfuehrungen(self, eid):
        """[TE] ab 1.7 (Regel 2): Zusammenführungen, die eid umfassen, mit den
        anderen Originalen. Liefert [(zusammenführung, [partner])]."""
        ergebnis = []
        for b in self.s.beziehungen(nach=eid, typen=[UMFASST]):
            zf = self.s.aktuell(b["von"])
            if zf is None:
                continue
            partner = [self.s.aktuell(x["nach"]) for x in self.s.beziehungen(von=zf["id"], typen=[UMFASST])
                       if x["nach"] != eid]
            ergebnis.append((zf, [p for p in partner if p is not None]))
        return ergebnis

    # ---------------------- Quellen (ab 1.6, Regel 6) ----------------------
    def quelle(self, name):
        """Eintrag einer Quelle: zuerst ein Quellen-Eintrag, sonst ein einziger
        Eintrag mit genau diesem Namen. Sonst None."""
        tl = re.sub(r"\s+", " ", name or "").strip().lower()
        treffer = [e for e in self.s.aktuelle(nur=QUELLE_TYP) if e["bezeichnung"].lower() == tl]
        if not treffer:
            treffer = [e for e in self.s.aktuelle(ohne=(WORT_TYP, AUFTRAG_TYP)) if e["bezeichnung"].lower() == tl]
        return treffer[0] if len(treffer) == 1 else None

    def ursprung(self, name):
        """Ursprungsquelle(n): der Kette "hat es von" bis zum Anfang folgen
        (Kreise werden erkannt). Deine eigenen Angaben haben den Ursprung "du"."""
        if name in (QUELLE_INHABER, QUELLE_SPRACHZENTRUM, QUELLE_ERFAHRUNG):   # [TE] 1.11: Erfahrung = du
            return {"du"}
        start = self.quelle(name)
        if start is None:
            return {name}
        ergebnis, besucht, offen = set(), {start["id"]}, [start]
        while offen:
            q = offen.pop()
            weiter = [self.s.aktuell(b["nach"]) for b in self.s.beziehungen(von=q["id"], typen=[HAT_VON])]
            weiter = [w for w in weiter if w is not None]
            if not weiter:
                ergebnis.add(q["bezeichnung"])
            for w in weiter:
                if w["id"] not in besucht:
                    besucht.add(w["id"])
                    offen.append(w)
        return ergebnis or {start["bezeichnung"]}

    def freie_frage(self, text):
        """[TE] Für Fragen ohne feste Form: bekannte Beziehungswörter und
        Bezugspunkte suchen, die wirklich im Satz stehen. Liefert
        (bezug, wort, nur_ich) oder (None, None, False)."""
        tl = text.lower()
        worte = set(woerter(tl))
        wort = None
        for k in self.s.aktuelle(nur=WORT_TYP):
            if k["bezeichnung"] in worte:
                wort = self.kanonisch(k["bezeichnung"])
                break
        bezug = None
        kandidaten = [e for e in self.s.aktuelle(ohne=(WORT_TYP, AUFTRAG_TYP))
                      if len(e["bezeichnung"]) >= 3
                      and not (e["typ"] == INHABER_TYP and e["bezeichnung"] == INHABER_PLATZHALTER)]
        for e in sorted(kandidaten, key=lambda e: -len(e["bezeichnung"])):
            if re.search(rf"(?<!\w){re.escape(e['bezeichnung'].lower())}(?!\w)", tl):
                treffer = self.finde(e["bezeichnung"])
                bezug = treffer[0] if len(treffer) == 1 else None
                break
        if bezug is None and worte & (ICH_WOERTER | {"mein", "meine", "meinen", "meinem", "meines"}):
            return self.s.inhaber(), wort, True
        return bezug, wort, False


# =============================================================================
#  VERSTEHEN  [LLM-STELLE]  Satz -> Absicht
# =============================================================================
# [TE] Verben, an denen "und" zwei Aussagen über dasselbe Subjekt trennt
VERBEN_UND = (r"(?:hei(?:ß|ss)(?:e|t|en)|bin|ist|sind|wohne|wohnt|wohnen|lebe|lebt|leben|arbeite|arbeitet"
              r"|arbeiten|habe|hat|haben|komme|kommt|kommen|stamme|stammt|geh(?:ö|oe)r(?:t|en)|liegt|liegen"
              r"|sitzt|sitzen)")
# [TE] Subjekt am Satzanfang: "mein Bruder", "ich" oder ein Name ("Herr Wölkchen")
SUBJEKT = rf"(?:(?i:{MEIN})\s+\w+|(?i:ich)|[A-ZÄÖÜ][\w.'-]*(?:\s+[A-ZÄÖÜ][\w.'-]*)*)"
HECKE_VERB = re.compile(r"^ich\s+(?:(?:glaube|denke|vermute|schätze|schaetze)\b\s*,?\s*|meine\s*,\s*"
                        r"|meine\s+(?=dass\b))(?P<dass>dass\s+)?", re.I)
HECKE_WORT = re.compile(r"^(?:vermutlich|vielleicht|wahrscheinlich|anscheinend|angeblich|eventuell"
                        r"|soweit\s+ich\s+wei(?:ß|ss))\b\s*,?\s*", re.I)
# [TE] feste Formen für Wohnen, Ort, Arbeit, Herkunft: (Verb, Beziehungswort, Verhältniswort)
ORTSFORMEN = [(WOHNT, WOHNORT, r"(?:in|im)"), (LIEGT, ORT, r"(?:in|im)"),
              (r"(?:arbeitet|arbeiten)", ARBEITGEBER, r"(?:bei|für|fuer)"),
              (r"(?:kommt|kommen|stammt|stammen)", HERKUNFT, r"(?:aus|von)")]


class Verstehen:
    """[LLM-STELLE] Ohne Sprachmodell über feste Satzformen - in diesen Formen
    darf aber JEDES Wort stehen (Frau, Hund, Chef ...). Ein Sprachmodell kann
    später genau diese Klasse ersetzen, solange es dieselben Absichten liefert
    (Schnittstelle S2 "Absicht").

    Absichten (Beispiele):
      {"art": "aussage", "von": "ich", "wort": "frau", "werte": ["Stefanie"]}
      {"art": "frage", "sicht": "folge", "ziel": "ich", "wort": "frau", ...}
    """

    # --------------------------- Sätze trennen ---------------------------
    @staticmethod
    def _name_buchstabe(davor):
        """[TE] ab 1.6: "Hersteller A." endet mit einem Namen, "z. B." nicht.
        Ein einzelner Großbuchstabe ist Satzende, wenn davor ein ganzes Wort steht
        (keine Abkürzung, kein einzelner Buchstabe mit Punkt)."""
        m = re.search(r"(\S+)\s+([A-ZÄÖÜ])$", davor)
        if not m:
            return False
        vorher = m.group(1)
        return (not vorher.endswith(".") and len(vorher.strip("„“\"'(")) > 1
                and vorher.lower() not in ABKUERZUNGEN)

    def saetze(self, text):
        """[TE] Trennt an Satzenden (. ! ?) hinter einem Wort. Nicht hinter
        Abkürzungen, einzelnen Buchstaben oder Zahlen ("z. B.", "12. März").
        Aufträge und Änderungen bleiben ganz."""
        text = text.strip()
        if not text:
            return []
        if re.match(rf"(?:neuer\s+)?auftrag\b|{AENDER}\b", text, re.I) \
                or re.search(rf"\b{AENDER}\s*:", text, re.I):
            return [text]
        teile, start = [], 0
        for m in re.finditer(r"[.!?]+(?=\s|$)", text):
            if m.end() < len(text):
                davor = re.search(r"(\w+)$", text[start:m.start()])
                wort = davor.group(1).lower() if davor else ""
                if not wort or wort in ABKUERZUNGEN or wort.isdigit():
                    continue
                if len(wort) == 1 and not self._name_buchstabe(text[start:m.start()]):
                    continue
            teile.append(text[start:m.end()].strip())
            start = m.end()
        if text[start:].strip():
            teile.append(text[start:].strip())
        ergebnis = []
        for teil in teile:
            for stueck in self._und_trennen(teil):
                for s in self._und_verb_trennen(stueck):
                    ergebnis += self._komma_trennen(s)
        return [t for t in ergebnis if t.strip(" .!?")]

    def _komma_trennen(self, satz):
        """[TE] "Ich heiße Dennis, meine Frau heißt Stefanie." -> zwei Sätze -
        aber nur, wenn ich den ersten Teil sicher verstehe ("Ich glaube, ..." bleibt ganz)."""
        t = satz.strip()
        if t.endswith("?"):
            return [satz]
        ende = "!" if t.endswith("!") else "."
        stuecke = re.split(rf",\s+(?=(?:{MEIN}|ich|er|sie|es|das)\s+\w)", t.rstrip(" .!"), flags=re.I)
        erstes = self.verstehe(stuecke[0] + ende) if len(stuecke) > 1 else None
        if erstes is None or erstes["art"] == "gruss":       # "Hi Luna, ich bin …" bleibt ganz
            return [satz]
        return [s + ende for s in stuecke]

    @staticmethod
    def _und_trennen(teil):
        """[TE] "... und mein/meine/ich ..." sind zwei Sätze. Eine verkürzte Frage
        übernimmt Fragewort und Verb: "Wie heiße ich und meine Firma?"
        -> "Wie heiße ich?" + "Wie heiße meine Firma?" """
        stuecke = re.split(rf"\s+und\s+(?=(?:{MEIN}|ich)\b)", teil, flags=re.I)
        if len(stuecke) == 1:
            return [teil]
        frage = teil.rstrip().endswith("?")
        ende = "?" if frage else "."
        erstes = stuecke[0].rstrip(" .!?")
        m = re.match(rf"({W_WORT})\s+(\S+)\s", erstes + " ", re.I)
        ergebnis = [erstes + ende]
        for s in stuecke[1:]:
            s = s.rstrip(" .!?")
            if (frage and m and not re.match(rf"{W_WORT}\b", s, re.I)
                    and not re.search(rf"\b{VERB}\b", s, re.I)):
                s = f"{m.group(1)} {m.group(2)} {s}"
            ergebnis.append(s + ende)
        return ergebnis

    def _und_verb_trennen(self, satz):
        """[TE] "Mein Bruder wohnt in Iserlohn und heißt Tim." -> zwei Aussagen
        über dasselbe Subjekt. Nur wenn ich danach mindestens einen Teil sicher
        verstehe - sonst bleibt der Satz ganz (z. B. zum Plaudern)."""
        t = satz.strip()
        if t.endswith("?"):
            return [satz]
        ende = "!" if t.endswith("!") else "."
        kern = t.rstrip(" .!")
        stuecke = re.split(rf",?\s+und\s+(?={VERBEN_UND}\b)", kern, flags=re.I)
        if len(stuecke) == 1:
            return [satz]
        m = re.search(rf"\s{VERBEN_UND}\b", stuecke[0], re.I)
        subjekt = stuecke[0][:m.start()].strip() if m else ""
        if not subjekt or len(subjekt.split()) > 5:
            return [satz]
        teile = [stuecke[0] + ende] + [f"{subjekt} {s}{ende}" for s in stuecke[1:]]
        if not any(self.verstehe(x) for x in teile):
            return [satz]
        return teile

    # ----------------------------- verstehen -----------------------------
    @staticmethod
    def ohne_gruss(text):
        """[TE] Gruß und Anrede am Satzanfang abtrennen:
        "Hi Luna, ich bin Dennis." -> (gruss=True, anrede=True, "ich bin Dennis.")"""
        m = re.match(rf"\s*(?:(?P<gruss>{GRUSS})(?![\w'])[\s,!.]*)?"
                     rf"(?:(?P<anrede>{KI_NAME})(?![\w'])[\s,!.:]*)?", text, re.I)
        if m.group("anrede") and not m.group("gruss") and re.match(
                rf"\s+{VERBEN_UND}\b", text[m.start("anrede") + len(m.group("anrede")):], re.I):
            return False, False, text              # [TE] "Luna ist ein Dackel.": Name, keine Anrede
        return bool(m.group("gruss")), bool(m.group("anrede")), text[m.end():]

    @staticmethod
    def ohne_hecke(text):
        """[TE] Vermutung erkennen und abtrennen (Gesamtplan Punkt 9 und 19):
        "Ich glaube, meine Nachbarin heißt Erika." -> ("meine Nachbarin heißt Erika.", True)"""
        t = text.strip()
        if not t or t.endswith("?"):
            return text, False
        vermutet = False
        m = HECKE_VERB.match(t)
        if m:
            vermutet, t = True, t[m.end():]
            if m.group("dass"):
                t = Verstehen._verb_zweit(t, hinten=True)
        else:
            m = HECKE_WORT.match(t)
            if m:
                vermutet, t = True, Verstehen._verb_zweit(t[m.end():], hinten=False)
        ohne = HECKE_INNEN.sub("", HECKE_HINTEN.sub("", t)).strip()
        return ohne, vermutet or ohne != t.strip()

    @staticmethod
    def _verb_zweit(t, hinten):
        """[TE] Wortstellung nach "dass" (Verb am Ende) oder nach "Vielleicht"
        (Verb vorn) in die normale Form bringen: Subjekt - Verb - Rest."""
        ende = re.search(r"[.!]*$", t).group(0)
        kern = t[:len(t) - len(ende)].strip()
        if hinten:
            m = re.fullmatch(rf"({SUBJEKT})\s+(.+)\s+((?i:{VERBEN_UND}))", kern)
            if m:
                return f"{m.group(1)} {m.group(3)} {m.group(2)}{ende}"
        else:
            m = re.fullmatch(rf"((?i:{VERBEN_UND}))\s+({SUBJEKT})\s+(.+)", kern)
            if m:
                return f"{m.group(2)} {m.group(1)} {m.group(3)}{ende}"
        return t

    @staticmethod
    def ist_frage(satz):
        t = satz.strip()
        return t.endswith("?") or bool(re.match(rf"(?:zu\s+)?(?:{W_WORT}|wessen|wem)\b", t.lower()))

    def verstehe(self, satz):
        """Liefert eine Absicht oder None (dann rät Luna nicht)."""
        gruss, anrede, kern = self.ohne_gruss(satz)
        if (gruss or anrede) and re.match(r"\s*bin\s+\S", kern, re.I):   # [TE] ab 1.14: "Hi, bin Dennis"
            kern = "ich " + kern.strip()
        if (gruss or anrede) and not kern.strip(" .!?,"):
            return {"art": "gruss"}
        kern, vermutet = self.ohne_hecke(kern)
        a = self._verstehe_kern(kern)
        if a is None:
            return None
        if vermutet:
            if a["art"] not in ("aussage", "benennen", "deixis"):
                return None                     # [TE] "Ich glaube, ich heiße ..." - nicht raten
            a = dict(a, vermutet=True)
        if gruss:
            a = dict(a, gruss=True)
        return a

    def _verstehe_kern(self, satz):
        roh = re.sub(r"[ \t]+", " ", satz.strip())
        frage = roh.endswith("?")
        t = roh.rstrip(".!?").strip()
        tl = t.lower()
        if tl in ("hilfe", "help", ""):
            return {"art": "hilfe"}
        befehl = self._befehl(t, tl)
        if befehl is not None:
            return befehl
        m = re.fullmatch(r"verlauf\s+(?:von\s+)?(.+)", t, re.I)
        if m:
            return self._frage("verlauf", m.group(1))
        m = re.fullmatch(r"(?:neuer\s+)?auftrag\b\s*:?\s*(.*)", roh, re.I | re.S)
        if m:
            return {"art": "auftrag", "rest": m.group(1)}
        m = (re.fullmatch(rf"{AENDER}\s+(.+?)\s*:\s*(.+)", roh, re.I | re.S)
             or re.fullmatch(rf"(.+?)\s+{AENDER}\s*:\s*(.+)", roh, re.I | re.S))
        if m:
            return {"art": "aendern", "ziel": m.group(1), "rest": m.group(2)}
        if frage or re.match(rf"(?:zu\s+)?(?:{W_WORT}|wessen|wem)\b", tl):
            return self._ohne_pronomen(self._frage_verstehen(t))
        return self._ohne_pronomen(self._aussage_verstehen(t))

    @staticmethod
    def _befehl(t, tl):
        """Befehle und Rückmeldungen zur letzten Antwort (feste Formen)."""
        m = re.fullmatch(r"zeige?\s+(.+)", t, re.I)
        if m:
            was = m.group(1).strip()
            wl = was.lower()
            if wl in ("alles", "alle", "speicher"):
                return {"art": "zeige_alles"}
            if re.fullmatch(r"(?:beziehungs)?(?:wörter|woerter)", wl):
                return {"art": "zeige_woerter"}
            if wl in ("module", "modul", "alle module"):
                return {"art": "zeige_module"}
            if re.fullmatch(r"(?:die\s+|alle\s+)?vermutungen", wl):
                return {"art": "zeige_vermutungen"}
            if re.fullmatch(r"(?:den\s+)?vorgang", wl):
                return {"art": "vorgang"}
            m = re.fullmatch(r"modul\s+(.+)", was, re.I)
            if m:
                return {"art": "zeige_modul", "ziel": m.group(1)}
            return {"art": "zeige", "ziel": was}
        if re.fullmatch(r"(?:und\s+)?(?:woher|wo\s*her|von\s+wo)\s+wei(?:ß|ss|s)t\s+du\s+(?:das|dies)"
                        r"|wo\s+hast\s+du\s+(?:das|dies)\s+her|woher\s+(?:stammt|kommt)\s+(?:das|dies)", tl):
            return {"art": "woher"}
        if re.fullmatch(r"wie\s+(?:bist|kommst)\s+du\s+(?:da)?(?:rauf|darauf)(?:\s+gekommen)?"
                        r"|wie\s+hast\s+du\s+das\s+(?:herausgefunden|gefunden|gemacht)", tl):
            return {"art": "vorgang"}
        m = re.fullmatch(r"(?:nein\s*,?\s*)?(?:das\s+)?(?:stimmt|ist)\s+(?:so\s+)?(?:nicht|falsch)(\s+mehr)?"
                         r"|falsch", tl)
        if m:
            return {"art": "stimmt_nicht", "mehr": bool(m.group(1))}
        if re.fullmatch(r"(?:ja\s*,?\s*)?(?:das\s+)?stimmt(?:\s+so)?|(?:das\s+ist\s+)?richtig|genau(?:\s+so)?", tl):
            return {"art": "stimmt"}
        if re.fullmatch(r"was\s+ist\s+(?:noch\s+)?unsicher|welche\s+vermutungen\s+(?:gibt\s+es|hast\s+du)", tl):
            return {"art": "zeige_vermutungen"}
        if re.fullmatch(r"(?:prüfe?|pruefe?|überprüfe?|ueberpruefe?)\s+(?:die\s+|alle\s+|meine\s+)?vermutungen"
                        r"|vermutungen\s+(?:prüfen|pruefen|überprüfen|ueberpruefen)", tl):
            return {"art": "pruefe_vermutungen"}
        m = re.fullmatch(r"(?:bitte\s+)?merke?\s+dir\s*:?\s*(.+)|kannst\s+du\s+dir\s+(.+?)\s+merken", t, re.I)
        if m:
            return {"art": "merken", "text": (m.group(1) or m.group(2)).strip()}
        m = re.fullmatch(r"(?:frag|frage)\s+(?:mich\s+)?(nicht\s+mehr|nie\s+mehr|nicht|wieder|immer)\s+"
                         r"(?:bei|nach|für|fuer|vor)\s+(?:dem\s+|der\s+|den\s+|einem\s+|einer\s+)?(.+)", t, re.I)
        if m:
            return {"art": "rueckfrage_schalten", "wort": m.group(2).strip(),
                    "fragen": m.group(1).lower() in ("wieder", "immer")}
        m = re.fullmatch(r"speicher(?:e|n)?\s+(.+?)\s+(?:immer\s+)?ohne\s+(?:rückfrage|rueckfrage|nachfrage"
                         r"|nachfragen|fragen)", t, re.I)
        if m:
            return {"art": "rueckfrage_schalten", "wort": m.group(1).strip(), "fragen": False}
        m = re.fullmatch(r"modul\s+(einschalten|ausschalten|aktivieren|deaktivieren|an|aus)\s*:?\s+(.+)", t, re.I)
        if m:
            return {"art": "modul_schalten", "ziel": m.group(2).strip(),
                    "an": m.group(1).lower() in ("einschalten", "aktivieren", "an")}
        m = re.fullmatch(r"(?:schalte\s+)?(?:das\s+)?modul\s+(.+?)\s+(ein|aus|an|einschalten|ausschalten"
                         r"|aktivieren|deaktivieren)", t, re.I)
        if m:
            return {"art": "modul_schalten", "ziel": m.group(1).strip(),
                    "an": m.group(2).lower() in ("ein", "an", "einschalten", "aktivieren")}
        return None

    @staticmethod
    def _ohne_pronomen(a):
        """[TE] "Er ist ...", "Was ist sie?": wer gemeint ist, weiß ich ohne
        Zusammenhang nicht - also nicht erkannt statt raten."""
        if a is None:
            return None
        if a["art"] == "frage" and a["ziel"].lower() in PRONOMEN:
            return None
        if a["art"] == "aussage" and (a["von"].lower() in PRONOMEN
                                      or any(w.lower() in PRONOMEN for w in a["werte"])):
            return None
        if a["art"] in ("name", "ich_bin") and a["name"].lower() in PRONOMEN:
            return None
        if a["art"] == "benennen" and a["von"].lower() in PRONOMEN:
            return None
        return a

    @staticmethod
    def _frage(sicht, ziel, wort=None, rueckwaerts=False, mein=None):
        """Jede Frage wird zu: Bezugspunkt (ziel) + Beziehung (wort, Richtung)
        + Sicht (wie viel vom Netz geholt wird)."""
        return {"art": "frage", "sicht": sicht, "ziel": ziel.strip(),
                "wort": wort.lower() if wort else None, "rueckwaerts": rueckwaerts,
                "mein": mein.lower() if mein else None}

    def _frage_verstehen(self, t):
        f = self._frage
        if re.fullmatch(rf"wie {HEISS} ich|wie (?:ist|lautet) mein name|wer bin ich", t, re.I):
            return f("namen", "ich")
        if re.fullmatch(r"was bin ich|was wei(?:ß|ss|s)t du (?:alles )?(?:über|ueber) mich", t, re.I):
            return f("was_ist" if t.lower().startswith("was bin") else "ueber", "ich")
        # [TE] Wohnen, Arbeit, Beruf, Herkunft
        if re.fullmatch(r"wo (?:wohne|lebe) ich", t, re.I):
            return f("folge", "ich", WOHNORT, mein="mein")
        if re.fullmatch(r"(?:wo|bei wem|bei welcher firma|für wen|fuer wen) arbeite ich"
                        r"|wer ist mein arbeitgeber", t, re.I):
            return f("folge", "ich", ARBEITGEBER, mein="mein")
        if re.fullmatch(r"was bin ich von beruf|als was arbeite ich|was arbeite ich"
                        r"|was mache ich beruflich", t, re.I):
            return f("folge", "ich", BERUF, mein="mein")
        if re.fullmatch(r"woher (?:komme|stamme) ich|wo (?:komme|stamme) ich her", t, re.I):
            return f("folge", "ich", HERKUNFT, mein="meine")
        m = re.fullmatch(rf"wo {WOHNT} (.+)", t, re.I)
        if m:
            return f("folge", m.group(1), WOHNORT)
        m = re.fullmatch(rf"wo (?:{LIEGT}|ist|sind) (.+)", t, re.I)
        if m:
            return f("folge", m.group(1), ORT)
        m = re.fullmatch(r"(?:wo|bei wem|für wen|fuer wen) (?:arbeitet|arbeiten) (.+)", t, re.I)
        if m:
            return f("folge", m.group(1), ARBEITGEBER)
        m = re.fullmatch(r"was (?:ist|sind|macht|machen) (.+?) (?:von beruf|beruflich)", t, re.I)
        if m:
            return f("folge", m.group(1), BERUF)
        m = re.fullmatch(r"woher (?:kommt|kommen|stammt|stammen) (.+)"
                         r"|wo (?:kommt|kommen|stammt|stammen) (.+?) her", t, re.I)
        if m:
            return f("folge", m.group(1) or m.group(2), HERKUNFT)
        m = re.fullmatch(r"kennst du (.+)", t, re.I)
        if m:
            return f("ueber", m.group(1))
        m = re.fullmatch(rf"was {GEHOERT} (?:alles )?zu (.+)", t, re.I)
        if m:
            return f("zugehoerig", m.group(1))
        m = re.fullmatch(rf"was {WEISST} du (?:alles )?{UEBER} (.+)", t, re.I)
        if m:
            return f("ueber", m.group(1))
        m = re.fullmatch(rf"was {HAENGT} (?:alles )?mit (.+?) zusammen", t, re.I)
        if m:
            return f("zusammenhang", m.group(1))
        m = re.fullmatch(rf"was hat sich (?:bei|an) (.+?) (?:alles )?{GEAENDERT}", t, re.I)
        if m:
            return f("verlauf", m.group(1))
        m = re.fullmatch(rf"(?:zu )?wem {GEHOERT} (.+)", t, re.I)
        if m:
            return f("wem", m.group(1), GEHOERT_ZU)
        m = re.fullmatch(rf"wessen (\w+) {VERB} (.+)", t, re.I)
        if m:
            return f("folge", m.group(2), m.group(1), rueckwaerts=True)
        m = re.fullmatch(r"welche[rsnm]? (\w+) (?:habe|hab) ich", t, re.I)
        if m:
            return f("folge", "ich", m.group(1), mein="meine")
        m = re.fullmatch(r"welche[rsnm]? (\w+) (?:hat|haben) (.+)", t, re.I)
        if m:
            return f("folge", m.group(2), m.group(1))
        m = re.fullmatch(rf"{W_WORT} {VERB} ({MEIN}) (\w+)", t, re.I)
        if m:
            if m.group(2).lower() == NAME_WORT:
                return f("namen", "ich")
            return f("folge", "ich", m.group(2), mein=m.group(1))
        m = re.fullmatch(rf"{W_WORT} {VERB} (?:{ARTIKEL} )?(\w+) von (.+)", t, re.I)
        if m:
            if m.group(1).lower() == NAME_WORT:
                return f("namen", m.group(2))
            return f("folge", m.group(2), m.group(1))
        m = re.fullmatch(rf"wie {HEISS} (.+)", t, re.I)
        if m:
            return f("namen", m.group(1))
        m = re.fullmatch(rf"(?:was|wer) {VERB} (.+)", t, re.I)
        if m:
            return f("was_ist", m.group(1))
        return None

    def _aussage_verstehen(self, t):
        if re.search(VERNEINUNG, t, re.I):      # [TE] "Meine Frau heißt nicht Stefanie."
            ohne = re.sub(r"\s+(?:nicht|nie|niemals)\b", "", t, count=1, flags=re.I)
            a = self._aussage_verstehen(ohne) if ohne != t and not re.search(VERNEINUNG, ohne, re.I) else None
            return {"art": "verneint", "aussage": a} if a is not None else None
        m = re.fullmatch(rf"(?:ich {HEISS}|mein name (?:ist|lautet)) (.+)", t, re.I)
        if m:
            return {"art": "name", "name": self._ohne_fuellwort(self._ohne_namenzusatz(m.group(1)))}
        m = re.fullmatch(rf"(?:das|dies) (?:ist|sind) ({EIN}) (.+)", t, re.I)
        if m:                                   # "Das ist ein Vogel." -> Welcher Vogel?
            return {"art": "deixis", "artikel": artikel_norm(m.group(1).lower()),
                    "kategorie": m.group(2).strip()}
        m = re.fullmatch(rf"(?:das|dies) (?:ist|sind) ({MEIN}) (\w+)", t, re.I)
        if m:                                   # "Das ist mein Hund." -> Wie heißt dein Hund?
            return {"art": "benennen", "von": "ich", "wort": m.group(2).lower(),
                    "mein": m.group(1).lower(), "kategorie": None, "artikel": None}
        # [TE] Wohnen, Arbeit, Beruf, Herkunft, Haustier "namens" (vor den allgemeinen Formen)
        m = re.fullmatch(rf"ich (?:wohne|lebe)(?: {FUELLWORT})* (?:in|im) (.+)", t, re.I)
        if m:
            return self.aussage("ich", WOHNORT, [self._ortswert(m.group(1))])
        m = re.fullmatch(r"ich arbeite (?:bei|für|fuer) (.+)", t, re.I)
        if m:
            return self.aussage("ich", ARBEITGEBER, [self._ortswert(m.group(1))])
        m = re.fullmatch(r"ich arbeite als (.+)|ich bin (.+?) von beruf|von beruf bin ich (.+)", t, re.I)
        if m:
            return self.aussage("ich", BERUF, [self._ohne_artikel(next(g for g in m.groups() if g))])
        m = re.fullmatch(r"ich (?:komme|stamme) (?:aus|von) (.+)", t, re.I)
        if m:
            return self.aussage("ich", HERKUNFT, [self._ortswert(m.group(1))])
        m = (re.fullmatch(rf"ich (?:habe|hab) ({EIN}) (\w+),? (?:namens|mit (?:dem )?namen) (.+)", t, re.I)
             or re.fullmatch(rf"ich (?:habe|hab) ({EIN}) (\w+),? (?:der|die|das) (.+?) {HEISS}", t, re.I)
             or re.fullmatch(rf"ich (?:habe|hab) ({EIN}) (\w+),? (?:er|sie|es) {HEISS} (.+)", t, re.I))
        if m:
            return self.aussage("ich", m.group(2), [self._ohne_namenzusatz(m.group(3))],
                                mein="meine" if m.group(1).lower() in ("eine", "einer") else "mein")
        for verb, wort, praep in ORTSFORMEN:
            m = re.fullmatch(rf"({MEIN}) (\w+) {verb}(?: {FUELLWORT})* {praep} (.+)", t, re.I)
            if m:
                return self.aussage(f"{m.group(1)} {m.group(2)}", wort, [self._ortswert(m.group(3))])
            m = re.fullmatch(rf"(.+?) {verb}(?: {FUELLWORT})* {praep} (.+)", t, re.I)
            if m:
                return self.aussage(m.group(1), wort, [self._ortswert(m.group(2))])
        m = re.fullmatch(rf"ich bin ({EIN}) (.+)", t, re.I)
        if m:
            return self.aussage("ich", IST_EIN, [m.group(2)], artikel=m.group(1).lower())
        m = re.fullmatch(rf"({MEIN}) (\w+) ({VERB}) (.+)", t, re.I)
        if m:
            return self._mit_wert("ich", m.group(2), m.group(4), m.group(3), m.group(1).lower())
        m = re.fullmatch(rf"{ARTIKEL} (\w+) von (.+?) ({VERB}) (.+)", t, re.I)
        if m:
            return self._mit_wert(m.group(2), m.group(1), m.group(4), m.group(3))
        m = re.fullmatch(rf"(.+?) (ist|sind) ({MEIN}) (\w+)", t, re.I)
        if m:
            return self.aussage("ich", m.group(4), self._werte(m.group(1), m.group(2)),
                                mein=m.group(3).lower())
        m = re.fullmatch(rf"(.+?) (ist|sind) {ARTIKEL} (\w+) von (.+)", t, re.I)
        if m:
            if m.group(1).lower() in ("das", "dies"):  # "Das ist die Frau von X." -> Wie heißt sie?
                return {"art": "benennen", "von": m.group(4).strip(), "wort": m.group(3).lower(),
                        "mein": None, "kategorie": None, "artikel": None}
            return self.aussage(m.group(4), m.group(3), self._werte(m.group(1), m.group(2)))
        m = re.fullmatch(r"ich bin (.+)", t, re.I)
        if m:
            name = re.sub(r"^(?:der|die)\s+", "", m.group(1).strip(), flags=re.I)
            if not name[:1].isupper() or re.search(r"\d", name) or re.match(rf"{PRAEP}\b", name, re.I):
                return None                     # [TE] "ich bin müde", "ich bin 45": kein Name
            return {"art": "ich_bin", "name": name}
        m = re.fullmatch(rf"(.+?) {GEHOERT} (?:zu )?(.+)", t, re.I)
        if m:
            return self.aussage(m.group(1), GEHOERT_ZU, [m.group(2)])
        m = re.fullmatch(rf"(.+?) (?:ist|sind) ({EIN}) (.+)", t, re.I)
        if m:
            return self.aussage(m.group(1), IST_EIN, [m.group(3)], artikel=m.group(2).lower())
        return None

    def _mit_wert(self, von, wort, wert, verb, mein=None):
        """"<Beziehung> von <X> ist <Wert>" in seinen Spielarten."""
        w, wert = wort.lower(), self._ohne_namenzusatz(self._ohne_fuellwort(wert.strip()))
        if re.match(rf"(?:am|im|an|um)\s+{ZEITANGABE}", wert, re.I):
            wert = re.sub(r"^(?:am|im|an|um)\s+", "", wert, flags=re.I)   # "am 3. Mai" -> "3. Mai"
        elif re.match(rf"{PRAEP}\s", wert, re.I):
            return None                         # [TE] "ist in Letmathe" ist kein Wert für dieses Wort
        wert = re.sub(r"^(?:der|die|das)\s+(?=\S)", "", wert)             # nur klein: "der 3. Mai"
        if w == NAME_WORT:                      # der Name ist die Bezeichnung selbst
            if von.lower() in ICH_WOERTER:
                return {"art": "name", "name": wert}
            return {"art": "umbenennen", "ziel": von, "neu": wert}
        m = re.fullmatch(rf"({EIN}) (.+)", wert, re.I)
        if m:                                   # "Mein Hund ist ein Dackel." -> Wie heißt er?
            return {"art": "benennen", "von": von, "wort": w, "mein": mein,
                    "kategorie": m.group(2).strip(), "artikel": artikel_norm(m.group(1).lower())}
        return self.aussage(von, w, self._werte(wert, verb), mein=mein)

    @staticmethod
    def _werte(text, verb):
        """Mehrzahl ("sind", "heißen" ...): Werte an Kommas und "und" trennen."""
        if not re.fullmatch(VERB_MEHRZAHL, verb, re.I):
            return [text.strip()]
        return [x.strip() for x in re.split(r"\s*,\s*|\s+und\s+", text.strip()) if x.strip()]

    @staticmethod
    def _ohne_namenzusatz(text):
        """[TE] "mit Vornamen Hilde" -> "Hilde" """
        return re.sub(r"^mit\s+(?:vollem\s+|dem\s+)?(?:vor|nach|ruf|spitz|nick|familien|zu|kose)?namen\s+",
                      "", text.strip(), flags=re.I)

    @staticmethod
    def _ohne_fuellwort(text):
        """[TE] "jetzt Anna" -> "Anna" (nur klein geschriebene Füllwörter)"""
        return re.sub(rf"^(?:{FUELLWORT}\s+)+", "", text.strip())

    @staticmethod
    def _ohne_artikel(text):
        return re.sub(r"^(?:ein|eine|einer|der|die|das)\s+", "", text.strip(), flags=re.I)

    @staticmethod
    def _ortswert(text):
        """[TE] "in der Schweiz" -> "Schweiz" (das Verhältniswort steht schon in der Form)"""
        return re.sub(r"^(?:der|die|das|dem|den)\s+", "", text.strip(), flags=re.I)

    @staticmethod
    def aussage(von, wort, werte, mein=None, artikel=None):
        werte = [w.strip().strip("\"'„“”‚‘").strip() for w in werte]
        von = von.strip().strip("\"'„“”‚‘").strip()
        a = {"art": "aussage", "von": von,
             "wort": wort if wort in EINGEBAUT else wort.lower(),
             "werte": [w for w in werte if w], "mein": mein,
             "artikel": artikel_norm(artikel) if artikel else artikel}
        m = re.fullmatch(rf"((?i:{MEIN}))\s+(\w+)(?:\s+([A-ZÄÖÜ][\w.'-]*(?:\s+[A-ZÄÖÜ][\w.'-]*)*))?", von)
        m = m or re.fullmatch(rf"({MEIN})\s+(\w+)", von, re.I)
        if m:                                   # [TE] "mein Bruder (Tim)" = wer bei dir "Bruder" ist
            a["von_ref"] = {"mein": m.group(1).lower(), "wort": m.group(2).lower(),
                            "name": m.group(3) if m.lastindex and m.lastindex >= 3 else None}
        return a


# =============================================================================
#  FORMULIEREN  [LLM-STELLE]  Ergebnis -> Satz
# =============================================================================
class Formulieren:
    """[LLM-STELLE] Macht aus dem Ergebnis des Abrufs einen Satz. Erfindet
    nichts dazu: es sagt nur, was der Abruf geholt hat."""

    def __init__(self, speicher, abruf):
        self.s = speicher
        self.a = abruf

    # ------------------------------ Bausteine ------------------------------
    def name(self, e):
        if e is None:
            return "?"
        if e["typ"] == INHABER_TYP:
            if e["bezeichnung"] == INHABER_PLATZHALTER:
                return "dir"
            return f"{e['bezeichnung']} (du)"
        return e["bezeichnung"]

    @staticmethod
    def status(x):
        if x["status"] == BESTAETIGT:
            return ""
        vorher = x["vorher"] if "vorher" in x.keys() else None
        if x["status"] == VERALTET and vorher and vorher not in (BESTAETIGT, VERALTET):
            return f" (veraltet, vorher {vorher})"
        return f" ({x['status']})"

    @staticmethod
    def bedingung(b):
        g = bedingung_von(b)
        return f" (wenn {g})" if g else ""

    def quellen(self, b):
        """[TE] ab 1.6/1.9: die Quellen aller gültigen Belege einer Beziehung."""
        belege = self.s.belege(self.s.gleiche_kette(b["id"]))
        quellen = [x["quelle"] for x in belege
                   if x["status"] == BELEG_GUELTIG and x["art"] in (ERGAENZT, BESTAETIGT_WIRKUNG, PRAEZISIERT)]
        return [q for q in dict.fromkeys(quellen or [b["quelle"]]) if q and q != QUELLE_SYSTEM]

    def urspruenge(self, b):
        """[TE] ab 1.9: Menge der unabhängigen Ursprünge (du zählst als einer)."""
        direkt = [q for q in self.quellen(b) if q != QUELLE_UNBEKANNT]
        return set().union(*[self.a.ursprung(q) for q in direkt]) if direkt else set()

    def herkunft(self, b):
        """[TE] ab 1.6 (Regel 6): wie viele unabhängige Ursprünge stützen die
        Beziehung? Nur sichtbar, wenn eine andere Quelle als du beteiligt ist."""
        quellen = self.quellen(b)
        if all(q in (QUELLE_INHABER, QUELLE_SPRACHZENTRUM) for q in quellen):
            return ""
        direkt = [q for q in quellen if q != QUELLE_UNBEKANNT]
        urspruenge = sorted(set().union(*[self.a.ursprung(q) for q in direkt])) if direkt else []
        teile = []
        if urspruenge:
            teil = f"{len(urspruenge)} {'Ursprung' if len(urspruenge) == 1 else 'Ursprünge'}: {', '.join(urspruenge)}"
            anzahl = len({q if q not in (QUELLE_INHABER, QUELLE_SPRACHZENTRUM) else "du" for q in direkt})
            if anzahl > len(urspruenge):
                teil += f" – über {anzahl} Quellen"
            teile.append(teil)
        if QUELLE_UNBEKANNT in quellen:
            teile.append(QUELLE_UNBEKANNT)
        return f" ({' · '.join(teile)})"

    def zusatz(self, b):
        """[TE] ab 1.11: was an der Beziehung selbst hängt (Beziehung als Bezugspunkt)."""
        teile = [f"{self.wort(x['typ'])}: {self.punkt_name(x['nach'])}{self.status(x)}"
                 for x in self.s.beziehungen(von=kennung_von(b)) if x["typ"] not in META]
        return f" [{'; '.join(teile)}]" if teile else ""

    def wort(self, w):
        return self.a.anzeige_wort(w)

    @staticmethod
    def dein(mein, gross=True):
        wort = "deine" if mein in ("meine", "meiner") else "dein"
        return wort.capitalize() if gross else wort

    def satz_aus(self, von, typ, nach, artikel=None):
        """Eine Beziehung als neutraler Satz (passt für Ein- und Mehrzahl)."""
        if typ == HAT_VON:
            return f"{von} hat es von {nach}"
        if typ in REGEL_WOERTER:                # [TE] ab 1.23: eine Regel (U–B–U)
            return f"[{von}] --{REGEL_WOERTER[typ]}--> [{nach}]"
        if typ == FREIGEGEBEN:                  # [TE] ab 1.23: Ausgang-Vermerk
            return f"{von} freigegeben für {nach}"
        if typ == GEHOERT_ZU:
            return f"{von} gehört zu {nach}"
        if typ == IST_EIN:
            if artikel == "":                   # "Ich bin Schmied." - ohne Artikel
                return f"{von} ist {nach}"
            return f"{von} ist {artikel or 'ein'} {nach}"
        return f"{self.wort(typ)} von {von}: {nach}"

    def satz(self, b, mit_status=True, tiefe=0):
        von = self.s.aktuell(b["von"]) or self._letzte(b["von"])
        nach = self.s.aktuell(b["nach"]) or self._letzte(b["nach"])
        artikel = json.loads(nach["inhalt"]).get("artikel") if nach else None
        artikel = "" if artikel == "" else artikel_norm(artikel) if artikel else None
        if von is None and self.s.beziehung_aktuell(b["von"]) is not None:    # [TE] ab 1.11 (Plan E)
            text = f"{self.punkt_name(b['von'], tiefe)} – {self.wort(b['typ'])}: {self.punkt_name(b['nach'], tiefe)}"
        else:
            text = self.satz_aus(self.name(von) if von is not None else self.punkt_name(b["von"], tiefe), b["typ"],
                                 self.name(nach) if nach is not None else self.punkt_name(b["nach"], tiefe), artikel)
        return text + self.bedingung(b) + (self.status(b) if mit_status else "")

    def punkt_name(self, pid, tiefe=0):
        """[TE] ab 1.11: Name eines Bezugspunkts - Eintrag oder Beziehung (dann in
        eckigen Klammern, Tüte in Tüte; höchstens 3 Stufen tief)."""
        e = self.s.aktuell(pid) or self._letzte(pid)
        if e is not None:
            return self.name(e)
        r = self.s.beziehung_aktuell(pid) if tiefe < 3 else None
        return f"[{self.satz(r, False, tiefe + 1)}]" if r is not None else "?"

    def _letzte(self, eid):
        fassungen = self.s.fassungen(eid)
        return fassungen[-1] if fassungen else None

    def rolle(self, b):
        """Beziehung aus Sicht des Ziels: "Stefanie ist Frau von Dennis ..." """
        if b["typ"] in EINGEBAUT:
            return self.satz(b)
        von, nach = self.s.aktuell(b["von"]), self.s.aktuell(b["nach"])
        return f"{self.name(nach)} ist {self.wort(b['typ'])} von {self.name(von)}{self.bedingung(b)}{self.status(b)}"

    # ------------------------------ Antworten ------------------------------
    def folge(self, a, bezug, treffer):
        wort = self.wort(a["wort"])
        if a["rueckwaerts"]:
            return "\n".join(f"{self.name(bezug)} ist {wort} von {self.name(e)}{self.bedingung(b)}{self.status(b)}"
                             f"{self.herkunft(b)}{self.zusatz(b)}." for e, b in treffer)
        werte = ", ".join(self.name(e) + self.bedingung(b) + self.status(b) + self.herkunft(b) + self.zusatz(b)
                          for e, b in treffer)
        if a["mein"] and bezug["typ"] == INHABER_TYP:
            return f"{self.dein(a['mein'])} {wort}: {werte}."
        return f"{wort} von {self.name(bezug)}: {werte}."

    def nichts(self, a, bezug, frueher):
        wort = self.wort(a["wort"])
        if a["rueckwaerts"]:
            text = f"Wessen {wort} {self.name(bezug)} ist, steht nicht im Speicher."
        elif a["mein"] and bezug["typ"] == INHABER_TYP:
            beispiel = {WOHNORT: "Ich wohne in …", ARBEITGEBER: "Ich arbeite bei …",
                        BERUF: "Ich bin … von Beruf.", HERKUNFT: "Ich komme aus …"}.get(
                a["wort"], f"{a['mein'].capitalize()} {wort} ist …")
            text = (f"{self.dein(a['mein'])} {wort} steht noch nicht im Speicher.\n"
                    f"Du kannst es mir sagen, z. B.: {beispiel}")
        else:
            text = f"{wort} von {self.name(bezug)} steht nicht im Speicher."
        if frueher:
            text += "\nFrüher stand im Speicher: " + "; ".join(self.rolle(b) for e, b in frueher)
        return text

    def namen(self, bezug, namen):
        if bezug["typ"] == INHABER_TYP:
            if bezug["bezeichnung"] == INHABER_PLATZHALTER:
                return "Das weiß ich noch nicht. Sag es mir so: Ich heiße …"
            text = f"Du heißt {bezug['bezeichnung']}."
        else:
            text = f"Im Speicher steht: {bezug['bezeichnung']}."
        gruppen = {}
        for e, b in namen:
            gruppen.setdefault(b["typ"], []).append(e["bezeichnung"] + self.status(b))
        for w, werte in gruppen.items():
            text += f"\n{self.wort(w)}: {', '.join(werte)}"
        return text

    def was_ist(self, bezug, nachbarn):
        name = self.name(bezug)
        zeilen = [self.satz(n["b"]) + "." for n in nachbarn
                  if n["richtung"] == "vor" and n["wort"] in (IST_EIN, BERUF)]
        hat_kategorie = bool(zeilen)
        zeilen += [self.rolle(n["b"]) + "." for n in nachbarn
                   if n["richtung"] == "rueck" and n["wort"] != GEHOERT_ZU]
        zeilen += [self.satz(n["b"]) + "." for n in nachbarn
                   if n["richtung"] == "vor" and n["wort"] == GEHOERT_ZU]
        if bezug["typ"] == INHABER_TYP:
            zeilen.insert(0, f"Das bist du: {bezug['bezeichnung']}.")
        bedeutung = json.loads(bezug["inhalt"]).get(BEDEUTUNG)
        if bedeutung:
            zeilen.insert(0, f"{name}: {bedeutung}  (so hast du es mir erklärt)")
            hat_kategorie = True
        if not zeilen:
            return (f"Ich weiß noch nicht, was {name} ist.\n"
                    f"Du kannst es mir sagen: {name} ist ein/eine …  (oder: merk dir {name})")
        if not hat_kategorie and bezug["typ"] == UNBESTIMMT:
            zeilen.append(f"Was {name} genau ist, weiß ich noch nicht "
                          f"(sag es mir so: {name} ist ein/eine …).")
        return "\n".join(zeilen)

    def zusammen(self, bezug, mit_fakten=True):
        """[TE] ab 1.7 (Regel 2): was über Zusammenführungen zu bezug bekannt ist.
        Bei "vermutet"/"bestätigt" auch, was über den anderen Eintrag im Speicher steht."""
        zeilen = []
        for zf, partner in self.a.zusammenfuehrungen(bezug["id"]):
            grund = json.loads(zf["inhalt"]).get("grund")
            namen = ", ".join(self.name(p) for p in partner)
            art = {VERMUTET: "Vermutlich dasselbe wie", BESTAETIGT: "Dasselbe wie",
                   WIDERLEGT: "Nicht dasselbe wie"}.get(zf["status"], f"{zf['status']}: dasselbe wie")
            zeilen.append(f"{art} {namen} ({zf['bezeichnung']}" + (f", Grund: {grund}" if grund else "") + ")")
            if mit_fakten and zf["status"] in (VERMUTET, BESTAETIGT):
                for p in partner:
                    for n in self.a.nachbarn(p["id"]):
                        zeilen.append(f"über {self.name(p)}: "
                                      + (self.satz(n["b"]) if n["richtung"] == "vor" or n["wort"] in EINGEBAUT
                                         else self.rolle(n["b"])))
        return zeilen

    def ueber(self, bezug, nachbarn):
        name = self.name(bezug)
        zeilen = []
        if bezug["typ"] == INHABER_TYP and bezug["bezeichnung"] != INHABER_PLATZHALTER:
            zeilen.append(f"Du heißt {bezug['bezeichnung']}.")
        bedeutung = json.loads(bezug["inhalt"]).get(BEDEUTUNG)
        if bedeutung:
            zeilen.append(f"Bedeutung: {bedeutung}  (so hast du es mir erklärt)")
        reihenfolge =([n for n in nachbarn if n["wort"] == IST_EIN and n["richtung"] == "vor"]
                       + [n for n in nachbarn if not (n["wort"] == IST_EIN and n["richtung"] == "vor")])
        for n in reihenfolge:
            zeilen.append((self.satz(n["b"]) if n["richtung"] == "vor" or n["wort"] in EINGEBAUT
                           else self.rolle(n["b"])) + self.herkunft(n["b"]) + self.zusatz(n["b"]))
        zeilen += self.zusammen(bezug)
        if not zeilen:
            return f"Über {name} steht außer dem Eintrag selbst noch nichts im Speicher."
        return f"Über {name} weiß ich:\n" + "\n".join(f"  - {z}" for z in zeilen)

    def wem(self, bezug, treffer, nachbarn):
        name = self.name(bezug)
        if treffer:
            return "\n".join(f"{name} gehört zu {self.name(e)}{self.status(b)}." for e, b in treffer)
        rollen = [n for n in nachbarn if n["richtung"] == "rueck" and n["wort"] not in EINGEBAUT]
        if rollen:
            return (f"Ein „gehört zu“ steht für {name} nicht im Speicher. Bekannt ist:\n"
                    + "\n".join(f"  - {self.rolle(n['b'])}" for n in rollen))
        return f"Wem {name} gehört, steht nicht im Speicher."

    def zugehoerig(self, a, bezug, zeilen):
        wer = "dir" if a["ziel"].lower() in ICH_WOERTER else self.name(bezug)
        if not zeilen:
            return f"Zu {wer} steht noch nichts im Speicher."
        text, i = [f"Zu {wer} gehört:"], 0
        while i < len(zeilen):
            tiefe, wort, e, b = zeilen[i]
            einzug = "  " * (tiefe + 1)
            if wort == GEHOERT_ZU:
                text.append(f"{einzug}- {self.name(e)}{self.status(b)}")
                i += 1
                continue
            werte, j = [self.name(e) + self.status(b)], i + 1
            while j < len(zeilen) and zeilen[j][0] == tiefe and zeilen[j][1] == wort:
                werte.append(self.name(zeilen[j][2]) + self.status(zeilen[j][3]))
                j += 1
            text.append(f"{einzug}{'  ' if tiefe else ''}{self.wort(wort)}: {', '.join(werte)}")
            i = j
        return "\n".join(text)

    def zusammenhang(self, bezug, liste):
        name = self.name(bezug)
        if not liste:
            return f"Mit {name} hängt noch nichts zusammen."
        text = [f"Mit {name} hängt zusammen:"]
        text += [f"  {self.satz(b)}" for stufe, knoten, b in liste if stufe == 1]
        ueber = []
        for stufe, knoten, b in liste:
            if stufe == 2 and knoten not in ueber:
                ueber.append(knoten)
        for knoten in ueber:
            text.append(f"  über {self.name(self.s.aktuell(knoten))}:")
            text += [f"    {self.satz(b)}" for stufe, k, b in liste if stufe == 2 and k == knoten]
        return "\n".join(text)

    def verlauf(self, bezug, ereignisse):
        text = [f"Verlauf von {self.name(bezug)} (älteste zuerst):"]
        for zeit, art, alt, neu in ereignisse:
            z = kurzzeit(zeit)
            if art == "angelegt":
                text.append(f"  {z}  angelegt: {alt['bezeichnung']}")
            elif art == "fassung":
                aenderungen = []
                if alt["bezeichnung"] != neu["bezeichnung"]:
                    aenderungen.append(f"Bezeichnung {alt['bezeichnung']} -> {neu['bezeichnung']}")
                ai, ni = json.loads(alt["inhalt"]), json.loads(neu["inhalt"])
                for f in sorted(set(ai) | set(ni)):
                    if ai.get(f) != ni.get(f):
                        aenderungen.append(f"{schoen(f)} {ai.get(f, '(leer)')} -> {ni.get(f, '(leer)')}")
                text.append(f"  {z}  geändert: " + ("; ".join(aenderungen) or "neue Fassung"))
            elif art == "neu":
                text.append(f"  {z}  neu: {self.satz(neu)}")
            elif all((b["von"], b["typ"], b["nach"]) == (neu["von"], neu["typ"], neu["nach"]) for b in alt):
                vorher = alt[-1]["vorher"] or alt[-1]["status"]
                text.append(f"  {z}  Zustand geändert: {self.satz(neu, False)}  ({vorher} -> {neu['status']})")
            else:
                text.append(f"  {z}  ersetzt: {'; '.join(self.satz(b, False) for b in alt)}"
                            f"  ->  {self.satz(neu)}")
        return "\n".join(text)

    @staticmethod
    def belege(zeilen, einzug="  "):
        """Belege (Evidenz): Zeitpunkt, dein Originalsatz, Wirkung und Quelle."""
        text = []
        for x in zeilen:
            verworfen = "" if x["status"] == BELEG_GUELTIG else f" [{x['status']}]"
            text.append(f"{einzug}{kurzzeit(x['zeitpunkt'])[:16]}  „{x['original']}“"
                        f"  – {x['art']} (Quelle: {x['quelle']}){verworfen}")
        return text


# =============================================================================
#  MODULE  (Luna = äußere Box; innen Module mit Eingang -> Verarbeitung -> Ausgang)
# =============================================================================
# Gesamtplan Punkt 4: Hierarchie organisiert (gilt_unter), Adresse identifiziert
# (adresse), Schnittstelle verbindet (S1 ... S9). Ein Modul muss vom anderen
# nur die Schnittstelle kennen, nicht dessen Innenleben (Punkt 15).
SCHNITTSTELLEN = {
    "S1": "Text – was du eintippst",
    "S2": "Absicht – was ein Satz will (Aussage, Frage, Befehl)",
    "S3": "Vorschlag – Bezugspunkt · Verbindung · Wert, noch nicht gespeichert",
    "S4": "Änderung am Bestand – Eintrag, Beziehung, Beleg",
    "S5": "Ergebnis – gefundene Einträge und Beziehungen",
    "S6": "Antwort – Sätze an dich",
    "S7": "Sprachauftrag – Anweisung und nötigster Kontext an das Sprachmodell",
    "S8": "Entscheidung – Rückfrage an dich und deine Antwort",
    "S9": "Werte – benannte Eingänge und Ausgänge eines Moduls (z. B. Entfernung, Fahrzeit)",
}


class Modul:
    """Beschreibung eines Moduls (Gesamtplan Punkt 3, 14 und 27). Die vier
    Eigenschaften Wichtigkeit, Abhängigkeiten, Ausfallrisiko und Ersetzbarkeit
    bleiben getrennt - sie werden nie zu einer Bewertung zusammengefasst.
    Ein Modul kann Untermodule haben (gilt_unter = Adresse des Obermoduls)."""

    def __init__(self, adresse, name, zweck, eingang, verarbeitung, ausgang,
                 braucht=(), nutzt=(), ersetzbar_durch="", dateien=(), wichtigkeit=3,
                 ausfallrisiko="", ersetzbarkeit="", gilt_unter="LUNA", ein=(), aus=(), extern=False):
        self.adresse, self.name, self.zweck = adresse, name, zweck
        self.eingang, self.verarbeitung, self.ausgang = eingang, verarbeitung, ausgang
        self.braucht, self.nutzt, self.dateien = list(braucht), list(nutzt), list(dateien)
        self.ersetzbar_durch = ersetzbar_durch
        self.wichtigkeit, self.ausfallrisiko, self.ersetzbarkeit = wichtigkeit, ausfallrisiko, ersetzbarkeit
        self.gilt_unter, self.ein, self.aus, self.extern = gilt_unter, list(ein), list(aus), extern

    @property
    def kurz(self):
        return self.adresse.split("/")[-1]


# [TE] Die Module dieser Version. Wichtigkeit: 1 = gering · 3 = wichtig · 5 = Kernfunktion
MODULE = [
    Modul("LUNA/M1", "Bedienoberfläche", "Eingabe, Ansicht und Entscheidung (Gesamtplan Punkt 11)",
          "Tastatur, Knöpfe", "zeigt an, nimmt Eingaben an", "Text an die TÜR",
          braucht=["LUNA/M2"], wichtigkeit=5, ausfallrisiko="gering", ein=["S1"], aus=["S1", "S8"],
          ersetzbarkeit="leicht (z. B. Konsole statt Fenster)",
          ersetzbar_durch="jede Oberfläche, die Text an die TÜR gibt und Antworten zeigt"),
    Modul("LUNA/M1.1", "Eingabe", "Mensch -> Oberfläche -> TÜR", "Tastatur", "Zeile annehmen",
          "Text", gilt_unter="LUNA/M1", braucht=["LUNA/M2"], wichtigkeit=5, ausfallrisiko="gering",
          ersetzbarkeit="leicht", ein=["S1"], aus=["S1"],
          ersetzbar_durch="z. B. später Spracheingabe (noch nicht in Version 1)"),
    Modul("LUNA/M1.2", "Ansicht (Übersicht)", "Bestand -> Aufbereitung -> Oberfläche -> Mensch",
          "Speicher, Module", "zählen, kurz aufbereiten (liest nur)", "Übersicht rechts im Fenster",
          gilt_unter="LUNA/M1", braucht=["LUNA/M3"], nutzt=["LUNA/M9"], wichtigkeit=2,
          ausfallrisiko="gering (nur Anzeige)", ersetzbarkeit="leicht (z. B. späteres Dashboard)",
          ein=["S5"], aus=["S6"]),
    Modul("LUNA/M1.3", "Entscheidung (Knöpfe)", "TÜR -> Oberfläche -> Mensch -> TÜR",
          "Rückfrage der TÜR", "passende Knöpfe zeigen (ja/nein/…)", "deine Antwort an die TÜR",
          gilt_unter="LUNA/M1", braucht=["LUNA/M2"], wichtigkeit=3, ausfallrisiko="gering",
          ersetzbarkeit="leicht (Antwort kann man auch tippen)", ein=["S8"], aus=["S8"]),
    Modul("LUNA/M2", "TÜR", "prüft, fragt nach, trennt Vorschlag vom Bestand (Superverbindungspunkt)",
          "Absichten, Vorschläge", "Vorgangsart, Lücken, Prüfen, Vorlegen", "Änderungen am Speicher",
          braucht=["LUNA/M3", "LUNA/M4", "LUNA/M5", "LUNA/M6"], nutzt=["LUNA/M7", "LUNA/M8", "LUNA/M9"],
          wichtigkeit=5, ausfallrisiko="gering", ersetzbarkeit="schwer (Kern der Regeln)",
          ein=["S2", "S3", "S8"], aus=["S4", "S6", "S8"], ersetzbar_durch="keins"),
    Modul("LUNA/M2.1", "Vorgangsart erkennen", "Aussage, Frage, Befehl, Modul oder Plaudern?",
          "Absicht", "feste Formen zuerst, dann Module, dann Sprachzentrum", "Weg durch die TÜR",
          gilt_unter="LUNA/M2", braucht=["LUNA/M5"], nutzt=["LUNA/M7", "LUNA/M9"], wichtigkeit=5,
          ausfallrisiko="gering", ersetzbarkeit="mittel", ein=["S2"], aus=["S2"]),
    Modul("LUNA/M2.2", "Lücken und Rückfragen", "fehlende Angaben erkennen, nachfragen statt raten",
          "Vorgang mit Lücke", "Rückfrage stellen, Antwort prüfen", "vollständiger Vorgang",
          gilt_unter="LUNA/M2", nutzt=["LUNA/M1.3"], wichtigkeit=5, ausfallrisiko="gering",
          ersetzbarkeit="schwer", ein=["S2"], aus=["S8"]),
    Modul("LUNA/M2.3", "Prüfen", "steht es schon da? anderer Wert? Widerspruch? Schutzregel; "
          "Vorschläge des Sprachzentrums gegen Erfundenes prüfen", "Vorgang", "Vergleich mit dem Bestand",
          "Prüfergebnis", gilt_unter="LUNA/M2", braucht=["LUNA/M4"], wichtigkeit=5, ausfallrisiko="gering",
          ersetzbarkeit="schwer", ein=["S3"], aus=["S3"]),
    Modul("LUNA/M2.4", "Vorlegen und Festschreiben", "Vorschlag zeigen, nach deinem „ja“ speichern "
          "(mit Beleg)", "geprüfter Vorschlag", "vorlegen, Entscheidung abwarten", "Änderung am Speicher",
          gilt_unter="LUNA/M2", braucht=["LUNA/M3"], nutzt=["LUNA/M1.3"], wichtigkeit=5,
          ausfallrisiko="gering", ersetzbarkeit="schwer", ein=["S3", "S8"], aus=["S4"]),
    Modul("LUNA/M3", "Speicher", "langfristiger Wissensbestand (Gesamtplan Punkt 7-9)",
          "Änderungen von der TÜR", "speichert, nichts wird überschrieben", "Einträge für den Abruf",
          braucht=["LUNA/M3.1", "LUNA/M3.2"], dateien=[SPEICHER_DATEI], wichtigkeit=5,
          ausfallrisiko="gering (lokale Datei, Schattenkopien beim Start)",
          ersetzbarkeit="mittel (andere Datenbank mit gleicher Schnittstelle)", ein=["S4"], aus=["S5"]),
    Modul("LUNA/M3.1", "Bezugspunkte", "Einträge mit allen Fassungen (Änderungseinträge)",
          "neuer Eintrag / neue Fassung", "alte Fassung bleibt „veraltet“", "Eintrag", gilt_unter="LUNA/M3",
          wichtigkeit=5, ausfallrisiko="gering", ersetzbarkeit="mittel", ein=["S4"], aus=["S5"]),
    Modul("LUNA/M3.2", "Beziehungen", "Bezugspunkt -> Verbindung -> Bezugspunkt, mit Zustand",
          "neue Beziehung", "Zustand: bestätigt, vermutet, widerlegt, veraltet …", "Beziehung",
          gilt_unter="LUNA/M3", braucht=["LUNA/M3.1"], wichtigkeit=5, ausfallrisiko="gering",
          ersetzbarkeit="mittel", ein=["S4"], aus=["S5"]),
    Modul("LUNA/M3.3", "Belege (Evidenz)", "dein Originalsatz und was er bewirkt hat",
          "Originalsatz + Wirkung", "bestätigt, ergänzt, präzisiert, widerspricht, macht veraltet",
          "„Woher weißt du das?“", gilt_unter="LUNA/M3", wichtigkeit=3, ausfallrisiko="gering",
          ersetzbarkeit="mittel", ein=["S4"], aus=["S5"]),
    Modul("LUNA/M3.4", "Schattenkopien", "technische Sicherung (Backup) beim Start",
          "Speicherdatei", "kopieren, wenn sich etwas geändert hat; die neuesten "
          f"{SCHATTENKOPIEN} bleiben", "Datei im Ordner Schattenkopien", gilt_unter="LUNA/M3",
          dateien=[ORDNER_SCHATTEN + "\\luna-*.db"], wichtigkeit=3,
          ausfallrisiko="gering (fehlt sie, läuft Luna weiter - nur ohne Sicherung)",
          ersetzbarkeit="leicht (jede Sicherung der Datei luna.db)"),
    Modul("LUNA/M4", "Abruf", "findet Bezugspunkt, Beziehung und verbundene Knoten",
          "Frage/Ziel", "Bezugspunkt -> Beziehung -> Knoten", "Ergebnis",
          braucht=["LUNA/M3"], wichtigkeit=5, ausfallrisiko="gering", ersetzbarkeit="mittel",
          ein=["S2"], aus=["S5"]),
    Modul("LUNA/M5", "Verstehen (feste Formen)", "erkennt feste Satzformen sicher",
          "Satz", "Satzformen", "Absicht", wichtigkeit=4, ausfallrisiko="gering",
          ersetzbarkeit="leicht", ein=["S1"], aus=["S2"],
          ersetzbar_durch="Sprachzentrum (teilweise - dann nur als Vorschlag mit Rückfrage)"),
    Modul("LUNA/M6", "Formulieren (feste Sätze)", "macht aus dem Ergebnis einen Satz, erfindet nichts",
          "Ergebnis", "feste Sätze", "Antwort", braucht=["LUNA/M3", "LUNA/M4"],
          wichtigkeit=4, ausfallrisiko="gering", ersetzbarkeit="mittel", ein=["S5"], aus=["S6"],
          ersetzbar_durch="Sprachzentrum - aber nicht für Tatsachen (in der Probe hat es erfunden)"),
    Modul("LUNA/M7", "Sprachzentrum", "versteht freie Sätze (Vorschlag) und plaudert",
          "Auftrag vom Kontext", "lokales Sprachmodell (llama.cpp)", "Vorschlag oder Plauder-Antwort",
          braucht=["LUNA/M7.1", "LUNA/M7.2"], wichtigkeit=3,
          ausfallrisiko="mittel (langsam auf schwachem PC, macht Fehler)",
          ersetzbarkeit="leicht (andere Modelldatei in den Ordner 'modell')", ein=["S7"], aus=["S3", "S6"],
          ersetzbar_durch="jedes lokale Sprachmodell im GGUF-Format (ggf. CHAT_FORMAT anpassen)"),
    Modul("LUNA/M7.1", "Rechenteil", "rechnet das Sprachmodell (nur auf diesem PC, 127.0.0.1)",
          "Anfrage", "llama-server", "Text", gilt_unter="LUNA/M7",
          dateien=[ORDNER_RECHENTEIL + "\\llama-server.exe"], wichtigkeit=3,
          ausfallrisiko="mittel (fehlt der Ordner, ist das Sprachzentrum aus)",
          ersetzbarkeit="leicht (neuere llama.cpp-Version)", ein=["S7"], aus=["S3", "S6"]),
    Modul("LUNA/M7.2", "Modell", "das Sprachmodell selbst", "–", "–", "–", gilt_unter="LUNA/M7",
          dateien=[ORDNER_MODELL + "\\*.gguf"], wichtigkeit=3, ausfallrisiko="gering",
          ersetzbarkeit="leicht (andere GGUF-Datei)"),
    Modul("LUNA/M8", "Kontext", "gibt dem Sprachzentrum nur das Nötige (Kontext ist nicht Erinnerung)",
          "Satz, Name, kurzer Gesprächsverlauf", "so wenig wie nötig", "Auftrag an das Sprachzentrum",
          braucht=["LUNA/M3", "LUNA/M4"], nutzt=["LUNA/M7"], wichtigkeit=2,
          ausfallrisiko="gering", ersetzbarkeit="leicht", ein=["S5"], aus=["S7"]),
    Modul("LUNA/M9", "Modulverwaltung", "nimmt weitere Module aus dem Ordner 'module' auf "
          "(Gesamtplan Punkt 27) - erst nach deinem „ja“", "Dateien im Ordner 'module'",
          "Beschreibung lesen (ohne Ausführen), nach „ja“ einschalten", "eingeschaltete Module",
          nutzt=["LUNA/M2"], dateien=[ORDNER_MODULE + "\\*.py"], wichtigkeit=2,
          ausfallrisiko="gering (ein fehlerhaftes Modul wird ausgeschaltet, Luna läuft weiter)",
          ersetzbarkeit="mittel", ein=["S9"], aus=["S9"]),
    Modul("LUNA/M10", "Vorlesen und Diktat", "Textdateien vorlesen und Diktate als Textdatei ablegen (Plan J)",
          "Textdatei im Ordner 'texte' / deine Eingabe", "Windows-Stimme (offline) · Datei hinten anhängen",
          "Sprache · Textdatei", braucht=["LUNA/M1"], dateien=[ORDNER_TEXTE + "\\*.txt"], wichtigkeit=2,
          ausfallrisiko="gering (ohne Windows-Stimme kein Vorlesen, Luna läuft weiter)",
          ersetzbarkeit="leicht (andere Stimme oder Sprachausgabe)", ein=["S1"], aus=["S6"],
          ersetzbar_durch="jede Sprachausgabe, die Text vorliest"),
    Modul("LUNA/M1.4", "Spracheingabe (lokal)", "Mensch spricht -> Text ins Eingabefeld (Plan G)",
          "Mikrofon", "Vosk mit deutschem Modell, offline", "Text im Eingabefeld (Beleg: diktiert)",
          gilt_unter="LUNA/M1", braucht=["LUNA/M1.1"], dateien=[ORDNER_SPRACHE + "\\libvosk.dll",
                                                                ORDNER_SPRACHE + "\\" + ORDNER_SPRACHMODELL],
          wichtigkeit=2, ausfallrisiko="gering (ohne Mikrofon oder Modell: tippen geht immer)",
          ersetzbarkeit="leicht (anderes Vosk-Modell oder Win+H)", ein=["S1"], aus=["S1"],
          ersetzbar_durch="jede Spracherkennung, die Text liefert"),
    Modul("LUNA/M2.5", "Regelbox und Prüfstelle", "deine Regeln als Daten (U–B–U); prüft vor dem Weitergeben "
          "nur die passenden Regeln, zeigt Widersprüche und Kreise (Plan A + M)", "Regeln im Speicher, Bereiche, Boxen",
          "Box in Box prüfen, strengere Regel gilt, ohne Regel zählt der Bereich",
          "nur mit ja · nie · bleibt drin (mit Begründung)", gilt_unter="LUNA/M2",
          braucht=["LUNA/M3", "LUNA/M4"], wichtigkeit=5, ausfallrisiko="gering",
          ersetzbarkeit="schwer (Kern der Kontrolle)", ein=["S5"], aus=["S6", "S8"]),
    Modul("LUNA/M11", "Ausgang", "einmalige Freigabe: Kopie für außen (Facebook …) – Luna bleibt offline",
          "Foto oder Text + Ziel", "erst Prüfstelle, dann dein „ja“, dann Kopie; „brauche ich nicht mehr“ löscht "
          "die Kopie", "Kopie im Ordner 'ausgang' + Vermerk (was, wann, an wen)", braucht=["LUNA/M2.5"],
          dateien=[ORDNER_AUSGANG + "\\<Ziel>\\…"], wichtigkeit=3,
          ausfallrisiko="gering (fehlt etwas, geht nichts raus)", ersetzbarkeit="leicht", ein=["S1"], aus=["S6"]),
    Modul("LUNA/M12", "Lernen aus Texten", "liest deine Texte mit festen und gelernten Satzformen (ohne "
          "Sprachzentrum) und legt Vorschläge in die Prüfliste – du sagst je Punkt gut oder nicht gut",
          "Textdatei im Ordner 'texte'", "Satz für Satz verstehen, prüfen (schon bekannt?), vorlegen; "
          "Unverstandenes in die Erklär-Liste", "Prüfliste · Erklär-Liste · nach deinem „gut“ Beziehungen mit Beleg",
          braucht=["LUNA/M2", "LUNA/M5", "LUNA/M10"], dateien=[ORDNER_TEXTE + "\\*.txt", EINSTELLUNGEN_DATEI],
          wichtigkeit=3, ausfallrisiko="gering (ohne sie lernt Luna wie bisher Satz für Satz)",
          ersetzbarkeit="leicht", ein=["S1"], aus=["S3", "S8"]),
    Modul("LUNA/M1.5", "Universum", "dein Beziehungsnetz als Bild – ein Punkt in der Mitte, Ringe drumherum "
          "(rechts unter der Übersicht; anklicken = groß)", "Speicher (liest nur)",
          "Nachbarn Ring für Ring sammeln, rund anordnen",
          "Bild im Fenster – Klick holt einen Punkt in die Mitte", gilt_unter="LUNA/M1", braucht=["LUNA/M3"],
          wichtigkeit=2, ausfallrisiko="gering (nur Anzeige)", ersetzbarkeit="leicht", ein=["S5"], aus=["S6"]),
]


def alle_module(verwaltung=None):
    """Die inneren Module und - falls vorhanden - die aus dem Ordner 'module'."""
    return MODULE + (verwaltung.als_module() if verwaltung is not None else [])


def modul(text, verwaltung=None):
    """Modul über Adresse, Nummer oder Namen finden."""
    t = text.strip().lower()
    liste = alle_module(verwaltung)
    for m in liste:
        if t in (m.adresse.lower(), m.kurz.lower(), m.name.lower()):
            return m
    for m in liste:
        if m.name.lower().startswith(t) or t in m.name.lower():
            return m
    return None


def betroffen(adresse, verwaltung=None):
    """Welche Module fallen aus (braucht / Untermodul) oder sind eingeschränkt
    (nutzt / Obermodul), wenn dieses Modul ausfällt - auch über mehrere Stufen."""
    liste = alle_module(verwaltung)
    nach_adresse = {m.adresse: m for m in liste}
    aus, offen = [], [adresse]
    while offen:
        a = offen.pop()
        for m in liste:
            if m.adresse != adresse and m.adresse not in aus and (a in m.braucht or m.gilt_unter == a):
                aus.append(m.adresse)
                offen.append(m.adresse)
    eingeschraenkt = [m.adresse for m in liste if m.adresse != adresse and m.adresse not in aus
                      and (adresse in m.nutzt or any(x in m.nutzt for x in aus))]
    oben = nach_adresse[adresse].gilt_unter if adresse in nach_adresse else None
    while oben in nach_adresse:                  # ein Teil fehlt -> das Obermodul ist eingeschränkt
        if oben not in aus and oben not in eingeschraenkt:
            eingeschraenkt.append(oben)
        oben = nach_adresse[oben].gilt_unter
    return aus, eingeschraenkt


def genutzt_von(adresse, verwaltung=None):
    return [m.adresse for m in alle_module(verwaltung) if adresse in m.braucht or adresse in m.nutzt]


# =============================================================================
#  MODULVERWALTUNG  (Modul M9: weitere Module aus dem Ordner 'module')
# =============================================================================
class Modulverwaltung:
    """Gesamtplan Punkt 27: spätere Module anschließen, ohne Luna neu zu
    programmieren. Jede Datei module\\*.py beschreibt sich mit MODUL = {...}
    und liefert die Schnittstelle S9:
        verstehe(satz)      -> Eingang (dict) oder None, wenn der Satz nicht passt
        verarbeite(eingang) -> Ausgang (dict)
        antwort(ausgang)    -> Satz für dich
        aus_auftrag(felder) -> Eingang oder None   (freiwillig: Anschluss an Aufträge)
        ergaenze(eingang, antwort) -> Eingang oder None   (freiwillig, ab 1.4: Antwort
                            auf eine Rückfrage; Ausgang mit "fehlt" = das Modul fragt nach)
    [TE] Kontrolliert (Punkt 20): Vor dem Einschalten liest Luna nur die
    Beschreibung, ohne den Code auszuführen. Eingeschaltet wird erst nach
    deinem "ja"; ändert sich die Datei, ist das Modul wieder aus."""

    PFLICHT = ("adresse", "name", "zweck", "eingang", "verarbeitung", "ausgang",
               "wichtigkeit", "ausfallrisiko", "ersetzbarkeit")

    def __init__(self, ordner, laden=None, speichern=None):
        self.ordner = ordner
        self.laden = laden or (lambda: {})
        self.speichern = speichern or (lambda daten: None)
        self.gefunden = []
        self.suchen()

    def suchen(self):
        self.gefunden = []
        if not self.ordner or not os.path.isdir(self.ordner):
            return
        gemerkt = self.laden().get("module", {})
        for datei in sorted(os.listdir(self.ordner)):
            if not datei.endswith(".py") or datei.startswith("_"):
                continue
            pfad = os.path.join(self.ordner, datei)
            eintrag = {"datei": datei, "pfad": pfad, "code": None, "grund": "", "beschreibung": {}}
            try:
                daten = self._lesen(eintrag)
            except Exception as fehler:
                eintrag.update(zustand="fehler", grund=f"Beschreibung nicht lesbar: {fehler}")
                self.gefunden.append(eintrag)
                continue
            merk = gemerkt.get(datei, {})
            if merk.get("aktiv") and merk.get("sha256") == eintrag["sha256"]:
                self._laden(eintrag, daten)
            elif merk.get("aktiv"):
                eintrag.update(zustand="geändert", grund="Datei wurde geändert - bitte neu einschalten")
            else:
                eintrag["zustand"] = "aus" if datei in gemerkt else "neu"
            self.gefunden.append(eintrag)

    def _lesen(self, eintrag):
        """Datei lesen, Prüfsumme bilden, Beschreibung lesen (ohne Ausführen)."""
        with open(eintrag["pfad"], "rb") as f:
            daten = f.read()
        eintrag["sha256"] = hashlib.sha256(daten).hexdigest()
        eintrag["beschreibung"] = {}
        eintrag["beschreibung"] = self._beschreibung_lesen(daten.decode("utf-8"))
        return daten

    def _beschreibung_lesen(self, quelltext):
        """MODUL = {...} lesen, ohne die Datei auszuführen."""
        for knoten in ast.parse(quelltext).body:
            if isinstance(knoten, ast.Assign) and any(isinstance(z, ast.Name) and z.id == "MODUL"
                                                      for z in knoten.targets):
                beschreibung = ast.literal_eval(knoten.value)
                if not isinstance(beschreibung, dict):
                    raise ValueError("MODUL muss ein Wörterbuch {...} sein")
                fehlt = [k for k in self.PFLICHT if k not in beschreibung]
                if fehlt:
                    raise ValueError("es fehlt: " + ", ".join(fehlt))
                falsch = [k for k in self.PFLICHT if k != "wichtigkeit" and not isinstance(beschreibung[k], str)]
                falsch += [k for k in ("braucht", "nutzt", "beispiele", "liest") if k in beschreibung and not (
                    isinstance(beschreibung[k], (list, tuple)) and all(isinstance(x, str) for x in beschreibung[k]))]
                if not isinstance(beschreibung["wichtigkeit"], int) or not 1 <= beschreibung["wichtigkeit"] <= 5:
                    falsch.append("wichtigkeit (1-5)")
                if "ersetzbar_durch" in beschreibung and not isinstance(beschreibung["ersetzbar_durch"], str):
                    falsch.append("ersetzbar_durch")
                if falsch:
                    raise ValueError("falsche Angaben: " + ", ".join(falsch))
                adresse = str(beschreibung["adresse"])
                vergeben = [m.adresse for m in MODULE] + [e["beschreibung"].get("adresse")
                                                          for e in self.gefunden]
                if not adresse.startswith("LUNA/") or adresse in vergeben:
                    raise ValueError("die Adresse muss mit LUNA/ beginnen und noch frei sein")
                return beschreibung
        raise ValueError("keine Beschreibung MODUL = {...} gefunden")

    def _laden(self, eintrag, daten):
        """[TE] Genau die Bytes ausführen, deren Prüfsumme gemerkt ist."""
        try:
            code = types.ModuleType("luna_modul_" + re.sub(r"\W", "_", eintrag["datei"][:-3]))
            code.__file__ = eintrag["pfad"]
            exec(compile(daten, eintrag["pfad"], "exec"), code.__dict__)
            for funktion in ("verstehe", "verarbeite", "antwort"):
                if not callable(getattr(code, funktion, None)):
                    raise ValueError(f"die Funktion {funktion}() fehlt")
            eintrag.update(code=code, zustand="an", grund="")
            return True
        except (Exception, SystemExit) as fehler:      # [TE] ein Modul darf Luna nie beenden
            eintrag.update(code=None, zustand="fehler", grund=str(fehler) or type(fehler).__name__)
            return False

    def _merken(self, eintrag, aktiv):
        daten = self.laden()
        daten.setdefault("module", {})[eintrag["datei"]] = {"sha256": eintrag.get("sha256"), "aktiv": aktiv}
        self.speichern(daten)

    def einschalten(self, eintrag, sha256=None):
        """Nur einschalten, wenn die Datei noch genau die ist, die du gesehen hast."""
        try:
            daten = self._lesen(eintrag)
        except Exception as fehler:
            eintrag.update(code=None, zustand="fehler", grund=f"Beschreibung nicht lesbar: {fehler}")
            return False
        if sha256 is not None and eintrag["sha256"] != sha256:
            eintrag.update(code=None, zustand="geändert", grund="Datei wurde gerade geändert - bitte neu einschalten")
            return False
        if self._laden(eintrag, daten):
            self._merken(eintrag, True)
            return True
        return False

    def ausschalten(self, eintrag):
        eintrag.update(code=None, zustand="aus", grund="")
        self._merken(eintrag, False)

    def finde(self, text):
        t = text.strip().lower()
        for e in self.gefunden:
            b = e["beschreibung"]
            namen = [e["datei"].lower(), e["datei"][:-3].lower(), str(b.get("name", "")).lower(),
                     str(b.get("adresse", "")).lower(), str(b.get("adresse", "")).split("/")[-1].lower()]
            if t in namen or any(n.startswith(t) for n in namen if n):
                return e
        return None

    def aktive(self):
        return [e for e in self.gefunden if e.get("zustand") == "an"]

    def neue(self):
        return [e for e in self.gefunden if e.get("zustand") in ("neu", "geändert")]

    @staticmethod
    def name(eintrag):
        return eintrag["beschreibung"].get("name") or eintrag["datei"]

    def als_module(self):
        liste = []
        for e in self.gefunden:
            b = e["beschreibung"]
            if not b:
                continue
            liste.append(Modul(b["adresse"], b["name"], b["zweck"], b["eingang"], b["verarbeitung"],
                               b["ausgang"], braucht=b.get("braucht", ()), nutzt=b.get("nutzt", ()),
                               ersetzbar_durch=b.get("ersetzbar_durch", ""),
                               dateien=[ORDNER_MODULE + "\\" + e["datei"]], wichtigkeit=b["wichtigkeit"],
                               ausfallrisiko=b["ausfallrisiko"], ersetzbarkeit=b["ersetzbarkeit"],
                               gilt_unter="LUNA/M9", ein=["S9"], aus=["S9"], extern=True))
        return liste

    ANZEIGE = {"an": "an", "aus": "aus", "neu": "aus (neu gefunden)", "geändert": "aus (Datei geändert)",
               "fehler": "Fehler"}

    def zustand_text(self, eintrag):
        text = self.ANZEIGE.get(eintrag.get("zustand"), eintrag.get("zustand") or "?")
        return text + (f": {eintrag['grund']}" if eintrag.get("zustand") == "fehler" and eintrag.get("grund") else "")

    def zustand(self, adresse):
        for e in self.gefunden:
            if e["beschreibung"].get("adresse") == adresse:
                return self.zustand_text(e)
        return None

    def bearbeite(self, satz):
        """Satz an die eingeschalteten Module geben. Liefert (eintrag, antwort, offen)
        des ersten Moduls, das den Satz versteht, sonst (None, None, None).
        offen = Eingang, dem noch etwas fehlt (das Modul fragt nach), sonst None."""
        for e in self.aktive():
            try:
                eingang = e["code"].verstehe(satz)
                if not eingang:
                    continue
                return (e,) + self._rechnen(e, eingang)
            except (Exception, SystemExit) as fehler:   # [TE] Ausfall eines Moduls: Luna läuft weiter
                return e, self._ausfall(e, fehler), None
        return None, None, None

    # ---------------------- Rechte (ab 1.8, Blaupause Regel 8) ----------------------
    @staticmethod
    def lesbar(e, felder):
        """Lesen: ein Modul bekommt nur die Auftragsfelder, die es in "liest" nennt.
        [TE] Ohne Angabe (Module vor 1.8) alle - "zeige rechte" weist darauf hin."""
        liest = e["beschreibung"].get("liest")
        if liest is None:
            return dict(felder)
        return {k: v for k, v in felder.items() if k in liest}

    def darf_weitergeben(self, von, an):
        """Weitergeben: nur an Module, die du freigegeben hast (Adressen)."""
        return an in self.laden().get("weitergeben", {}).get(von, [])

    def weitergeben_setzen(self, von, an, erlaubt):
        daten = self.laden()
        ziele = set(daten.setdefault("weitergeben", {}).get(von, []))
        ziele = ziele | {an} if erlaubt else ziele - {an}
        daten["weitergeben"][von] = sorted(ziele)
        self.speichern(daten)

    def ergaenze(self, e, eingang, text):
        """[TE] ab 1.4: deine Antwort auf die Rückfrage eines Moduls. Liefert
        (antwort, offen) oder (None, None), wenn das Modul die Antwort nicht versteht."""
        if e.get("zustand") != "an":
            return f"Das Modul {self.name(e)} ist nicht mehr eingeschaltet.", None
        try:
            neu = e["code"].ergaenze(dict(eingang), text)
            return self._rechnen(e, neu) if neu else (None, None)
        except (Exception, SystemExit) as fehler:
            return self._ausfall(e, fehler), None

    @staticmethod
    def _rechnen(e, eingang):
        ausgang = e["code"].verarbeite(eingang)
        fragt = isinstance(ausgang, dict) and ausgang.get("fehlt") and callable(getattr(e["code"], "ergaenze", None))
        return str(e["code"].antwort(ausgang)), (eingang if fragt else None)

    def _ausfall(self, e, fehler):
        e.update(code=None, zustand="fehler", grund=str(fehler) or type(fehler).__name__)
        return (f"Das Modul {self.name(e)} hatte einen Fehler ({fehler}). "
                "Ich habe es bis zum nächsten Start ausgeschaltet.")

    def fuer_auftrag(self, felder):
        """Aufträge an Module weitergeben, die das können (z. B. Fahrtzeit).
        Liefert [(modulname, antwort)] - wird angezeigt, nicht gespeichert."""
        ergebnis = []
        for e in self.aktive():
            funktion = getattr(e["code"], "aus_auftrag", None)
            if not callable(funktion):
                continue
            try:
                eingang = funktion(self.lesbar(e, felder))
                if eingang:
                    ergebnis.append((self.name(e), str(e["code"].antwort(e["code"].verarbeite(eingang)))))
            except (Exception, SystemExit):
                continue
        return ergebnis


# =============================================================================
#  KONTEXT  (Modul M8: so wenig wie nötig an das Sprachzentrum)
# =============================================================================
class Kontext:
    """Das Sprachzentrum ist nicht der Speicher. Es bekommt pro Aufgabe nur,
    was es braucht (Gesamtplan Punkt 17 und 23)."""

    # [TE] Beispiele für das Verstehen - in der Probe brachten sie die besten Ergebnisse
    BEISPIELE = [("Mein Hund heißt Bello.", "ich | Hund | Bello"),
                 ("Mein Spitzname ist Denni.", "ich | Spitzname | Denni"),
                 ("Die Website von GroTeck ist GroTeck.de.", "GroTeck | Website | GroTeck.de"),
                 ("Ich habe einen Kater namens Felix.", "ich | Kater | Felix")]
    GRAMMATIK = 'root ::= teil " | " teil " | " teil\nteil ::= [^|\\n]+'

    def __init__(self, speicher, abruf):
        self.s, self.a = speicher, abruf

    def rufname(self):
        """Nur der Name, sonst nichts über dich."""
        ich = self.s.inhaber()
        if ich is None or ich["bezeichnung"] == INHABER_PLATZHALTER:
            return None
        spitznamen = [e["bezeichnung"] for e, b in self.a.namen(ich["id"])]
        return spitznamen[0] if spitznamen else ich["bezeichnung"].split()[0]

    def fuer_verstehen(self, satz):
        system = ("Zerlege den Satz in: Bezugspunkt | Verbindung | Wert. "
                  "Antworte nur mit dieser einen Zeile.")
        return system, self.BEISPIELE, satz, self.GRAMMATIK

    def vorwaermen(self):
        """[TE] Die festen Anfänge der beiden Aufträge schon beim Start einmal
        rechnen lassen - sonst dauert die erste echte Antwort sehr lange."""
        system, beispiele, satz, grammatik = self.fuer_verstehen("Meine Tante heißt Erna.")
        plaudern_system, verlauf, frage = self.fuer_plaudern([], "Hallo!")
        return [(system, beispiele, satz, grammatik, PLATZ_VERSTEHEN),
                (plaudern_system, verlauf, frage, None, PLATZ_PLAUDERN)]

    def fuer_plaudern(self, verlauf, satz):
        name = self.rufname()
        wer = name or "deinem Gegenüber"
        system = (f"Du bist {KI_NAME}, eine freundliche KI auf dem PC von {wer}. "
                  "Antworte kurz in ein bis zwei Sätzen auf Deutsch. "
                  f"Du weißt über {wer} nur den Namen. Erfinde keine Tatsachen.")
        return system, verlauf[-2:], satz


# =============================================================================
#  SPRACHZENTRUM  [LLM-STELLE]  (Modul M7: lokales Sprachmodell über llama.cpp)
# =============================================================================
class Sprachzentrum:
    """Startet llama-server.exe aus dem Ordner 'rechenteil' mit der Modelldatei
    aus 'modell' - nur auf diesem PC (127.0.0.1), ohne Internet.
    Schnittstelle: status · starten() · beenden() · bereit() · ergaenze(...)
    Ein anderes Modell = andere Datei in 'modell' (ggf. CHAT_FORMAT anpassen)."""

    def __init__(self, ordner):
        self.ordner = ordner
        name = "llama-server.exe" if os.name == "nt" else "llama-server"
        self.server = os.path.join(ordner, ORDNER_RECHENTEIL, name)
        modelle = []
        if os.path.isdir(os.path.join(ordner, ORDNER_MODELL)):
            modelle = sorted(d for d in os.listdir(os.path.join(ordner, ORDNER_MODELL))
                             if d.lower().endswith(".gguf"))
        self.modell = os.path.join(ordner, ORDNER_MODELL, modelle[0]) if modelle else None
        self.status, self.grund = "aus", ""
        self.prozess, self.adresse, self._job = None, None, None
        self.vorwaerm_auftraege, self.vorwaermen_laeuft = [], False

    def text(self):
        if self.status == "bereit":
            return "bereit"
        if self.status == "lädt":
            return "wärmt vor …" if self.vorwaermen_laeuft else "startet …"
        return f"aus ({self.grund})" if self.grund else "aus"

    def bereit(self):
        return self.status == "bereit"

    def starten(self, vorwaermen=()):
        """Im Hintergrund starten; das Fenster wartet nicht darauf.
        vorwaermen = Aufträge, die vor "bereit" einmal gerechnet werden."""
        self.vorwaerm_auftraege = list(vorwaermen)
        if not os.path.exists(self.server):
            self.grund = f"Ordner '{ORDNER_RECHENTEIL}' fehlt"
            return
        if not self.modell:
            self.grund = f"keine Modelldatei im Ordner '{ORDNER_MODELL}'"
            return
        self.status, self.grund = "lädt", ""
        threading.Thread(target=self._starten, daemon=True).start()

    def _starten(self):
        try:
            with socket.socket() as s:                       # [TE] freien Anschluss suchen
                s.bind(("127.0.0.1", 0))
                anschluss = s.getsockname()[1]
            self.adresse = f"http://127.0.0.1:{anschluss}"
            log = open(os.path.join(self.ordner, "sprachzentrum-log.txt"), "w",
                       encoding="utf-8", errors="replace")
            self.prozess = subprocess.Popen(
                [self.server, "-m", self.modell, "-c", str(SPRACHZENTRUM_KONTEXT),
                 "-t", str(os.cpu_count() or 2), "-np", "2",   # [TE] 2 Plätze: Verstehen + Plaudern
                 "--host", "127.0.0.1", "--port", str(anschluss)],
                stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            self._an_luna_binden()
            start = time.time()
            while time.time() - start < SPRACHZENTRUM_LADEZEIT:
                if self.prozess.poll() is not None:
                    self.status, self.grund = "aus", "Rechenteil hat sich beendet (siehe sprachzentrum-log.txt)"
                    return
                try:
                    if self._anfrage("/health", zeit=5).get("status") == "ok":
                        self._vorwaermen()
                        self.status = "bereit"
                        return
                except Exception:
                    pass
                time.sleep(1)
            self.status, self.grund = "aus", "Laden dauerte zu lange"
            self.beenden()
        except Exception as fehler:
            self.status, self.grund = "aus", f"Start fehlgeschlagen: {fehler}"

    def _vorwaermen(self):
        self.vorwaermen_laeuft = True
        for system, verlauf, frage, grammatik, platz in self.vorwaerm_auftraege:
            try:
                self.ergaenze(system, verlauf, frage, 1, 0.0, grammatik, platz)
            except Exception:
                pass                                       # dann eben ohne Vorwärmen
        self.vorwaermen_laeuft = False

    def _an_luna_binden(self):
        """[TE] Windows: Rechenteil an Luna koppeln - endet Luna (auch bei einem
        Absturz), endet der Rechenteil mit. Sonst bliebe er unsichtbar im Speicher."""
        if os.name != "nt" or self.prozess is None:
            return
        try:
            import ctypes
            from ctypes import wintypes
            k = ctypes.windll.kernel32
            k.CreateJobObjectW.restype = wintypes.HANDLE
            job = k.CreateJobObjectW(None, None)

            class Grenzen(ctypes.Structure):
                _fields_ = [("a", ctypes.c_int64), ("b", ctypes.c_int64), ("flags", wintypes.DWORD),
                            ("c", ctypes.c_size_t), ("d", ctypes.c_size_t), ("e", wintypes.DWORD),
                            ("f", ctypes.c_size_t), ("g", wintypes.DWORD), ("h", wintypes.DWORD)]

            class Erweitert(ctypes.Structure):
                _fields_ = [("basis", Grenzen), ("io", ctypes.c_uint64 * 6),
                            ("p1", ctypes.c_size_t), ("p2", ctypes.c_size_t),
                            ("p3", ctypes.c_size_t), ("p4", ctypes.c_size_t)]
            info = Erweitert()
            info.basis.flags = 0x2000                      # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
            k.SetInformationJobObject(wintypes.HANDLE(job), 9, ctypes.byref(info), ctypes.sizeof(info))
            k.AssignProcessToJobObject(wintypes.HANDLE(job), wintypes.HANDLE(int(self.prozess._handle)))
            self._job = job
        except Exception:
            pass                                           # dann nur normales Beenden

    def beenden(self):
        if self.prozess is not None and self.prozess.poll() is None:
            self.prozess.terminate()
            try:
                self.prozess.wait(timeout=10)
            except Exception:
                self.prozess.kill()
        if self.status == "bereit":
            self.status = "aus"

    def _anfrage(self, pfad, daten=None, zeit=180):
        anfrage = urllib.request.Request(
            self.adresse + pfad, headers={"Content-Type": "application/json"},
            data=json.dumps(daten).encode("utf-8") if daten is not None else None)
        with OHNE_PROXY.open(anfrage, timeout=zeit) as antwort:   # [TE] 127.0.0.1 nie über einen Proxy
            return json.loads(antwort.read().decode("utf-8"))

    def ergaenze(self, system, verlauf, frage, laenge, temperatur, grammatik=None,
                 platz=None, stopp=()):
        """Ein Auftrag an das Modell. verlauf = [(frage, antwort), ...]
        platz = fester Platz im Rechenteil (sein vorgerechneter Anfang bleibt)."""
        text = CHAT_FORMAT["system"].format(system)
        for f, a in verlauf:
            text += CHAT_FORMAT["user"].format(f) + CHAT_FORMAT["assistant"].format(a)
        text += CHAT_FORMAT["user"].format(frage) + CHAT_FORMAT["antwort"]
        daten = {"prompt": text, "n_predict": laenge, "temperature": temperatur, "top_p": 0.9,
                 "stop": CHAT_FORMAT["stopp"] + list(stopp), "cache_prompt": True}
        if grammatik:
            daten["grammar"] = grammatik
        if platz is not None:
            daten["id_slot"] = platz
        antwort = self._anfrage("/completion", daten).get("content", "")
        for zeichen in SONDERZEICHEN:
            antwort = antwort.replace(zeichen, "")
        return antwort.strip()

# =============================================================================
#  VORLESEN  (ab 1.12, Plan J: Textdatei vorlesen - offline mit der Windows-Stimme)
# =============================================================================
VORLESE_SKRIPT = r"""
$ErrorActionPreference = 'Stop'
[Console]::InputEncoding = [Text.Encoding]::UTF8
[Console]::OutputEncoding = [Text.Encoding]::UTF8
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$de = $s.GetInstalledVoices() | Where-Object { $_.Enabled -and $_.VoiceInfo.Culture.Name -like 'de*' } | Select-Object -First 1
if ($de) { $s.SelectVoice($de.VoiceInfo.Name) }
$s.Volume = LAUTSTAERKE
[Console]::Out.WriteLine('BEREIT ' + $s.Voice.Name)
[Console]::Out.Flush()
while ($true) {
  $zeile = [Console]::In.ReadLine()
  if ($zeile -eq $null) { break }
  $s.Speak($zeile)
  [Console]::Out.WriteLine('OK')
  [Console]::Out.Flush()
}
"""


class Vorleser:
    """[TE] ab 1.12 (Plan J): liest Textdateien aus dem Ordner 'texte' vor - mit der
    Windows-eigenen Stimme (System.Speech, offline, nichts geht nach außen).
    Der Inhalt kommt NICHT in den Speicher; gemerkt wird nur die Stelle
    (Lesezeichen in luna-einstellungen.json) - Grundregel 3: wissen, wo es steht."""

    ABSCHNITT = 350        # [TE] Zeichen je Vorlese-Stück; nach jedem Stück merkt Luna die Stelle

    def __init__(self, ordner, laden=None, speichern=None, lautstaerke=100):
        self.ordner = ordner
        self.laden = laden or (lambda: {})
        self.speichern = speichern or (lambda daten: None)
        self.lautstaerke = lautstaerke
        self.prozess, self.faden = None, None
        self.titel, self.stuecke, self.stelle = None, [], 0
        self.laeuft, self.fehler, self.stimme = False, "", ""
        self.gewaehlt = None          # [TE] ab 1.25: in der Auswahl gewählter Text (für den Satz von eben)
        self._sperre = threading.Lock()

    def dateien(self):
        if not os.path.isdir(self.ordner):
            return []
        return sorted(f for f in os.listdir(self.ordner) if f.lower().endswith(".txt"))

    @staticmethod
    def schluessel(titel):
        return re.sub(r"\.txt$", "", (titel or "").strip().strip("\"'„“”").lower())

    def finde(self, titel):
        """[TE] ab 1.25: genauer Dateiname · Nummer aus „zeige texte“ · Titel wie gesprochen (Datum,
        Unterstriche, Kopien und kleine Hörfehler stören nicht) · wie bisher Anfang oder Teil des Namens."""
        t = self.schluessel(titel)
        namen = self.dateien()
        gewaehlt, self.gewaehlt = self.gewaehlt, None
        if gewaehlt is not None and gewaehlt[0] == t and gewaehlt[1] in namen:
            return [gewaehlt[1]]                # eben in der Auswahl gewählt
        genau = [f for f in namen if f[:-4].lower() == t]
        if genau:
            return genau
        nr = zahl_lesen(t) if re.fullmatch(r"\w+", t) else None
        if nr is not None and 1 <= nr <= len(namen) and not any(falten(f[:-4]) == t for f in namen):
            return [namen[nr - 1]]              # Nummer aus „zeige texte“
        gefunden = text_suchen(titel, namen)
        if gefunden:
            return gefunden
        anfang = [f for f in namen if f[:-4].lower().startswith(t)]
        return anfang or [f for f in namen if t and t in f[:-4].lower()]

    @staticmethod
    def anzeige(datei):
        return text_anzeige(datei)

    def zeitpunkt(self, datei):
        """[TE] ab 1.25: Datum aus dem Namen - sonst die Änderungszeit der Datei (für „die neueste“)."""
        d = text_name_zerlegen(datei)
        if "j" in d and "t" in d:
            return tuple(d.get(k, 0) for k in ("j", "m", "t", "h", "mi"))
        try:
            z = time.localtime(os.path.getmtime(os.path.join(self.ordner, datei)))
            return (z.tm_year, z.tm_mon, z.tm_mday, z.tm_hour, z.tm_min)
        except OSError:
            return (0, 0, 0, 0, 0)

    @staticmethod
    def lesen(pfad):
        with open(pfad, "rb") as d:
            roh = d.read()
        for kodierung in ("utf-8-sig", "cp1252"):
            try:
                return roh.decode(kodierung)
            except UnicodeDecodeError:
                continue
        return roh.decode("utf-8", errors="replace")

    @classmethod
    def zerlegen(cls, text):
        """Absätze; lange Absätze an Satzenden in Stücke bis etwa ABSCHNITT Zeichen."""
        stuecke = []
        for absatz in re.split(r"\n\s*\n", text.replace("\r\n", "\n")):
            absatz = re.sub(r"\s+", " ", absatz).strip()
            while len(absatz) > cls.ABSCHNITT:
                schnitt = max(absatz.rfind(z, 0, cls.ABSCHNITT) for z in (". ", "! ", "? ", "; ", ", "))
                schnitt = schnitt + 1 if schnitt > 40 else cls.ABSCHNITT
                stuecke.append(absatz[:schnitt].strip())
                absatz = absatz[schnitt:].strip()
            if absatz:
                stuecke.append(absatz)
        return stuecke

    def lesezeichen(self, datei):
        return self.laden().get("lesezeichen", {}).get(datei, 0)

    def zuletzt(self):
        return self.laden().get("zuletzt_gelesen")

    def _merken(self):
        daten = self.laden()
        daten.setdefault("lesezeichen", {})[self.titel] = self.stelle
        daten["zuletzt_gelesen"] = self.titel
        self.speichern(daten)

    def starten(self, datei, ab=0):
        self.anhalten()
        self.stuecke = self.zerlegen(self.lesen(os.path.join(self.ordner, datei)))
        self.titel, self.stelle = datei, ab if 0 <= ab < len(self.stuecke) else 0
        self.fehler, self.laeuft = "", True
        self.faden = threading.Thread(target=self._lesen, daemon=True)
        self.faden.start()

    def _lesen(self):
        try:
            if os.name != "nt":
                raise RuntimeError("Vorlesen geht nur unter Windows")
            skript = VORLESE_SKRIPT.replace("LAUTSTAERKE", str(int(self.lautstaerke)))
            befehl = base64.b64encode(skript.encode("utf-16-le")).decode("ascii")
            p = subprocess.Popen(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
                                  "-EncodedCommand", befehl],
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                 creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            with self._sperre:
                self.prozess = p
            kopf = p.stdout.readline().decode("utf-8", "replace").strip()
            if not kopf.startswith("BEREIT"):
                raise RuntimeError("die Windows-Stimme ließ sich nicht starten")
            self.stimme = kopf[7:].strip()
            while self.laeuft and self.stelle < len(self.stuecke):
                p.stdin.write((self.stuecke[self.stelle].replace("\n", " ") + "\n").encode("utf-8"))
                p.stdin.flush()
                if p.stdout.readline().decode("utf-8", "replace").strip() != "OK" or not self.laeuft:
                    break                       # angehalten (Stimme beendet) oder Fehler
                self.stelle += 1
                self._merken()
        except Exception as fehler:
            if self.laeuft:
                self.fehler = str(fehler) or type(fehler).__name__
        finally:
            self.laeuft = False
            self._prozess_beenden()

    def _prozess_beenden(self):
        with self._sperre:
            p, self.prozess = self.prozess, None
        if p is not None and p.poll() is None:
            try:
                p.kill()
            except Exception:
                pass

    def anhalten(self):
        """Hält an; die Stelle bleibt gemerkt (das angefangene Stück kommt beim Weiterlesen neu).
        Liefert True, wenn gerade vorgelesen wurde."""
        war = self.laeuft
        self.laeuft = False
        self._prozess_beenden()
        if self.faden is not None and self.faden is not threading.current_thread():
            self.faden.join(timeout=5)
        if war and self.titel:
            self._merken()
        return war

    def zustand(self):
        if self.laeuft and self.titel:
            return f"liest: {self.titel[:-4]} · Stück {self.stelle + 1} von {len(self.stuecke)}"
        return f"Fehler: {self.fehler}" if self.fehler else ""

# =============================================================================
#  SPRACHEINGABE  (ab 1.13, Plan G: lokal und offline mit Vosk)
# =============================================================================
class Spracheingabe:
    """[TE] ab 1.13 (Plan G): lokale Spracheingabe mit Vosk (libvosk.dll + deutsches
    Modell im Ordner 'sprache'), komplett offline. Das Mikrofon wird über Windows
    (winmm, Standardbibliothek ctypes) gelesen. Liefert nur Text - er landet im
    Eingabefeld; gespeichert wird weiter nur nach deinem "ja"."""

    RATE = 16000
    ERSTE_PAUSE, PAUSE_ENDE, LAENGSTENS = 8.0, 2.0, 60.0   # [TE] Sekunden

    def __init__(self, ordner):
        self.ordner = ordner
        self.v, self.modell = None, None
        self.hoert, self._stopp = False, False
        self._sperre = threading.Lock()

    def vorhanden(self):
        return (os.path.exists(os.path.join(self.ordner, "libvosk.dll"))
                and os.path.isdir(os.path.join(self.ordner, ORDNER_SPRACHMODELL)))

    def _laden(self):
        if self.modell:
            return
        if os.name != "nt":
            raise RuntimeError("die lokale Spracheingabe geht nur unter Windows")
        if not self.vorhanden():
            raise RuntimeError(f"im Ordner '{ORDNER_SPRACHE}' fehlen libvosk.dll oder das Sprachmodell")
        import ctypes
        try:
            os.add_dll_directory(self.ordner)
        except Exception:
            pass
        v = ctypes.CDLL(os.path.join(self.ordner, "libvosk.dll"))
        v.vosk_set_log_level.argtypes = [ctypes.c_int]
        v.vosk_model_new.restype = ctypes.c_void_p
        v.vosk_model_new.argtypes = [ctypes.c_char_p]
        v.vosk_recognizer_new.restype = ctypes.c_void_p
        v.vosk_recognizer_new.argtypes = [ctypes.c_void_p, ctypes.c_float]
        v.vosk_recognizer_accept_waveform.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
        for name in ("vosk_recognizer_result", "vosk_recognizer_partial_result", "vosk_recognizer_final_result"):
            getattr(v, name).restype = ctypes.c_char_p
            getattr(v, name).argtypes = [ctypes.c_void_p]
        v.vosk_recognizer_free.argtypes = [ctypes.c_void_p]
        v.vosk_set_log_level(-1)
        modell = v.vosk_model_new(os.path.join(self.ordner, ORDNER_SPRACHMODELL).encode("utf-8"))
        if not modell:
            raise RuntimeError("das Sprachmodell ließ sich nicht laden")
        self.v, self.modell = v, modell

    def hoeren(self):
        """Hört zu, bis du eine Pause machst (oder 'Fertig' drückst). Liefert den Text."""
        with self._sperre:
            self.hoert, self._stopp = True, False
            try:
                self._laden()
                return self._aufnehmen()
            finally:
                self.hoert = False

    def fertig(self):
        """Zuhören beenden - das bisher Erkannte wird geliefert."""
        self._stopp = True

    @staticmethod
    def ist_schlusswort(text):
        """[TE] ab 1.14: Eine eigene Äußerung nur aus "fertig" (nach einer Pause) beendet
        das Zuhören. "Der Schrank ist fertig" in einem Zug bleibt normaler Text."""
        return re.sub(r"\s+", " ", (text or "").strip().lower()) in ("fertig", "fertig fertig", "ich bin fertig")

    def _json(self, roh, feld):
        try:
            return json.loads((roh or b"{}").decode("utf-8")).get(feld, "")
        except Exception:
            return ""

    def _aufnehmen(self):
        import ctypes
        from ctypes import wintypes as w
        v, rate = self.v, self.RATE
        erkenner = v.vosk_recognizer_new(self.modell, float(rate))
        if not erkenner:
            raise RuntimeError("die Erkennung ließ sich nicht starten")

        class Format(ctypes.Structure):
            _fields_ = [("wFormatTag", w.WORD), ("nChannels", w.WORD), ("nSamplesPerSec", w.DWORD),
                        ("nAvgBytesPerSec", w.DWORD), ("nBlockAlign", w.WORD), ("wBitsPerSample", w.WORD),
                        ("cbSize", w.WORD)]

        class Kopf(ctypes.Structure):
            _fields_ = [("lpData", ctypes.c_void_p), ("dwBufferLength", w.DWORD), ("dwBytesRecorded", w.DWORD),
                        ("dwUser", ctypes.c_size_t), ("dwFlags", w.DWORD), ("dwLoops", w.DWORD),
                        ("lpNext", ctypes.c_void_p), ("reserved", ctypes.c_size_t)]
        mm = ctypes.WinDLL("winmm")
        mm.waveInOpen.argtypes = [ctypes.POINTER(w.HANDLE), w.UINT, ctypes.POINTER(Format),
                                  ctypes.c_size_t, ctypes.c_size_t, w.DWORD]
        for name in ("waveInPrepareHeader", "waveInUnprepareHeader", "waveInAddBuffer"):
            getattr(mm, name).argtypes = [w.HANDLE, ctypes.POINTER(Kopf), w.UINT]
        for name in ("waveInStart", "waveInStop", "waveInReset", "waveInClose"):
            getattr(mm, name).argtypes = [w.HANDLE]
        fmt = Format(1, 1, rate, rate * 2, 2, 16, 0)
        h = w.HANDLE()
        fehler = mm.waveInOpen(ctypes.byref(h), 0xFFFFFFFF, ctypes.byref(fmt), 0, 0, 0)
        if fehler:
            v.vosk_recognizer_free(erkenner)
            raise RuntimeError(f"das Mikrofon ließ sich nicht öffnen (Windows-Fehler {fehler})")
        groesse, puffer, koepfe = rate * 2 // 10, [], []          # 0,1 s je Puffer
        teile = []
        try:
            for _ in range(8):
                b = ctypes.create_string_buffer(groesse)
                k = Kopf(ctypes.cast(b, ctypes.c_void_p), groesse, 0, 0, 0, 0, None, 0)
                puffer.append(b)
                koepfe.append(k)
                mm.waveInPrepareHeader(h, ctypes.byref(k), ctypes.sizeof(Kopf))
                mm.waveInAddBuffer(h, ctypes.byref(k), ctypes.sizeof(Kopf))
            mm.waveInStart(h)
            start, letzte, teil_vorher, i = time.time(), None, "", 0
            while not self._stopp:
                k = koepfe[i]
                if not k.dwFlags & 1:                                  # WHDR_DONE: Puffer noch nicht voll
                    time.sleep(0.02)
                    jetzt = time.time()
                    if ((letzte is None and jetzt - start > self.ERSTE_PAUSE)
                            or (letzte is not None and jetzt - letzte > self.PAUSE_ENDE)
                            or jetzt - start > self.LAENGSTENS):
                        break
                    continue
                daten = ctypes.string_at(puffer[i], k.dwBytesRecorded)
                mm.waveInUnprepareHeader(h, ctypes.byref(k), ctypes.sizeof(Kopf))
                k.dwFlags, k.dwBytesRecorded = 0, 0
                mm.waveInPrepareHeader(h, ctypes.byref(k), ctypes.sizeof(Kopf))
                mm.waveInAddBuffer(h, ctypes.byref(k), ctypes.sizeof(Kopf))
                i = (i + 1) % len(koepfe)
                if not daten:
                    continue
                if v.vosk_recognizer_accept_waveform(erkenner, daten, len(daten)):
                    text = self._json(v.vosk_recognizer_result(erkenner), "text")
                    if self.ist_schlusswort(text):          # [TE] ab 1.14: "fertig" nach einer Pause
                        break
                    if text:
                        teile.append(text)
                        letzte = time.time()
                    teil_vorher = ""
                else:
                    teil = self._json(v.vosk_recognizer_partial_result(erkenner), "partial")
                    if teil and teil != teil_vorher:
                        teil_vorher, letzte = teil, time.time()
            text = self._json(v.vosk_recognizer_final_result(erkenner), "text")
            if text and not self.ist_schlusswort(text):
                teile.append(text)
        finally:
            mm.waveInReset(h)
            for k in koepfe:
                mm.waveInUnprepareHeader(h, ctypes.byref(k), ctypes.sizeof(Kopf))
            mm.waveInClose(h)
            v.vosk_recognizer_free(erkenner)
        satz = " ".join(teile).strip()
        return satz[:1].upper() + satz[1:]

# =============================================================================
#  TÜR  (erkennen, prüfen, nachfragen, vorlegen - gespeichert wird nach "ja")
# =============================================================================
# [TE] Rückmeldungen zur letzten Antwort - sie beginnen keinen neuen Vorgang
RUECKBLICK = {"woher", "vorgang", "stimmt", "stimmt_nicht"}
# [TE] Befehle und Fragen, mit denen man eine Rückfrage verlassen kann
BEFEHLE = {"hilfe", "zeige_alles", "zeige_woerter", "zeige_module", "zeige_modul", "zeige", "auftrag",
           "aendern", "woher", "vorgang", "zeige_vermutungen", "pruefe_vermutungen", "merken",
           "rueckfrage_schalten", "modul_schalten", "frage"}
VORGANGSART = {"aussage": "Aussage", "name": "Aussage über deinen Namen", "ich_bin": "Aussage über dich",
               "frage": "Frage", "deixis": "Aussage mit Hinweis („Das ist …“)",
               "benennen": "Aussage, bei der ein Name fehlt", "umbenennen": "Namensänderung",
               "auftrag": "Auftrag", "aendern": "Änderung", "merken": "Merken", "gruss": "Gruß"}
NAMENSTEILCHEN = {"von", "van", "de", "der", "zu", "vom", "zum", "und"}


class Tuer:
    """Einziger Weg in den Speicher (Superverbindungspunkt). Die TÜR entscheidet
    nicht über Wahrheit und rät nicht: sie legt vor, du entscheidest.

    Jeder Vorgang folgt dem Grundprozess (Gesamtplan Punkt 25):
      Ziel -> benötigter Zustand -> aktueller Zustand -> Lücke -> Aktion
      (Rückfrage oder Vorschlag) -> Evidenz (dein Satz, deine Antwort) ->
      Provenienz- und Kontextprüfung -> Bewertung (dein ja/nein) ->
      neuer Zustand -> Ziel erreicht? -> Stopp.
    "Wie bist du darauf gekommen?" zeigt die Schritte des letzten Vorgangs."""

    def __init__(self, speicher, sprachzentrum=None, module=None):
        self.s = speicher
        self.a = Abruf(speicher)
        self.v = Verstehen()
        self.f = Formulieren(speicher, self.a)
        self.wartet = None          # offene Rückfrage
        self.schlange = []          # [TE] weitere Sätze derselben Eingabe
        self.mehrere = False
        self.z = sprachzentrum      # Modul M7 (darf fehlen - dann nur feste Satzformen)
        self.kontext = Kontext(speicher, self.a)
        self.module = module        # Modul M9 (darf fehlen)
        self.gespraech = []         # [TE] nur die letzten Plauder-Sätze, wird nie gespeichert
        self.beleg_text = []        # [TE] dein Originalsatz (+ Antworten auf Rückfragen) für den Beleg
        self.letzte_fakten = []     # ids der Beziehungen/Einträge der letzten Antwort
        self.letzte_art = None      # "fakten", "plaudern", "gespeichert", "modul"
        self.vorgang, self.letzter_vorgang = [], []
        self.vorleser = None        # [TE] ab 1.12: Vorlesen (Plan J), wird beim ersten Gebrauch angelegt
        self.diktat = None          # [TE] ab 1.12: laufendes Diktat {"datei", "pfad", "zeilen"}
        self.spracheingabe = None   # [TE] ab 1.13: lokale Spracheingabe (Plan G), beim ersten Gebrauch angelegt
        self.naechste_diktiert = False   # [TE] ab 1.13: die nächste Eingabe kam aus der Spracheingabe
        self._ohne_bereichsfrage = False  # [TE] ab 1.23: Regeln und Ausgang fragen nicht nach dem Bereich
        self._satzform_neu_gelernt = False   # [TE] ab 1.24: danach die Texte noch einmal lesen
        self._pruef_bilanz = None           # [TE] ab 1.24: was ein Prüflisten-Lauf geschafft hat
        self.markiert = None                # [TE] ab 1.29: markierter Knotenpunkt {id, name, ids} (Universum)

    # ------------------------------ Eingang ------------------------------
    def begruessung(self):
        ich = self.s.inhaber()
        if self._name_bekannt(ich):
            return f"Hallo {ich['bezeichnung']}. ('hilfe' zeigt, welche Sätze ich verstehe)"
        self.wartet = {"art": "name"}          # [TE] neuer Speicher: zuerst der Name
        return f"Hallo, ich bin {KI_NAME}. Wie heißt du?"

    def offen(self):
        return self.wartet is not None or bool(self.schlange)

    def eingabe(self, text):
        text = text.strip()
        if self.wartet is None:                 # [TE] ab 1.28: eine Freigabe gilt nie für eine neue Eingabe
            self._freigabe = None
        if self.vorleser is not None:           # [TE] ab 1.25: eine Auswahl gilt nur für den Satz von eben
            self.vorleser.gewaehlt = None
        if len(text) > MAX_EINGABE:             # [TE] sehr lange Texte bremsen den PC nur aus
            return [("luna", f"Das ist mir zu lang ({len(text)} Zeichen). Bitte schreib es mir in "
                             f"kürzeren Stücken (bis etwa {MAX_EINGABE} Zeichen).")]
        if self.diktat is not None and self.wartet is None:   # [TE] ab 1.12: im Diktat ist jede Eingabe Text
            return [("luna", self._diktat_zeile(text))]
        ausgaben = []
        if self.wartet is not None:
            ausgaben.append(self._rueckfrage(text))
        elif not text:
            return []
        else:
            self.schlange = self._fuerwoerter(self.v.saetze(text))
            self.mehrere = len(self.schlange) > 1
            self.beleg_text = [text + ("  (diktiert)" if self.naechste_diktiert else "")]   # [TE] Beleg = deine ganze Eingabe; ab 1.13 mit Vermerk
        while self.wartet is None and self.schlange:
            ausgaben.append(self._verarbeite(self.schlange.pop(0)))
        self._aktueller_satz = None             # [TE] ab 1.25 (Aufrufe aus dem Fenster: keine Auswahl-Frage)
        ergebnis = []                           # [TE] (stil, text); "plaudern" = Sprachzentrum
        for a in ausgaben:
            stil, text = a if isinstance(a, tuple) else ("luna", a)
            if not text:
                continue
            if ergebnis and ergebnis[-1][0] == stil:
                ergebnis[-1] = (stil, ergebnis[-1][1] + "\n" + text)
            else:
                ergebnis.append((stil, text))
        self._letzte_frage = ergebnis[-1][1] if (self.wartet is not None and ergebnis) else ""   # [TE] 1.28
        return ergebnis

    def eingabe_text(self, text):
        """Antwort als reiner Text (für Tests)."""
        return "\n".join(t for s, t in self.eingabe(text))

    def _verarbeite(self, teil):
        if isinstance(teil, tuple) and teil and teil[0] == "eingang":   # [TE] ab 1.16 (Plan H)
            return self._eingang_satz(*teil[1:])
        if isinstance(teil, tuple) and teil and teil[0] == "pruef":     # [TE] ab 1.24: Prüfliste
            return self._pruef_satz(teil[1])
        if isinstance(teil, tuple) and teil and teil[0] == "pruef_ende":
            return self._pruef_ende(teil[1])
        if isinstance(teil, tuple) and teil and teil[0] == "pruef_weiter":   # einzeln durchgehen
            return self._pruef_naechster(teil[1])
        if isinstance(teil, dict):              # schon verstandene Absicht (aus einer Rückfrage)
            return self._behandle(teil)
        st = teil.strip()                       # [TE] ab 1.12: Vorlesen und Diktat (Plan J)
        self._aktueller_satz = teil             # [TE] ab 1.25: passen mehrere Texte, frage ich nach
        antwort = self._zurueck_satz(teil, st)  # [TE] ab 1.28: letzte Entscheidung / alles aus einer Datei
        if antwort is not None:
            return antwort
        antwort = self._knoten_satz(teil, st)   # [TE] ab 1.29: Knotenpunkte, Bereich, Widerspruch, Protokoll
        if antwort is not None:
            return antwort
        antwort = self._regelbox_satz(teil, st)  # [TE] ab 1.23: Regelbox, Ausgang, Eingang je Datei
        if antwort is not None:
            return antwort
        antwort = self._lernen_satz(teil, st)   # [TE] ab 1.24: Lernen aus Texten, Prüfliste, Erklär-Liste
        if antwort is not None:
            return antwort
        m = HOERFEHLER_SATZ.match(st)
        if m:                                   # [TE] ab 1.14: Hörfehler-Liste (deine Daten)
            return self._hoerfehler_merken(m.group("falsch"), m.group("richtig"))
        if ZEIGE_HOERFEHLER.match(st):
            return self._zeige_hoerfehler()
        m = BEREICH_ZEIGEN.match(st)            # [TE] ab 1.20: Bereiche
        if m:
            return self._bereich_zeigen(m.group("b"))
        m = ZUORDNEN.match(st)                  # [TE] ab 1.19: Zuordnen (Plan R)
        if m:
            return self._zuordnen_start(m.group("box"))
        m = LEHREN.match(st)                    # [TE] ab 1.17: Satzform lernen
        if m:
            return self._satzform_lehren(m.group("satz"))
        if SATZFORMEN_ZEIGEN.match(st):
            return self._zeige_satzformen()
        m = SATZFORM_VERGESSEN.match(st)
        if m:
            return self._satzform_vergessen(int(m.group("nr")))
        if FOTO_GEBEN.match(st):                # [TE] ab 1.16: im Fenster öffnet das die Auswahl
            return "Ein Foto gibst du mir mit dem Knopf „Foto“ unten im Fenster (oder: ich möchte ein Foto geben)."
        if FOTOS_LISTE.match(st):
            return self._zeige_fotos()
        m = FOTO_ZEIGEN.match(st)
        if m:
            return self._foto_zeigen(m.group("was"))
        if EINGANG_PRUEFEN.match(st):
            return self._eingang_pruefen()
        if ORDNER_OEFFNEN.match(st):            # [TE] ab 1.15: Ausgabestelle zum Anklicken
            return self._texte_oeffnen()
        m = DATEI_OEFFNEN.match(st)
        if m:
            return self._datei_oeffnen(m.group("titel"))
        if HOER_ZU.match(st):                   # [TE] ab 1.13: im Fenster startet das den Knopf "Diktieren"
            return ("Die Spracheingabe startest du mit dem Knopf „Diktieren“ unten im Fenster "
                    "(oder tippe: hör zu).")
        if DIKTAT_ENDE.match(st):
            return "Es läuft gerade kein Diktat."
        m = DIKTAT_START.match(st)
        if m:
            return self._diktat_start(m.group("titel"))
        if ZEIGE_TEXTE.match(st):
            return self._zeige_texte()
        if LIES_STOPP.match(st):
            return self._vorlesen_stopp()
        if WO_WAR_ICH.match(st):
            return self._wo_war_ich()
        if LIES_VORNE.match(st):
            return self._vorlesen(None, von_vorne=True)
        if LIES_WEITER.match(st):
            return self._vorlesen(None)
        m = LIES_VOR.match(st)
        if m:
            return self._vorlesen(m.group("titel") or m.group("titel2"))
        ziel = ZIEL_SATZ.match(teil.strip())
        if ziel:                                # [TE] ab 1.9: Ziel festlegen (Regel 9)
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Ziel festlegen (feste Satzform)")
            return self._ziel_festlegen(ziel.group("name").strip(), ziel.group("rest"))
        pruefen = ZIEL_PRUEFEN.match(teil.strip())
        if pruefen:                             # [TE] ab 1.9: Grundprozess (Gesamtplan Punkt 25)
            self._neuer_vorgang(teil)
            return self._ziel_pruefen((pruefen.group("a") or pruefen.group("b")).strip())
        if re.fullmatch(r"\s*zeige\s+ziele\s*[.!?]?\s*", teil, re.I):
            self._neuer_vorgang(teil)
            return self._zeige_ziele()
        if re.fullmatch(r"\s*zeige\s+rechte\s*[.!?]?\s*", teil, re.I):   # [TE] ab 1.8 (Regel 8)
            self._neuer_vorgang(teil)
            return self._zeige_rechte()
        recht = WEITERGEBEN_SATZ.match(teil.strip())
        if recht:
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Recht weitergeben (feste Satzform)")
            return self._weitergeben(recht.group("von"), recht.group("an"), not recht.group("nicht"))
        vorrang = VORRANG_SATZ.match(teil.strip())
        if vorrang:                             # [TE] ab 1.11: Vorrangregel (Blaupause §5)
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Vorrangregel (feste Satzform)")
            return self._vorrang_festlegen(vorrang.group("a") or vorrang.group("a2"),
                                           vorrang.group("b") or vorrang.group("b2"))
        if re.fullmatch(r"\s*zeige\s+vorrang(?:regeln)?\s*[.!?]?\s*", teil, re.I):
            self._neuer_vorgang(teil)
            return self._zeige_vorrang()
        if UEBERGABE_SATZ.match(teil.strip()):  # [TE] ab 1.11: Übergabestelle der letzten Antwort
            return self._zeige_uebergabe()
        if DARUEBER.match(teil.strip()):        # [TE] ab 1.11: was an der letzten Beziehung hängt
            return self._darueber()
        ueber = self._ueber_beziehung_satz(teil)
        if ueber is not None:                   # [TE] ab 1.11: Beziehung als Bezugspunkt (Plan E)
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Aussage über die zuletzt gezeigte Beziehung (feste Satzform)")
            return self._an_beziehung(ueber)
        gleich = GLEICH_SATZ.match(teil.strip())
        if gleich:                              # [TE] ab 1.7: Zusammenführung (Regel 2)
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Zusammenführung (feste Satzform)")
            art = WIDERLEGT if gleich.group("nicht") else VERMUTET if gleich.group("vermutet") else BESTAETIGT
            return self._gleich({"a": gleich.group("a").strip(), "b": gleich.group("b").strip(), "art": art,
                                 "grund": (gleich.group("grund") or "").strip()})
        kette = KETTE_SATZ.match(teil.strip())
        if kette:                               # [TE] ab 1.6: "Blog C hat es von Hersteller A." (Regel 6)
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Quellenkette (feste Satzform)")
            return self._quelle_kette(kette.group("a"), kette.group("b"))
        absicht, zusatz = self.v.verstehe(teil), None
        rest, bedingung, laut = teil, None, None
        messgroesse = None                      # [TE] ab 1.18 (C2): "..., gemessen als Montagezeit"
        m = MESS_SATZ.search(rest)
        if m:
            messgroesse, rest = m.group("m").strip(), (rest[:m.start()] + rest[m.end():]).strip()
        for _ in range(2):                      # [TE] "..., wenn komplex, laut Hersteller A." (beide Reihenfolgen)
            m = QUELLE_SATZ.search(rest) if laut is None else None
            if m:                               # ab 1.6: Quelle (Regel 6)
                laut, rest = m.group("q").strip(), (rest[:m.start()] + m.group("ende")).strip()
                continue
            m = BEDINGUNG_SATZ.search(rest) if bedingung is None else None
            if m:                               # ab 1.5: Bedingung (Regel 7)
                bedingung, rest = bedingung_norm(m.group("b")), (rest[:m.start()] + m.group("ende")).strip()
                continue
            break
        if laut is not None and laut.lower() in ("unbekannt", "unbekannter quelle", "irgendwem", "irgendwo"):
            laut = QUELLE_UNBEKANNT
        if laut is not None and ERFAHRUNG_LAUT.fullmatch(laut):
            laut = QUELLE_ERFAHRUNG             # [TE] ab 1.11: "laut eigener Erfahrung"
        laut_ich = laut is not None and laut.lower() in ICH_WOERTER
        if laut_ich:                            # "laut mir" = du bist die Quelle wie sonst
            laut = None
        if bedingung or laut or laut_ich or messgroesse:
            mit = self.v.verstehe(rest)
            if mit is not None and mit["art"] in ("aussage", "frage"):
                absicht = dict(mit, bedingung=bedingung, messgroesse=messgroesse)
                if laut and mit["art"] == "aussage":
                    absicht.update(quelle=laut, laut=True)
            elif mit is None and absicht is None:
                if laut and laut != QUELLE_UNBEKANNT and not laut[:1].isupper():
                    laut = None                 # [TE] "ist laut genug" ist keine Quelle
                zusatz = {"bedingung": bedingung, "laut": laut, "rest": rest} if (bedingung or laut) else None
        if absicht is None or absicht["art"] not in RUECKBLICK:
            self._neuer_vorgang(teil)
        if absicht is None:
            return self._ohne_feste_form(teil, zusatz)
        if absicht.get("bedingung"):
            self._schritt("Bedingung", f"gilt unter: {absicht['bedingung']}")
        if absicht.get("laut"):
            self._schritt("Quelle", absicht["quelle"])
        if absicht["art"] not in RUECKBLICK:
            self._schritt("Vorgangsart", VORGANGSART.get(absicht["art"], "Befehl") + " (feste Satzform)"
                          + (" · als Vermutung" if absicht.get("vermutet") else ""))
        antwort = self._behandle(absicht)
        if absicht.get("gruss") and isinstance(antwort, str):
            antwort = self._hallo(absicht) + antwort
        return antwort

    def _behandle(self, a):
        art = a["art"]
        if art == "hilfe":
            return HILFE
        if art == "gruss":
            name = self.kontext.rufname()
            return f"Hallo{' ' + name if name else ''}! Schön, dass du da bist."
        einfach = {"zeige_module": self._zeige_module, "zeige_alles": self._zeige_alles,
                   "zeige_woerter": self._zeige_woerter, "zeige_vermutungen": self._zeige_vermutungen,
                   "pruefe_vermutungen": self._pruefe_vermutungen, "woher": self._woher,
                   "vorgang": self._zeige_vorgang}
        if art in einfach:
            return einfach[art]()
        if art == "zeige_modul":
            return self._zeige_modul(a["ziel"])
        if art == "zeige":
            return self._zeige(a["ziel"])
        if art == "stimmt_nicht":
            return self._stimmt_nicht(a.get("mehr"))
        if art == "stimmt":
            return self._stimmt()
        if art == "merken":
            return self._merken(a["text"])
        if art == "rueckfrage_schalten":
            return self._rueckfrage_schalten(a["wort"], a["fragen"])
        if art == "modul_schalten":
            return self._modul_schalten(a["ziel"], a["an"])
        if art == "auftrag":
            return self._auftrag_beginnen(a["rest"])
        if art == "aendern":
            return self._aendern(a["ziel"], a["rest"])
        if art == "frage":
            return self._frage(a)
        if art == "name":
            return self._name(a["name"])
        if art == "ich_bin":
            return self._name(a["name"], identifizieren=True)
        if art == "umbenennen":
            return self._umbenennen(a["ziel"], a["neu"])
        if art == "deixis":
            self.wartet = {"art": "deixis", "a": a}
            return self._deixis_frage(a)
        if art == "benennen":
            return self._benennen(a)
        if art == "aussage":
            return self._weiter(dict(a))
        if art == "verneint":
            return self._verneint(a["aussage"])
        return NICHT_ERKANNT

    def _fuerwoerter(self, saetze):
        """[TE] "Meine Schwester heißt Maria, sie wohnt in Hagen." - "sie" am
        Satzanfang ist das Subjekt des Satzes davor (nur innerhalb einer Eingabe)."""
        ergebnis, bezug = [], None
        for s in saetze:
            m = re.match(r"(er|sie|es)\s+(?=\w)", s, re.I)
            if m and bezug and self.v.verstehe(bezug + " " + s[m.end():]):   # nur, wenn es dann passt
                s = bezug + " " + s[m.end():]                                    # ("Es regnet." bleibt)
            ergebnis.append(s)
            bezug = self._subjekt_von(self.v.verstehe(s))
        return ergebnis

    @staticmethod
    def _subjekt_von(a):
        """[TE] Worauf sich "er/sie/es" im nächsten Satz derselben Eingabe bezieht."""
        if not a:
            return None
        if a["art"] == "aussage":
            if a.get("von_ref"):
                return f"{a['von_ref']['mein']} {a['von_ref']['wort']}"
            if a["von"].lower() in ICH_WOERTER:
                return f"{a['mein']} {a['wort']}" if a.get("mein") and a["wort"] not in EINGEBAUT else None
            return a["von"]
        if a["art"] == "benennen" and a.get("mein"):
            return f"{a['mein']} {a['wort']}"
        return None

    # ------------------------------ Vorgang ------------------------------
    def _neuer_vorgang(self, teil):
        if self.vorgang:
            self.letzter_vorgang = self.vorgang
        self.vorgang = [("Eingang", f"„{teil.strip()}“")]

    def _schritt(self, name, text):
        self.vorgang.append((name, text))

    def _zeige_vorgang(self):
        schritte = self.vorgang if self.vorgang and self.vorgang[0][0] == "Eingang" \
            and len(self.vorgang) > 1 else self.letzter_vorgang
        if not schritte:
            return "Es gibt noch keinen Vorgang, den ich zeigen könnte."
        zeilen = ["So bin ich vorgegangen:"]
        zeilen += [f"  {nr}. {name}: {text}" for nr, (name, text) in enumerate(schritte, 1)]
        return "\n".join(zeilen)

    def _original(self):
        return " / ".join(t for t in self.beleg_text if t) or "(ohne Satz)"

    # ----------------------------- Rückfragen -----------------------------
    def _rueckfrage(self, text):
        w = self.wartet
        antwort = text.rstrip(".!").strip().lower()
        if antwort in ABBRECHEN:
            self.wartet = None
            self._freigabe = None               # [TE] ab 1.28: der Vorschlag bleibt offen in der Prüfliste
            lauf = next((s[1] for s in self.schlange if isinstance(s, tuple) and s
                         and s[0] in ("pruef_ende", "pruef_weiter")), None)   # [TE] ab 1.24: Prüfliste
            rest = sum(1 for s in self.schlange if not (isinstance(s, tuple) and s
                                                       and s[0] in ("pruef", "pruef_ende", "pruef_weiter")))
            self.schlange = []
            if w["art"] == "name":
                meldung = "In Ordnung, dann erst einmal ohne Namen."
            elif w["art"] == "pflicht":
                meldung = f"Nicht gespeichert. Es fehlte noch: {', '.join(schoen(f) for f in w['fehlt'])}."
            elif w["art"] == "pruefen":
                meldung = "Prüfen beendet. Die übrigen Vermutungen bleiben offen."
            elif w["art"] == "bereich":         # [TE] ab 1.24: gespeichert ist schon - nur der Bereich fehlt
                meldung = "Ohne Bereich gespeichert (gilt nicht als öffentlich). Ändern: Bezugspunkt anklicken."
            elif w["art"] == "pruef_einzeln":   # [TE] ab 1.24: „stopp“ beim Durchgehen = Bilanz
                meldung, lauf = self._pruef_einzeln_ende(w), None
            elif w["art"] == "eingang_weiter":  # [TE] ab 1.28
                meldung = "In Ordnung – die Vorschläge bleiben in der Prüfliste."
            elif w["art"] == "textwahl":        # [TE] ab 1.25
                meldung = "In Ordnung – keinen Text genommen."
            else:
                meldung = "Abgebrochen. Nichts gespeichert."
            if rest:
                meldung += (f"\nDie übrigen {rest} Sätze deiner Eingabe habe ich nicht bearbeitet."
                            if rest > 1 else "\nDen übrigen Satz deiner Eingabe habe ich nicht bearbeitet.")
            if lauf is not None:                # [TE] ab 1.24: Prüflisten-Lauf unterbrochen - Bilanz, was
                meldung += "\n" + self._pruef_ende(lauf)   # offen bleibt, Bereich für schon Gespeichertes
            return meldung
        if w["art"] not in ("ja_nein", "pruefen") and text:
            self.beleg_text.append(f"{text} (Antwort auf Rückfrage)")
        return getattr(self, "_antwort_" + w["art"])(w, text, antwort)

    def _andere_absicht(self, text, aussagen=True):
        """[TE] Ist die Antwort auf eine Rückfrage eigentlich etwas anderes
        (eine Frage, ein Befehl oder - bei aussagen=True - ein ganzer Satz)?
        Dann verlässt die TÜR die Rückfrage, statt es als Antwort zu nehmen."""
        teile = self.v.saetze(text)
        if not teile:
            return False
        if teile[0].strip().endswith("?") or (aussagen and self.v.ist_frage(teile[0])):
            return True
        if aussagen and (self._ueber_beziehung_satz(teile[0]) is not None
                         or VORRANG_SATZ.match(teile[0].strip()) or UEBERGABE_SATZ.match(teile[0].strip())):
            return True                         # [TE] ab 1.11: neue feste Satzformen verlassen die Rückfrage
        if self._ist_regelbox_satz(teile[0].strip()):   # [TE] ab 1.23: Regelbox und Ausgang auch
            return True
        if self._ist_knoten_satz(teile[0].strip()):     # [TE] ab 1.29: Knotenpunkte verlassen die Rückfrage
            return True
        if self._ist_zurueck_satz(teile[0].strip()):    # [TE] ab 1.28: Zurücknehmen verlässt die Rückfrage
            return True
        if self._ist_lernen_satz(teile[0].strip()):     # [TE] ab 1.24: Lernen aus Texten (nicht „1 gut“)
            return True
        a = self.v.verstehe(teile[0])
        if a is None:
            return False
        if a["art"] in BEFEHLE:
            return True
        return aussagen and a["art"] not in ("name", "ich_bin", "gruss", "stimmt", "stimmt_nicht")

    def _verlassen(self, text, hinweis="(Rückfrage übersprungen – dafür habe ich nichts gespeichert.)"):
        """Rückfrage verlassen und die neue Eingabe normal bearbeiten. Der Rest
        der alten Eingabe bleibt liegen (wie bei 'abbrechen')."""
        self.wartet = None
        self._freigabe = None                   # [TE] ab 1.28
        if self.schlange:
            hinweis = hinweis[:-2] + "; den Rest deiner letzten Eingabe habe ich nicht bearbeitet.)"
        teile = self._fuerwoerter(self.v.saetze(text))
        self.schlange = teile
        self.mehrere = len(teile) > 1
        self.beleg_text = [text]
        return hinweis

    @staticmethod
    def _ja_nein(antwort):
        """"ja", "ja bitte", "nein danke" ... -> True / False / None"""
        a = antwort.strip().lower()
        erstes = re.split(r"[\s,!.]+", a)[0] if a else ""
        if a in JA or (erstes in JA and len(a.split()) <= 3):
            return True
        if a in NEIN or (erstes in NEIN and len(a.split()) <= 3):
            return False
        return None

    def _antwort_name(self, w, text, antwort):
        teile = self.v.saetze(text)
        gruss = False
        while teile and (self.v.verstehe(teile[0]) or {}).get("art") == "gruss":
            gruss = True
            teile.pop(0)
        if not teile:
            return ("Hallo! " if gruss else "") + "Wie heißt du? ('abbrechen' = überspringen)"
        absicht = self.v.verstehe(teile[0])
        if self.v.ist_frage(teile[0]) or (absicht is not None
                                          and absicht["art"] not in ("name", "ich_bin")):
            self.wartet = None                      # [TE] keine Antwort auf die Namensfrage:
            self.schlange = self._fuerwoerter(teile) + self.schlange   # ganz normal weitermachen
            self.beleg_text = [text]
            self.mehrere = self.mehrere or len(teile) > 1
            return ""
        name, meldung = self._nur_name(teile[0], "Wie heißt du? ('abbrechen' = überspringen)")
        if meldung:
            return meldung
        self.wartet = None
        self.schlange = teile[1:] + self.schlange
        self.mehrere = self.mehrere or len(teile) > 1
        self._neuer_vorgang(teile[0])
        self._schritt("Vorgangsart", "Antwort auf „Wie heißt du?“")
        hallo = f"Hallo {name}! " if gruss or (absicht or {}).get("gruss") else ""
        return hallo + self._name(name)

    def _antwort_pflicht(self, w, text, antwort):
        if not text:                                   # leer ist nie ein Wert
            return "Eine leere Eingabe ist kein Wert.\n" + self._pflichtfrage(w["fehlt"][0])
        if self._andere_absicht(text, aussagen=False):
            return self._verlassen(text, "(Auftrag nicht gespeichert – Rückfrage verlassen.)")
        w["felder"][w["fehlt"].pop(0)] = text
        if w["fehlt"]:
            return self._pflichtfrage(w["fehlt"][0])
        self.wartet = None
        return self._auftrag(w["felder"])

    def _antwort_ja_nein(self, w, text, antwort):
        jn = KLARTEXT_JA_NEIN.get(antwort.rstrip(".!"), None)   # [TE] ab 1.28: Klartext-Knöpfe
        jn = self._ja_nein(antwort) if jn is None else jn
        if jn is True:
            self.wartet = None
            self._schritt("Bewertung", "du: ja")
            return self._ausfuehren(w["speichern"], w.get("quelle", QUELLE_INHABER))[1]
        if jn is False:
            self.wartet = None
            self._schritt("Bewertung", "du: nein – nichts gespeichert")
            return "Nicht gespeichert."
        if self._andere_absicht(text):
            return self._verlassen(text, "(Nicht gespeichert.)")
        return "Bitte mit ja oder nein antworten."

    def _antwort_synonym(self, w, text, antwort):
        """Entscheidung 2: "Ist Ehefrau dasselbe wie Frau?" - einmal fragen."""
        wahl = self._wahl(antwort, len(w["vorschlaege"]))
        if wahl is None:
            if self._andere_absicht(text):
                return self._verlassen(text)
            return self._wahl_hinweis(len(w["vorschlaege"]))
        self.wartet = None
        meldung = ""
        if wahl >= 0:                                  # deine Antwort ist die Bestätigung
            meldung = self._gleich_merken(w["neu"], w["vorschlaege"][wahl]) + "\n"
        if "k" in w:                                   # aus einer Aussage
            w["k"]["wort_geklaert"] = True
            return meldung + self._weiter(w["k"])
        if wahl >= 0:                                  # aus einer Frage
            return meldung + self._frage(w["a"])
        return self._ohne_wort(w["a"], w["bezug"])

    def _antwort_mehrere(self, w, text, antwort):
        """Entscheidung 3: zweiter Wert für dasselbe Wort -> ersetzen oder dazu."""
        if antwort in ERSETZEN:
            modus = "ersetzen"
        elif antwort in DAZU:
            modus = "dazu"
        elif antwort in NEIN:
            self.wartet = None
            return "Nicht gespeichert."
        elif self._andere_absicht(text):
            return self._verlassen(text)
        else:
            return "Bitte mit ersetzen oder dazu antworten. ('abbrechen' = nichts speichern)"
        self.wartet = None
        k = w["k"]
        k["modus"], k["regel_neu"] = modus, modus
        return self._weiter(k)

    def _antwort_deixis(self, w, text, antwort):
        if self._andere_absicht(text):
            return self._verlassen(text)
        name, meldung = self._nur_name(text, self._deixis_frage(w["a"]))
        if meldung:
            return meldung
        self.wartet = None
        a = w["a"]
        k = Verstehen.aussage(name, IST_EIN, [a["kategorie"]], artikel=a["artikel"])
        if a.get("vermutet"):
            k["vermutet"] = True
        return self._weiter(k)

    def _antwort_benennen(self, w, text, antwort):
        if self._andere_absicht(text):
            return self._verlassen(text)
        name, meldung = self._nur_name(text, self._benennen_frage(w["a"]))
        if meldung:
            return meldung
        self.wartet = None
        a = w["a"]
        neue = [Verstehen.aussage(a["von"], a["wort"], [name], mein=a["mein"])]
        if a["kategorie"]:
            neu = Verstehen.aussage(name, IST_EIN, [a["kategorie"]], artikel=a["artikel"])
            if a.get("vermutet"):
                neu["vermutet"] = True
            neue.append(neu)
        if w.get("danach"):                            # die Aussage, für die der Name fehlte
            neue.append(w["danach"])
        self.schlange = neue + self.schlange
        return ""

    def _antwort_rueckwort(self, w, text, antwort):
        """Entscheidung 4: Name der Gegenrichtung erst fragen, wenn er gebraucht wird."""
        wahl = self._wahl(antwort, len(w["kandidaten"]))
        if wahl is None:
            if self._andere_absicht(text):
                return self._verlassen(text)
            return self._wahl_hinweis(len(w["kandidaten"]))
        self.wartet = None
        a = w["a"]
        if wahl < 0:
            return self.f.nichts(a, w["bezug"], [])
        anderes = self.a.kanonisch(w["kandidaten"][wahl]["wort"])

        def speichern():
            wid = self._wortknoten(a["wort"])
            bid = self.s.neue_beziehung(wid, RUECKRICHTUNG, self.s.wort(anderes)["id"],
                                        BESTAETIGT, QUELLE_INHABER)
            return [(bid, ERGAENZT)], ""
        ok, meldung = self._ausfuehren(speichern)
        if not ok:
            return meldung
        return (f"Gemerkt: „{self.f.wort(a['wort'])}“ ist die Gegenrichtung von "
                f"„{self.f.wort(anderes)}“.\n" + self._frage(a))

    def _antwort_dieselbe(self, w, text, antwort):
        jn = KLARTEXT_DIESELBE.get(antwort.rstrip(".!"), None)  # [TE] ab 1.28: Klartext-Knöpfe
        jn = self._ja_nein(antwort) if jn is None else jn
        if jn is None:
            if self._andere_absicht(text):
                return self._verlassen(text)
            return "Bitte mit ja (dasselbe) oder nein (ein anderer Eintrag) antworten."
        self.wartet = None
        k = w["k"]
        z = k["ziele"][w["i"]]
        if jn:
            z["geklaert"] = True
        else:
            k["ziele"][w["i"]] = {"e": None, "bezeichnung": z["e"]["bezeichnung"], "typ": UNBESTIMMT,
                                  "inhalt": {}, "geklaert": True}
        return self._weiter(k)

    def _antwort_ich_bin(self, w, text, antwort):
        """[TE] "Ich bin Schmied": 1 = so heißt du, 2 = das bist du (z. B. Beruf)."""
        self.wartet = None
        if antwort == "1":
            return self._name(w["name"])
        if antwort == "2":
            return self._weiter(Verstehen.aussage("ich", BERUF, [w["name"]]))
        if antwort == "3":
            return self._weiter(Verstehen.aussage("ich", IST_EIN, [w["name"]], artikel=""))
        if self._andere_absicht(text):
            return self._verlassen(text)
        self.wartet = w
        return "Bitte 1, 2 oder 3 eingeben. ('abbrechen' = nichts speichern)"

    def _antwort_welcher(self, w, text, antwort):
        """Mehrere passen zu "mein Bruder" - welcher ist gemeint?"""
        wahl = self._wahl(antwort, len(w["kandidaten"]), ja_erlaubt=False)
        if wahl is None or wahl < 0:
            if wahl is None and self._andere_absicht(text):
                return self._verlassen(text)
            if wahl is not None:
                self.wartet = None
                return "Nicht gespeichert."
            return self._wahl_hinweis(len(w["kandidaten"]))
        self.wartet = None
        k = w["k"]
        k["von_e"] = self.s.aktuell(w["kandidaten"][wahl])
        return self._weiter(k)

    def _antwort_welche_falsch(self, w, text, antwort):
        wahl = self._wahl(antwort, len(w["fakten"]), ja_erlaubt=False)
        if wahl is None:
            if self._andere_absicht(text):
                return self._verlassen(text)
            return self._wahl_hinweis(len(w["fakten"]))
        self.wartet = None
        if wahl < 0:
            return "In Ordnung, ich ändere nichts."
        return self._widerlegen_frage(self.s.beziehung(w["fakten"][wahl]), w["mehr"])

    def _antwort_bedeutung(self, w, text, antwort):
        """Gesamtplan Punkt 19: "Was meinst du mit „Herr Wölkchen“?" - deine
        Erklärung wird zu einer Aussage (wenn ich sie verstehe) oder als
        Bedeutung gespeichert. Gespeichert wird erst nach deinem "ja"."""
        if not text:
            return f"Eine leere Eingabe erklärt nichts. Was meinst du mit „{w['begriff']}“?"
        if self._andere_absicht(text, aussagen=False):
            return self._verlassen(text)
        self.wartet = None
        begriff = w["begriff"]
        satz = self._erklaerung_als_satz(begriff, text)
        self._schritt("Evidenz", f"deine Erklärung: „{text}“")
        a = self.v.verstehe(satz)
        if a is not None and a["art"] == "aussage" and w.get("e") is None:
            return self._weiter(dict(a))
        if w.get("e") is None and FAKT_VERB.search(satz):
            vorschlag = self._verstehen_lassen(satz)
            if vorschlag is not None:
                return self._weiter(vorschlag)
        return self._bedeutung_vorlegen(begriff, text.strip().rstrip("."), w.get("e"))

    def _antwort_pruefen(self, w, text, antwort):
        """"prüfe vermutungen": eine nach der anderen - ja / nein / weiter."""
        b = self.s.beziehung(w["liste"][w["i"]])
        jn = self._ja_nein(antwort)
        satz = self.f.satz(b, False)
        if jn is None and antwort not in ("weiter", "w", "später", "spaeter", "überspringen", "offen"):
            if self._andere_absicht(text):
                return self._verlassen(text, "(Prüfen beendet.)")
            return "Bitte mit ja, nein oder weiter antworten. ('abbrechen' = Prüfen beenden)"
        meldung = "Bleibt offen."
        if jn is not None:
            self.beleg_text = [f"prüfe vermutungen: „{satz}“ – Antwort: {text}"]
            neu = BESTAETIGT if jn else WIDERLEGT

            def speichern():
                if not jn:
                    self.s.belege_verwerfen(self.s.gleiche_kette(b["id"]))
                nb = self.s.neuer_zustand(b, neu, QUELLE_INHABER)
                return [(nb, BESTAETIGT_WIRKUNG if jn else WIDERSPRICHT)], ""
            ok, fehler = self._ausfuehren(speichern)
            meldung = fehler if not ok else ("Bestätigt." if jn else "Als widerlegt markiert (bleibt im Verlauf).")
        w["i"] += 1
        if w["i"] < len(w["liste"]):
            return meldung + "\n" + self._pruef_frage()
        self.wartet = None
        return meldung + "\nFertig – alle Vermutungen angesehen."

    # ------------------------------ Hilfen ------------------------------
    def _nur_name(self, text, frage):
        """[TE] Antwort auf eine Namensfrage prüfen: leer, eine Frage oder ein
        Satz, den ich anders verstehe, ist kein Name. Liefert (name, meldung)."""
        roh = self.v.ohne_gruss(text.strip())[2].strip()
        if roh.endswith("?"):
            return None, "Das ist eine Frage, kein Name. " + frage
        absicht = self.v.verstehe(roh) if roh else None
        if absicht is not None and absicht["art"] not in ("name", "ich_bin"):
            return None, "Das klingt nicht nach einem Namen. " + frage
        name = re.sub(rf"^(?:ich {HEISS}|ich bin|mein name (?:ist|lautet)|(?:er|sie|es) {HEISS}"
                      r"|(?:das|dies) ist|(?:er|sie|es) ist)\s+", "", roh.rstrip(".!").strip(), flags=re.I).strip()
        name = Verstehen._ohne_namenzusatz(name)
        if not name:
            return None, "Eine leere Eingabe ist kein Name. " + frage
        if self._ja_nein(name) is not None:
            return None, "Ich brauche einen Namen (oder 'abbrechen'). " + frage
        if re.match(rf"{MEIN}\b", name, re.I) or name.lower() in PRONOMEN or re.search(r"\d", name):
            return None, "Das klingt nicht nach einem Namen. " + frage
        if name.islower():                      # "dennis" -> "Dennis"
            name = " ".join(t if t in NAMENSTEILCHEN else t[:1].upper() + t[1:] for t in name.split())
        return name, None

    def _wahl(self, antwort, anzahl, ja_erlaubt=True):
        """ja (bei einem Vorschlag) oder Nummer -> Index; nein -> -1; sonst None."""
        jn = self._ja_nein(antwort)
        if jn is False:
            return -1
        if ja_erlaubt and anzahl == 1 and jn is True:
            return 0
        if antwort.isdigit() and 1 <= int(antwort) <= anzahl:
            return int(antwort) - 1
        return None

    @staticmethod
    def _wahl_hinweis(anzahl):
        if anzahl == 1:
            return "Bitte mit ja oder nein antworten."
        return f"Bitte eine Nummer (1 bis {anzahl}) oder nein eingeben."

    @staticmethod
    def _nummern(zeilen):
        return "\n".join(f"  {nr}) {z}" for nr, z in enumerate(zeilen, 1))

    def _bestaetigen(self, satz, speichern, frage="Soll ich das speichern?", quelle=QUELLE_INHABER):
        f = getattr(self, "_freigabe", None)    # [TE] ab 1.28: Eingang über die Prüfliste - dein „gut“
        if f is not None:                       # war schon die Freigabe, kein zweites „ja“
            self._freigabe = None
            return self._freigabe_speichern(f, satz, speichern, quelle)
        self.wartet = {"art": "ja_nein", "speichern": speichern, "quelle": quelle, "frage": frage}
        self._schritt("Vorlage", "dir zur Entscheidung vorgelegt – gespeichert wird erst nach „ja“")
        return f"{satz}\n{frage} (ja/nein)"

    def _ausfuehren(self, speichern, quelle=QUELLE_INHABER):
        """Freigegebene Änderung ausführen, Beleg anlegen (Originalsatz +
        Wirkung) und festschreiben. Liefert (ok, meldung).
        speichern() liefert [(ziel, wirkung)] oder ([(ziel, wirkung)], meldung)."""
        try:
            bis = self.s.db.execute("SELECT COALESCE(MAX(rowid), 0) FROM eintrag").fetchone()[0]   # [TE] 1.20
            bis_b = self.s.db.execute("SELECT COALESCE(MAX(rowid), 0) FROM beziehung").fetchone()[0]   # [TE] 1.28
            self._ohne_bereichsfrage = False    # [TE] ab 1.23: speichern() darf die Bereichsfrage abstellen
            self._satzform_neu_gelernt = False  # [TE] ab 1.24: _schreiben() meldet eine neue Satzform
            self._kein_protokoll = False        # [TE] ab 1.28: speichern() darf das Merken abstellen
            ergebnis = speichern()
            wirkungen, meldung = (ergebnis if isinstance(ergebnis, tuple)
                                  else (ergebnis or [], "Gespeichert."))
            beleg = self.s.neuer_beleg(self._original(), quelle, wirkungen) if wirkungen else None
            self.s.festschreiben()
        except Schutzregel as fehler:
            self.s.verwerfen()
            return False, f"Nicht gespeichert: {fehler}"
        except Exception:
            self.s.verwerfen()
            raise
        self._entscheidung_merken(beleg, bis, bis_b, wirkungen)   # [TE] ab 1.28: zum Zurücknehmen
        if wirkungen:
            self.letzte_fakten, self.letzte_art = [z for z, w in wirkungen], "gespeichert"
            self._schritt("Neuer Zustand", "gespeichert – mit Beleg (dein Satz, Zeitpunkt, Wirkung)")
        if self._satzform_neu_gelernt:          # [TE] ab 1.24: neue Satzform -> deine Texte noch einmal lesen
            self._satzform_neu_gelernt = False
            meldung += self._nach_neuer_satzform()
        neu = [] if self._ohne_bereichsfrage or self._im_pruef_lauf() else self._neue_bezugspunkte(bis)
        #   [TE] ab 1.20 einmal nach dem Bereich fragen (1.23: nicht bei Regeln und Ausgang;
        #   1.24: ein Prüflisten-Lauf fragt am Ende einmal für alles Neue)
        geerbt = [i for i in neu if self.bereich_wirksam(i)]   # [TE] ab 1.29 (B3): Bereich vom Knotenpunkt
        if geerbt:
            neu = [i for i in neu if i not in set(geerbt)]
            meldung += "".join("\n" + z for z in self._geerbt_zeile(geerbt))
        if neu and self.wartet is None:
            self.wartet = {"art": "bereich", "ids": neu}
            namen = ", ".join(self.s.aktuell(i)["bezeichnung"] for i in neu[:5]) + (" …" if len(neu) > 5 else "")
            meldung += (f"\nBereich für {namen}? privat · Arbeit · öffentlich (auch mehrere, z. B. privat öffentlich)"
                        " · überspringen")
        return True, meldung

    @staticmethod
    def _pflichtfrage(feld):
        frage = FELD_FRAGEN.get(feld, f"Was ist {schoen(feld)}?")
        return f"{frage}  ('abbrechen' = nicht speichern)"

    @staticmethod
    def _deixis_frage(a):
        return f"{'Welche' if a['artikel'] == 'eine' else 'Welcher'} {a['kategorie']}?"

    def _benennen_frage(self, a):
        if a["von"].lower() in ICH_WOERTER:
            return f"Wie heißt {self.f.dein(a['mein'], gross=False)} {self.f.wort(a['wort'])}?"
        return f"Wie heißt {self.f.wort(a['wort'])} von {a['von']}?"

    @staticmethod
    def _name_bekannt(ich):
        return ich is not None and ich["bezeichnung"] != INHABER_PLATZHALTER

    def _kennzeichen(self, e):
        nachbarn = self.a.nachbarn(e["id"])
        return self.f.satz(nachbarn[0]["b"], False) if nachbarn else e["typ"]

    def _mehrdeutig(self, text, treffer):
        liste = "; ".join(f"{self.f.name(e)} ({self._kennzeichen(e)})" for e in treffer)
        return f"„{text.strip()}“ passt zu mehreren Einträgen: {liste}.\nBitte genauer angeben."

    def _eindeutig(self, text):
        """Findet genau einen Eintrag oder sagt, warum nicht (nicht raten)."""
        treffer = self.a.finde(text)
        if not treffer:
            m = re.fullmatch(rf"({MEIN})\s+(\w+)", text.strip(), re.I)
            if m:
                wort = self.f.wort(m.group(2).lower())
                return None, (f"Wer „{text.strip()}“ ist, steht noch nicht im Speicher.\n"
                              f"Du kannst es mir sagen, z. B.: {m.group(1).capitalize()} {wort} heißt …")
            return None, f"„{text.strip()}“ steht nicht im Speicher."
        if len(treffer) > 1:
            return None, self._mehrdeutig(text, treffer)
        return treffer[0], None

    def _wortknoten(self, w):
        """Knoten eines Beziehungsworts; legt ihn an, wenn es neu ist."""
        w = self.a.kanonisch(w)
        knoten = self.s.wort(w)
        return knoten["id"] if knoten else self.s.neu(w, WORT_TYP, {}, BESTAETIGT, QUELLE_INHABER)

    def _gleich_merken(self, neu, grundwort):
        def speichern():
            wid = self.s.neu(neu.lower(), WORT_TYP, {}, BESTAETIGT, QUELLE_INHABER)
            bid = self.s.neue_beziehung(wid, GLEICH_WIE, self.s.wort(grundwort)["id"],
                                        BESTAETIGT, QUELLE_INHABER)
            return [(bid, ERGAENZT)], ""
        ok, meldung = self._ausfuehren(speichern)
        if not ok:
            return meldung
        return f"Gemerkt: „{self.f.wort(neu.lower())}“ = „{self.f.wort(grundwort)}“."

    def _synonym_text(self, w, vorschlaege):
        if len(vorschlaege) == 1:
            return (f"Ist „{self.f.wort(w)}“ dasselbe wie „{self.f.wort(vorschlaege[0])}“? (ja/nein)")
        return (f"Ist „{self.f.wort(w)}“ dasselbe wie eines davon?\n"
                + self._nummern(self.f.wort(v) for v in vorschlaege) + "\n(Nummer oder nein)")

    def antwortknoepfe(self):
        """Modul M1.3: passende Knöpfe zur offenen Rückfrage (tippen geht auch)."""
        w = self.wartet
        if w is None:
            return []
        art = w["art"]
        if art == "ja_nein":                    # [TE] ab 1.28: Klartext statt ja/nein, wo es ums Speichern geht
            return ["speichern", "nicht speichern"] if w.get("frage") == "Soll ich das speichern?" else ["ja", "nein"]
        if art == "bereich":                    # [TE] ab 1.20
            return ["privat", "Arbeit", "öffentlich", "alle drei", "überspringen"]
        if art == "pruefen":
            return ["ja", "nein", "weiter", "abbrechen"]
        if art == "mehrere":
            return ["ersetzen", "dazu", "abbrechen"]
        if art == "ich_bin":
            return ["1", "2", "3", "abbrechen"]
        if art == "doppelt":                    # [TE] ab 1.29
            return ["derselbe", "verschieden", "später", "abbrechen"]
        if art == "dieselbe":                   # [TE] ab 1.28: Klartext
            return ["gleicher Eintrag", "neuer Eintrag", "abbrechen"]
        if art == "pruef_einzeln":
            return ["speichern", "nicht speichern", "später", "abbrechen"]
        if art == "eingang_weiter":
            return ["weiter", "alle gut", "abbrechen"]
        if art == "eintrag_wahl":
            return [str(i) for i in range(1, min(len(w["kandidaten"]), 9) + 1)] + ["abbrechen"]
        if art == "bezug_wahl":
            return [str(i) for i in range(1, min(len(w["kandidaten"]), 9) + 1)] + ["neu", "abbrechen"]
        liste = w.get("vorschlaege") or w.get("kandidaten") or w.get("fakten")
        if art in ("synonym", "rueckwort", "welche_falsch", "welcher", "welche_beziehung") and liste:
            if len(liste) == 1 and art in ("synonym", "rueckwort"):
                return ["ja", "nein"]
            nummern = [str(i) for i in range(1, min(len(liste), 9) + 1)]
            return nummern + (["nein"] if art in ("synonym", "rueckwort") else ["abbrechen"])
        return ["abbrechen"]

    # ------------------------- Lernen: Aussagen -------------------------
    def _weiter(self, k):
        """Aussage prüfen und vorlegen. Läuft nach jeder Rückfrage weiter:
        1 Bezugspunkt, 2 Beziehungswort, 3 Ziele, 4 schon da?, 5 ersetzen/dazu, 6 vorlegen."""
        if not k["werte"]:
            return NICHT_ERKANNT
        # 1. Bezugspunkt ("von")
        if "von_e" not in k:
            if k.get("von_ref"):
                rueckfrage = self._bezug_aus_ref(k)
                if rueckfrage is not None:
                    return rueckfrage
            elif k["von"].lower() in ICH_WOERTER:
                k["von_e"] = self.s.inhaber()
            else:
                treffer = self.a.finde(k["von"])
                if len(treffer) > 1:
                    return self._mehrdeutig(k["von"], treffer)
                k["von_e"] = treffer[0] if treffer else None       # None = neu anlegen
                if k["von_e"] is None:                              # [TE] "Das Buch" -> "Buch"
                    k["von"] = re.sub(r"^(?:der|die|das|den|dem)\s+(?=\S)", "", k["von"], flags=re.I)
            self._schritt("Bezugspunkt", self._von_name(k) + ("" if k["von_e"] is not None else " (neu)"))
        # 2. Beziehungswort: eingebaut, bekannt, ähnlich (einmal fragen) oder neu
        w = k["wort"]
        if w not in EINGEBAUT and not k.get("wort_geklaert"):
            k["wort_geklaert"] = True
            if not self.a.bekannt(w):
                aehnlich = self.a.aehnliche(w)
                if aehnlich:
                    self.wartet = {"art": "synonym", "k": k, "neu": w, "vorschlaege": aehnlich}
                    return self._synonym_text(w, aehnlich)
        k["kanon"] = self.a.kanonisch(w)
        # 3. Ziele: vorhandener Eintrag (nur bei genau gleicher Bezeichnung) oder neu
        if "ziele" not in k:
            ziele = []
            for wert in k["werte"]:
                ziel, meldung = self._ziel_fuer_wert(wert, k)
                if meldung:
                    return meldung
                if not any(z["e"] is not None and ziel["e"] is not None and z["e"]["id"] == ziel["e"]["id"]
                           for z in ziele):
                    ziele.append(ziel)
            k["ziele"] = ziele
            self._schritt("Verbindung", f"{self.f.wort(k['kanon'])} -> "
                          + ", ".join(self._ziel_name(z, self.f) for z in ziele))
        if k["von_e"] is not None and any(z["e"] is not None and z["e"]["id"] == k["von_e"]["id"]
                                          for z in k["ziele"]):
            return (f"Das wäre eine Beziehung von {self.f.name(k['von_e'])} zu sich selbst – "
                    "das speichere ich nicht.")
        for i, z in enumerate(k["ziele"]):       # [TE] gleicher Name = derselbe Eintrag? Nicht raten.
            if z.get("gleichnamig") and not z.get("geklaert") and self._eingang_gleicher_name(z, k):
                z["geklaert"] = True            # [TE] ab 1.28 (A7): exakt gleicher Name aus derselben Eingang-Datei
                self._schritt("Prüfung", f"„{z['e']['bezeichnung']}“ – gleicher Name aus derselben "
                                         "Eingang-Datei: derselbe Eintrag")
            if z.get("gleichnamig") and not z.get("geklaert") and k["kanon"] not in FESTE_WOERTER:
                bekannt = [n for n in self.a.nachbarn(z["e"]["id"]) if n["wort"] not in FESTE_WOERTER]
                schon_verbunden = k["von_e"] is not None and any(
                    n["anderer"] == k["von_e"]["id"] for n in self.a.nachbarn(z["e"]["id"]))
                if bekannt and not schon_verbunden:
                    self.wartet = {"art": "dieselbe", "k": k, "i": i}
                    self._schritt("Lücke", f"„{z['e']['bezeichnung']}“ gibt es schon – derselbe? -> Rückfrage")
                    return (f"„{z['e']['bezeichnung']}“ steht schon im Speicher: "
                            + "; ".join(self.f.satz(n["b"], False) for n in bekannt[:3]) + ".\n"
                            "Meinst du dieselbe Person bzw. dasselbe? "
                            "(ja = dasselbe · nein = ein anderer Eintrag mit gleichem Namen)")
        # 4. Steht das schon im Speicher?
        von_e, wort = k["von_e"], k["kanon"]
        if "schon" not in k:
            k["schon"], k["schon_b"] = [], []
            if von_e is not None:
                vorhanden = {e["id"]: b for e, b in self.a.folge(von_e["id"], wort)
                             if gleiche_bedingung(b, k.get("bedingung"))}   # [TE] ab 1.5: gleiche Bedingung
                k["schon"] = [z for z in k["ziele"] if z["e"] is not None and z["e"]["id"] in vorhanden]
                k["schon_b"] = [vorhanden[z["e"]["id"]] for z in k["schon"]]
                schon_ids = {id(z) for z in k["schon"]}
                k["ziele"] = [z for z in k["ziele"] if id(z) not in schon_ids]
            if not k["ziele"] and k.get("laut"):        # [TE] ab 1.6: weitere Quelle für Bekanntes
                return self._beleg_dazu(k)
            if not k["ziele"]:
                self._schritt("Prüfung", "steht schon im Speicher")
                if k.get("pruefliste"):             # [TE] ab 1.24: Prüfliste - stand schon da
                    self._pruef_erledigen(k["pruefliste"], "bekannt")
                vermutete = [b for b in k["schon_b"] if b["status"] == VERMUTET]
                if vermutete and not k.get("vermutet"):
                    return self._aufwerten(vermutete, "Das steht schon im Speicher – bisher nur als Vermutung:")
                if vermutete and len(vermutete) == len(k["schon_b"]):
                    return "Das steht schon im Speicher (als Vermutung)."
                return "Das steht schon im Speicher."
        # 5. Gibt es für dieses Wort schon andere Werte? -> ersetzen oder dazu (Entscheidung 3)
        if "modus" not in k:
            andere = []
            if von_e is not None and wort not in EINGEBAUT:
                schon = {z["e"]["id"] for z in k["schon"]}
                alle = [(e, b) for e, b in self.a.folge(von_e["id"], wort) if e["id"] not in schon]
                # [TE] ab 1.5 (Regel 7): andere Bedingung = aufspalten, nicht ersetzen
                andere = [(e, b) for e, b in alle if gleiche_bedingung(b, k.get("bedingung"))]
                k["daneben"] = [(e, b) for e, b in alle if not gleiche_bedingung(b, k.get("bedingung"))]
            k["andere"] = andere
            if not andere:
                k["modus"] = "dazu"
            elif k.get("vermutet") and all(b["status"] == BESTAETIGT for e, b in andere):
                k["modus"], k["andere"] = "dazu", []           # Schutzregel (Gesamtplan Punkt 9)
                k["schutz"] = ", ".join(self.f.name(e) for e, b in andere)
            else:
                regel = json.loads(self.s.wort(wort)["inhalt"]).get("bei_neuem_wert")
                fremd = k.get("laut") or any(b["quelle"] != k.get("quelle", QUELLE_INHABER) for e, b in andere)
                if regel and fremd:                     # [TE] ab 1.6 (Regel 6): neu schlägt nicht automatisch alt
                    self._schritt("Prüfung", "andere Quelle – gemerkte Regel gilt hier nicht, du entscheidest")
                    regel = None
                if regel:
                    k["modus"] = regel
                else:
                    self.wartet = {"art": "mehrere", "k": k}
                    self._schritt("Prüfung", "anderer Wert steht schon da -> ersetzen oder dazu?")
                    return self._mehrere_text(k)
        # 6. Vorlegen - gespeichert wird erst nach "ja"
        return self._vorlegen(k)

    def _bezug_aus_ref(self, k):
        """[TE] "Mein Bruder wohnt in Iserlohn": wer ist dein Bruder? Genau einer
        -> der; mehrere -> fragen; keiner -> erst den Namen erfahren. Liefert
        eine Rückfrage oder None (dann steht k["von_e"] fest)."""
        ref = k["von_ref"]
        ich = self.s.inhaber()
        treffer = ([e for e, b in self.a.folge(ich["id"], ref["wort"])]
                   if self.a.bekannt(ref["wort"]) else [])
        if ref.get("name"):                      # "Mein Bruder Tim wohnt in Iserlohn."
            treffer = [e for e in treffer if e["bezeichnung"].lower() == ref["name"].lower()
                       or set(woerter(ref["name"])) <= set(woerter(e["bezeichnung"]))]
            if not treffer:
                if k.get("benennen_gefragt"):
                    return ("Ohne diese Angabe kann ich das nicht speichern: "
                            + self.f.satz_aus(k["von"], k["wort"], ", ".join(k["werte"])) + ".")
                k["benennen_gefragt"] = True     # erst "Bruder von Dennis: Tim", dann die Aussage
                self.schlange[:0] = [Verstehen.aussage("ich", ref["wort"], [ref["name"]], mein=ref["mein"]), k]
                self._schritt("Lücke", f"„{ref['name']}“ ist noch nicht als {self.f.wort(ref['wort'])} "
                                       "gespeichert – das lege ich zuerst vor")
                return ""
        if len(treffer) == 1:
            k["von_e"] = treffer[0]
            return None
        if len(treffer) > 1:
            self.wartet = {"art": "welcher", "k": k, "kandidaten": [e["id"] for e in treffer]}
            return (f"Wen meinst du mit „{k['von']}“?\n" + self._nummern(self.f.name(e) for e in treffer)
                    + "\n(Nummer oder abbrechen)")
        for i, s in enumerate(self.schlange):       # benennt ihn ein späterer Satz? Dann den zuerst.
            a = self.v.verstehe(s) if isinstance(s, str) else (s if isinstance(s, dict) else None)
            if (a and a.get("art") == "aussage" and a["von"].lower() in ICH_WOERTER
                    and self.a.kanonisch(a["wort"]) == self.a.kanonisch(ref["wort"])):
                self.schlange.pop(i)
                self.schlange[:0] = [a, k]
                self._schritt("Lücke", f"„{k['von']}“ hat noch keinen Namen – der Satz mit dem Namen kommt zuerst")
                return ""
        if k.get("benennen_gefragt"):
            return ("Ohne den Namen kann ich das nicht speichern: "
                    + self.f.satz_aus(k["von"], k["wort"], ", ".join(k["werte"])) + ".")
        k["benennen_gefragt"] = True
        a = {"art": "benennen", "von": "ich", "wort": ref["wort"], "mein": ref["mein"],
             "kategorie": None, "artikel": None}
        self.wartet = {"art": "benennen", "a": a, "danach": k}
        self._schritt("Lücke", f"wer ist „{k['von']}“? -> Rückfrage")
        return self._benennen_frage(a)

    def _benennen(self, a):
        """"Mein Hund ist ein Dackel.": Ist der Hund schon bekannt (genau einer),
        gilt die Aussage für ihn - sonst frage ich nach dem Namen."""
        treffer = []
        if a["von"].lower() in ICH_WOERTER and self.a.bekannt(a["wort"]):
            treffer = [e for e, b in self.a.folge(self.s.inhaber()["id"], a["wort"])]
        if a.get("warten_versucht") and not a["kategorie"] and treffer:
            return ""                           # der Name kam im nächsten Satz - erledigt
        if a["kategorie"] and treffer:
            if len(treffer) == 1:
                k = Verstehen.aussage(treffer[0]["bezeichnung"], IST_EIN, [a["kategorie"]],
                                      artikel=a["artikel"])
                k["von_e"] = treffer[0]
                if a.get("vermutet"):
                    k["vermutet"] = True
                return self._weiter(k)
        if a["von"].lower() in ICH_WOERTER and not a.get("warten_versucht"):
            for i, s in enumerate(self.schlange):   # benennt ihn ein späterer Satz? Dann den zuerst.
                b = self.v.verstehe(s) if isinstance(s, str) else (s if isinstance(s, dict) else None)
                if (b and b.get("art") == "aussage" and b["von"].lower() in ICH_WOERTER
                        and self.a.kanonisch(b["wort"]) == self.a.kanonisch(a["wort"])):
                    self.schlange.pop(i)
                    self.schlange[:0] = [b, dict(a, warten_versucht=True)]
                    self._schritt("Lücke", "der Name steht im nächsten Satz – den nehme ich zuerst")
                    return ""
        self.wartet = {"art": "benennen", "a": a}
        self._schritt("Lücke", "der Name fehlt -> Rückfrage")
        return self._benennen_frage(a)

    def _ziel_fuer_wert(self, wert, k):
        """[TE] Einen vorhandenen Eintrag nur bei genau gleicher Bezeichnung
        nehmen (nicht raten), sonst einen neuen vorschlagen."""
        wl, wort = wert.lower(), k["kanon"]
        if wl in ICH_WOERTER:
            return {"e": self.s.inhaber()}, None
        m = re.fullmatch(rf"({MEIN})\s+(\w+)", wert.strip(), re.I)
        if m:                                   # "GroTeck gehört zu meinem Bruder"
            treffer = self.a.finde(wert)
            if len(treffer) == 1:
                return {"e": treffer[0]}, None
            if treffer:
                return None, self._mehrdeutig(wert, treffer)
            return None, (f"Wen meinst du mit „{wert}“? Sag mir zuerst den Namen, z. B.: "
                          f"{m.group(1).capitalize()} {self.f.wort(m.group(2).lower())} heißt …")
        gleich = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == wl
                  and e["typ"] != INHABER_TYP]  # [TE] "Mein Sohn heißt Dennis" ist nicht Dennis selbst
        if self.a.ist_namenswort(wort):
            namen = [e for e in gleich if e["typ"] == NAME_TYP]
            if namen:
                return {"e": namen[0]}, None
            return {"e": None, "bezeichnung": wert, "typ": NAME_TYP, "inhalt": {}}, None
        gleich = [e for e in gleich if e["typ"] != NAME_TYP]
        if len(gleich) > 1:
            return None, self._mehrdeutig(wert, gleich)
        if gleich:
            return {"e": gleich[0], "gleichnamig": gleich[0]["typ"] == UNBESTIMMT}, None
        if wort == IST_EIN:
            artikel = k.get("artikel")
            return {"e": None, "bezeichnung": wert, "typ": KATEGORIE,
                    "inhalt": {"artikel": artikel if artikel is not None else "ein"}}, None
        return {"e": None, "bezeichnung": wert, "typ": UNBESTIMMT, "inhalt": {}}, None

    def _von_name(self, k):
        return self.f.name(k["von_e"]) if k.get("von_e") is not None else k["von"]

    @staticmethod
    def _ziel_name(z, f):
        return f.name(z["e"]) if z["e"] is not None else z["bezeichnung"]

    def _mehrere_text(self, k):
        wort = self.f.wort(k["kanon"])
        alt = ", ".join(self.f.name(e) for e, b in k["andere"])
        neu = ", ".join(self._ziel_name(z, self.f) for z in k["ziele"])
        wenn = f" (wenn {k['bedingung']})" if k.get("bedingung") else ""
        return (f"Im Speicher steht schon: {wort} von {self._von_name(k)}{wenn}: {alt}.\n"
                f"Neu: {neu}.\n"
                f"ersetzen oder dazu?\n"
                f"  ersetzen = {neu} gilt ab jetzt, {alt} bleibt als „veraltet“ erhalten\n"
                f"  dazu     = beides gilt\n"
                f"(Die Antwort merke ich mir für „{wort}“.)")

    def _vorlegen(self, k):
        von, wort = self._von_name(k), k["kanon"]
        kreis = self._kreis_neu(k)              # [TE] ab 1.29 (B1.5): Kreis? zeigen und STOPP
        if kreis:
            return kreis
        artikel = k.get("artikel") if k.get("artikel") is not None else "ein"
        if wort in EINGEBAUT:
            zeilen = [self.f.satz_aus(von, wort, self._ziel_name(z, self.f), artikel) for z in k["ziele"]]
        else:
            zeilen = [self.f.satz_aus(von, wort, ", ".join(self._ziel_name(z, self.f) for z in k["ziele"]))]
        if k.get("bedingung"):                  # [TE] ab 1.5 (Regel 7)
            zeilen = [z + f" (wenn {k['bedingung']})" for z in zeilen]
        if k.get("laut"):                      # [TE] ab 1.6 (Regel 6)
            zeilen.append(f"Quelle: {k['quelle']}" + self._ursprung_text(k["quelle"]))
        if k.get("daneben"):
            zeilen.append("Daneben bleibt bestehen (andere Bedingung, wird nicht ersetzt): "
                          + ", ".join(self.f.name(e) + (self.f.bedingung(b) or " (ohne Bedingung)")
                                      for e, b in k["daneben"]) + ".")
        if k["schon"]:
            zeilen.append("Steht schon im Speicher: "
                          + ", ".join(self._ziel_name(z, self.f) for z in k["schon"]) + ".")
        neu = ([k["von"]] if k["von_e"] is None else []) + [z["bezeichnung"] for z in k["ziele"] if z["e"] is None]
        if neu:
            zeilen.append(f"Neu im Speicher: {', '.join(neu)}.")
        if wort not in EINGEBAUT and not self.a.bekannt(wort):
            zeilen.append(f"Neues Beziehungswort: {self.f.wort(wort)}.")
        if k["modus"] == "ersetzen" and k["andere"]:
            schutz = [e for e, b in k["andere"] if k.get("vermutet") and b["status"] == BESTAETIGT]
            ersetzt = [e for e, b in k["andere"] if e not in schutz]
            if ersetzt:
                zeilen.append(f"Ersetzt: {', '.join(self.f.name(e) for e in ersetzt)}"
                              " – bleibt als „veraltet“ erhalten.")
            if schutz:
                zeilen.append(f"Bestätigt bleibt: {', '.join(self.f.name(e) for e in schutz)}"
                              " – eine Vermutung ersetzt nichts Bestätigtes.")
        if k.get("regel_neu"):
            zeilen.append(f"Für „{self.f.wort(wort)}“ merke ich mir: bei neuem Wert „{k['regel_neu']}“.")
        if k.get("vermutet"):
            zeilen.append("Als Vermutung (Zustand „vermutet“) – später prüfbar mit: prüfe vermutungen")
        if k.get("schutz"):
            zeilen.append(f"Bestätigt bleibt: {k['schutz']} – eine Vermutung ersetzt nichts Bestätigtes.")
        if k.get("vom_sprachzentrum"):
            zeilen.insert(0, "So habe ich deinen Satz verstanden (Sprachzentrum - bitte prüfen):")
        if k.get("messgroesse"):                # [TE] ab 1.18 (C2)
            zeilen.append(f"Gemessen als: {k['messgroesse']}  (kein Widerspruch zu Werten mit anderer Messgröße)")
        if k.get("satzform"):                   # [TE] ab 1.17
            zeilen.insert(0, f"Erkannt über deine gelernte {k['satzform']} – bitte prüfen:")
        if k.get("satzform_neu"):
            zeilen.append(f"Dabei lerne ich die Satzform: „{k['satzform_neu']['anzeige']}“  (zeige satzformen)")
        if k.get("pruefliste"):                 # [TE] ab 1.24: aus der Prüfliste - dein „gut“ ist die Freigabe
            return self._pruef_speichern(k, zeilen)
        quelle = k.get("quelle", QUELLE_INHABER)
        if self._ohne_rueckfrage(k):              # [TE] von dir für dieses Wort abgeschaltet
            self._schritt("Bewertung", f"ohne Rückfrage (für „{self.f.wort(wort)}“ so eingestellt)")
            ok, meldung = self._ausfuehren(lambda: self._schreiben(k), quelle)
            if not ok:
                return meldung
            return ("Gespeichert (ohne Rückfrage):\n" + "\n".join(zeilen)
                    + f"\n('frag wieder bei {self.f.wort(wort)}' schaltet die Rückfrage wieder ein)")
        return self._bestaetigen("\n".join(zeilen), lambda: self._schreiben(k), quelle=quelle)

    def _ohne_rueckfrage(self, k):
        """Nur für eigene Sätze in fester Form, nur Neues (nichts ersetzen),
        nur bekannte Wörter - Vorschläge des Sprachzentrums fragen immer."""
        wort = k["kanon"]
        if wort in EINGEBAUT or k.get("vom_sprachzentrum") or k.get("satzform") or k.get("satzform_neu") or k.get("regel_neu") or k.get("schutz") or k.get("laut"):
            return False
        if k["modus"] == "ersetzen" and k["andere"]:
            return False
        knoten = self.s.wort(wort)
        return knoten is not None and bool(json.loads(knoten["inhalt"]).get("ohne_rueckfrage"))

    def _schreiben(self, k):
        s, q, wort = self.s, k.get("quelle", QUELLE_INHABER), k["kanon"]
        status = VERMUTET if k.get("vermutet") else BESTAETIGT
        wirkungen = []
        if k.get("satzform_neu"):                          # [TE] ab 1.17: Satzform lernen (Plan H)
            sf_id = self._satzform_speichern(k["satzform_neu"])
            if sf_id:
                self._satzform_neu_gelernt = True   # [TE] ab 1.24
                wirkungen.append((sf_id, ERGAENZT))
        if k.get("laut") and q != QUELLE_UNBEKANNT and self.a.quelle(q) is None:   # [TE] ab 1.6
            wirkungen.append((self._quellknoten(q), ERGAENZT))
        if wort not in EINGEBAUT:
            if s.wort(wort) is None:                   # neues Beziehungswort anlegen
                wirkungen.append((self._wortknoten(wort), ERGAENZT))
            if k.get("regel_neu"):
                knoten = s.wort(wort)
                inhalt = dict(json.loads(knoten["inhalt"]), bei_neuem_wert=k["regel_neu"])
                s.neue_fassung(knoten, knoten["bezeichnung"], inhalt, BESTAETIGT, q)
                wirkungen.append((knoten["id"], PRAEZISIERT))
        von = k["von_e"]["id"] if k["von_e"] is not None else s.neu(k["von"], UNBESTIMMT, {}, BESTAETIGT, q)
        ziele = [z["e"]["id"] if z["e"] is not None else s.neu(z["bezeichnung"], z["typ"], z["inhalt"],
                                                                 BESTAETIGT, q) for z in k["ziele"]]
        neue = [(von, wort, ziel) for ziel in ziele]
        if k["modus"] == "ersetzen" and k["andere"]:
            alte = [b for e, b in k["andere"]]
            ersetzt = [b for b in alte if not (status == VERMUTET and b["status"] == BESTAETIGT)]
            ids = s.ersetze_beziehungen(alte, neue, status, q, k.get("bedingung"))
            wirkungen += [(b["id"], MACHT_VERALTET) for b in ersetzt]
        else:
            ids = [s.neue_beziehung(v, t, n, status, q, gilt_unter=k.get("bedingung")) for v, t, n in neue]
        if k.get("messgroesse"):                           # [TE] ab 1.18 (C2): [Beziehung] --misst--> [Messgröße]
            mg = k["messgroesse"]
            gleich = [e for e in s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == mg.lower()]
            mg_id = gleich[0]["id"] if gleich else s.neu(mg, UNBESTIMMT, {}, BESTAETIGT, q)
            if s.wort(MISST) is None:
                wirkungen.append((self._wortknoten(MISST), ERGAENZT))
            for i in ids:
                wirkungen.append((s.neue_beziehung(kennung_von(s.beziehung(i)), MISST, mg_id, status, q), ERGAENZT))
        return [(i, ERGAENZT) for i in ids] + wirkungen, \
            "Gespeichert" + (" – als Vermutung." if status == VERMUTET else ".")

    # ---------------------- Quellen (ab 1.6, Blaupause Regel 6) ----------------------
    def _quellknoten(self, name):
        e = self.a.quelle(name)
        return e["id"] if e is not None else self.s.neu(name, QUELLE_TYP, {}, BESTAETIGT, QUELLE_INHABER)

    def _ursprung_text(self, name):
        if name == QUELLE_UNBEKANNT:
            return " – zählt nicht als unabhängiger Ursprung"
        ursprung = self.a.ursprung(name) - {name}
        return f" (Ursprung: {', '.join(sorted(ursprung))})" if ursprung else ""

    def _beleg_dazu(self, k):
        """Gleiche Aussage aus einer weiteren Quelle: nichts Neues im Netz, aber
        ein weiterer Beleg. Ob er zählt, entscheidet der Ursprung (Regel 6)."""
        self._schritt("Prüfung", "steht schon im Speicher – weitere Quelle")
        zeilen = ["Steht schon im Speicher: " + "; ".join(self.f.satz(b) + self.f.herkunft(b) for b in k["schon_b"]),
                  f"Weitere Quelle: {k['quelle']}" + self._ursprung_text(k["quelle"])]
        if k["quelle"] != QUELLE_UNBEKANNT:
            neu = self.a.ursprung(k["quelle"])
            bisher = set()
            for b in k["schon_b"]:
                for x in self.s.belege(self.s.gleiche_kette(b["id"])):
                    if x["status"] == BELEG_GUELTIG:
                        bisher |= self.a.ursprung(x["quelle"])
            if neu <= bisher:
                zeilen.append("Gleicher Ursprung wie bisher – zählt nicht als zusätzlicher Beleg.")

        def speichern():
            wirkungen = [(b["id"], BESTAETIGT_WIRKUNG) for b in k["schon_b"]]
            if k["quelle"] != QUELLE_UNBEKANNT and self.a.quelle(k["quelle"]) is None:
                wirkungen.append((self._quellknoten(k["quelle"]), ERGAENZT))
            return wirkungen, "Als weiterer Beleg vermerkt."
        return self._bestaetigen("\n".join(zeilen), speichern, frage="Soll ich die Quelle als Beleg vermerken?",
                                 quelle=k["quelle"])

    def _quelle_kette(self, a, b):
        a, b = re.sub(r"\s+", " ", a).strip(), re.sub(r"\s+", " ", b).strip()
        if a.lower() == b.lower():
            return "Eine Quelle kann es nicht von sich selbst haben – das speichere ich nicht."
        qa, qb = self.a.quelle(a), self.a.quelle(b)
        if qa is not None and qb is not None and any(
                x["nach"] == qb["id"] for x in self.s.beziehungen(von=qa["id"], typen=[HAT_VON])):
            return "Das steht schon im Speicher."
        zeilen = [f"Quellenkette: {a} hat es von {b}.",
                  f"{a} zählt dann nicht als eigener Ursprung – Belege von {a} gehen auf "
                  + ", ".join(sorted(self.a.ursprung(b))) + " zurück."]

        def speichern():
            von, nach = self._quellknoten(a), self._quellknoten(b)
            return [(self.s.neue_beziehung(von, HAT_VON, nach, BESTAETIGT, QUELLE_INHABER), ERGAENZT)], "Gespeichert."
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _aufwerten(self, liste, vorspann):
        """Vermutung -> bestätigt (neuer Eintrag, der alte bleibt im Verlauf)."""
        zeilen = [vorspann] + [f"  - {self.f.satz(b, False)}" for b in liste]

        def speichern():
            return [(self.s.neuer_zustand(b, BESTAETIGT, QUELLE_INHABER), BESTAETIGT_WIRKUNG)
                    for b in liste], "Jetzt als bestätigt gespeichert."
        return self._bestaetigen("\n".join(zeilen), speichern, frage="Soll ich es jetzt als bestätigt speichern?")

    # ---------------------------- Name ----------------------------
    def _name(self, name, identifizieren=False):
        """"Ich heiße X" / "Ich bin X": der Name ist die Bezeichnung deines Eintrags."""
        name = name.strip().strip("\"'„“”").strip()
        if not name:
            return NICHT_ERKANNT
        ich = self.s.inhaber()

        def speichern():
            alt = ich["bezeichnung"]
            self.s.neue_fassung(ich, name, json.loads(ich["inhalt"]), BESTAETIGT, QUELLE_INHABER)
            if alt == INHABER_PLATZHALTER:
                wirkung = ERGAENZT
            elif set(woerter(alt)) <= set(woerter(name)):
                wirkung = PRAEZISIERT
            else:
                wirkung = MACHT_VERALTET
            return [(ich["id"], wirkung)]
        self._schritt("Bezugspunkt", "du")
        if not self._name_bekannt(ich):
            return self._bestaetigen(f"Du heißt {name}.", speichern)
        if ich["bezeichnung"].lower() == name.lower():
            return "Stimmt – das steht schon im Speicher."
        for e, b in self.a.namen(ich["id"]):
            if e["bezeichnung"].lower() == name.lower():
                return f"Stimmt – {e['bezeichnung']} steht schon als {self.f.wort(b['typ'])} von dir im Speicher."
        if identifizieren and set(woerter(name)) <= set(woerter(ich["bezeichnung"])):
            return f"Stimmt – du bist {ich['bezeichnung']}."
        if identifizieren:                      # [TE] "Ich bin Schmied": Name oder etwas, das du bist?
            self.wartet = {"art": "ich_bin", "name": name}
            self._schritt("Lücke", "Name oder Eigenschaft? -> Rückfrage")
            return (f"Wie meinst du „Ich bin {name}“?\n"
                    f"  1) Du heißt {name} (statt {ich['bezeichnung']}).\n"
                    f"  2) {name} ist dein Beruf.\n"
                    f"  3) Du bist {name} – etwas anderes, zum Beispiel eine Rolle.\n(1, 2 oder 3)")
        return self._bestaetigen(
            f"Im Speicher steht: Du heißt {ich['bezeichnung']}.\nNeu: {name}.\n"
            "Der alte Stand bleibt erhalten, der neue verweist darauf.", speichern)

    def _umbenennen(self, ziel_text, neu):
        ziel, meldung = self._eindeutig(ziel_text)
        if meldung:
            return meldung
        if ziel["typ"] == INHABER_TYP:
            return self._name(neu)
        if ziel["bezeichnung"] == neu:
            return "Das steht schon im Speicher."

        def speichern():
            self.s.neue_fassung(ziel, neu, json.loads(ziel["inhalt"]), BESTAETIGT, QUELLE_INHABER)
            return [(ziel["id"], PRAEZISIERT)]
        return self._bestaetigen(
            f"Im Speicher steht: {ziel['bezeichnung']}.\nNeu: {neu}.\n"
            "Der alte Stand bleibt erhalten, der neue verweist darauf.", speichern)

    # --------------------------- Abrufen: Fragen ---------------------------
    def _frage(self, a):
        """Der eine Abrufweg für alle Fragen (Gesamtplan Punkt 17):
        Bezugspunkt finden -> passende Beziehung -> verbundene Knoten holen -> Ergebnis."""
        self.letzte_fakten, self.letzte_art = [], "fakten"
        bezug, meldung = self._eindeutig(a["ziel"])            # 1. Bezugspunkt
        if meldung:
            self._schritt("Bezugspunkt", "nicht eindeutig oder nicht im Speicher (Lücke)")
            return meldung
        self._schritt("Bezugspunkt", self.f.name(bezug))
        sicht, eid, fakten = a["sicht"], bezug["id"], []
        if sicht == "folge":                                   # 2. eine bestimmte Beziehung
            self._schritt("Beziehung", self.f.wort(a["wort"]) + (" (rückwärts)" if a["rueckwaerts"] else ""))
            if not self.a.bekannt(a["wort"]):
                antwort = self._lernfrage(a, bezug)
            else:
                treffer = self.a.folge(eid, a["wort"], a["rueckwaerts"])   # 3. holen
                hinweis = ""
                if a.get("bedingung"):                                     # [TE] ab 1.5 (Regel 7)
                    passend = [(e, b) for e, b in treffer if gleiche_bedingung(b, a["bedingung"])]
                    if treffer and not passend:
                        hinweis = (f"Für „wenn {a['bedingung']}“ steht nichts im Speicher. Bekannt ist:\n"
                                   + self.f.folge(a, bezug, treffer))
                    treffer = passend
                fakten = [b["id"] for e, b in treffer]
                antwort = hinweis or (self.f.folge(a, bezug, treffer) if treffer else self._ohne_wort(a, bezug))
                if treffer and not hinweis and not a["rueckwaerts"]:
                    if self._verschiedene_messgroessen(treffer):         # [TE] ab 1.18 (C2)
                        antwort += "\nVerschiedene Messgrößen – kein Widerspruch, aber auch nicht direkt vergleichbar."
                    else:
                        antwort += self._vorrang_zeile(treffer)   # [TE] ab 1.11: Vorrangregel (nur Vorschlag)
        elif sicht == "wem":
            treffer, nachbarn = self.a.folge(eid, GEHOERT_ZU), self.a.nachbarn(eid)
            fakten = [b["id"] for e, b in treffer] or [n["b"]["id"] for n in nachbarn
                                                       if n["richtung"] == "rueck" and n["wort"] not in EINGEBAUT]
            antwort = self.f.wem(bezug, treffer, nachbarn)
        elif sicht == "namen":
            namen = self.a.namen(eid)
            fakten = [eid] + [b["id"] for e, b in namen]
            antwort = self.f.namen(bezug, namen)
        elif sicht in ("was_ist", "ueber"):
            nachbarn = self.a.nachbarn(eid)
            fakten = [eid] + [n["b"]["id"] for n in nachbarn]
            antwort = (self.f.was_ist if sicht == "was_ist" else self.f.ueber)(bezug, nachbarn)
        elif sicht == "zugehoerig":
            zeilen = self.a.zugehoerig(eid)
            fakten = [z[3]["id"] for z in zeilen]
            antwort = self.f.zugehoerig(a, bezug, zeilen)
            buendel = self._regeln_im_buendel(eid)      # [TE] ab 1.23: Regeln bündeln und wieder zerlegen
            if buendel:
                kopf = antwort if zeilen else f"Zu {self.f.name(bezug)} gehört:"
                antwort = kopf + "\n  Regeln:\n" + "\n".join(f"    - {self._regel_text(r)}" for r in buendel)
                fakten = fakten + [r["kennung"] for r in buendel]
        elif sicht == "zusammenhang":
            liste = self.a.umgebung(eid)
            fakten = [b["id"] for stufe, knoten, b in liste]
            antwort = self.f.zusammenhang(bezug, liste)
        elif sicht == "verlauf":
            antwort = self.f.verlauf(bezug, self.a.verlauf(eid))
        else:
            antwort = NICHT_ERKANNT
        self.letzte_fakten = fakten                             # 4. Ergebnis
        beziehungen = [x for x in fakten if x != eid]
        self._schritt("Gefunden", f"{len(beziehungen)} Beziehung(en)" if beziehungen else
                      ("der Eintrag selbst" if fakten else "nichts - Lücke"))
        self._schritt("Antwort", "aus dem Speicher mit festen Sätzen (das Sprachzentrum formuliert "
                                 "keine Tatsachen; Kontext ist nicht Erinnerung)")
        return antwort

    def _lernfrage(self, a, bezug):
        """Das Wort der Frage ist unbekannt: ähnliches Wort? (Entscheidung 2)"""
        aehnlich = self.a.aehnliche(a["wort"])
        if aehnlich:
            self.wartet = {"art": "synonym", "a": a, "bezug": bezug,
                           "neu": a["wort"], "vorschlaege": aehnlich}
            return self._synonym_text(a["wort"], aehnlich)
        return self._ohne_wort(a, bezug)

    def _ohne_wort(self, a, bezug):
        """Nichts gefunden: Gegenrichtung anbieten (Entscheidung 4), sonst ehrlich
        sagen, dass es nicht im Speicher steht - und was früher dort stand."""
        w = a["wort"]
        if w not in EINGEBAUT and w not in FESTE_WOERTER and not self.a.rueckwoerter(w):
            richtung = "vor" if a["rueckwaerts"] else "rueck"
            gruppe = self.a.gruppe(w) if self.a.bekannt(w) else {w}
            kandidaten, gesehen = [], set()
            for n in self.a.nachbarn(bezug["id"]):
                if (n["richtung"] == richtung and n["wort"] not in EINGEBAUT
                        and n["wort"] not in FESTE_WOERTER
                        and n["wort"] not in gruppe and n["wort"] not in gesehen):
                    gesehen.add(n["wort"])
                    kandidaten.append(n)
            if kandidaten:
                self.wartet = {"art": "rueckwort", "a": a, "bezug": bezug, "kandidaten": kandidaten}
                wort = self.f.wort(w)
                if len(kandidaten) == 1:
                    return (f"Dazu steht nichts direkt im Speicher. Bekannt ist: "
                            f"{self.f.satz(kandidaten[0]['b'])}.\n"
                            f"Ist „{wort}“ die Gegenrichtung von „{self.f.wort(kandidaten[0]['wort'])}“?"
                            " (ja/nein)")
                return ("Dazu steht nichts direkt im Speicher. Ist "
                        f"„{wort}“ die Gegenrichtung von einer dieser Beziehungen?\n"
                        + self._nummern(self.f.satz(n["b"]) for n in kandidaten)
                        + "\n(Nummer oder nein)")
        frueher = []
        if self.a.bekannt(w):                   # je Beziehung nur der neueste Stand
            neueste = {}
            for e, b in self.a.folge(bezug["id"], w, a["rueckwaerts"], alle=True):
                neueste[(b["von"], b["typ"], b["nach"], bedingung_von(b))] = (e, b)
            frueher = [(e, b) for e, b in neueste.values() if b["status"] in GILT_NICHT]
        return self.f.nichts(a, bezug, frueher)

    # ---------------------- Luna: Sätze ohne feste Form ----------------------
    def _ohne_feste_form(self, satz, zusatz=None):
        """Keine feste Satzform erkannt:
        Modul   -> ein eingeschaltetes Modul versteht den Satz (z. B. Fahrtzeit).
        Frage   -> erst im Speicher suchen (feste Sätze), sonst plaudern.
        Aussage -> Sprachzentrum macht einen Vorschlag; die TÜR fragt dich.
                   Ohne brauchbaren Vorschlag: plaudern (wird nie gespeichert)."""
        gruss, anrede, kern = self.v.ohne_gruss(satz)
        if self.module is not None:
            e, antwort, offen = self.module.bearbeite(kern.strip() or satz)
            if e is not None:
                self._schritt("Vorgangsart", f"Aufgabe für das Modul {self.module.name(e)}")
                self.letzte_fakten, self.letzte_art = [], "modul"
                return self._modul_ergebnis(e, antwort, offen)
        self.letzter_unverstanden = (kern or satz).strip()     # [TE] ab 1.17: für "Das heißt: ..."
        if not self.v.ist_frage(kern or satz):
            gelernt = self._satzform_anwenden(kern or satz)
            if gelernt is not None:
                return gelernt
        if self.v.ist_frage(kern or satz):
            self._schritt("Vorgangsart", "Frage ohne feste Satzform")
            antwort = self._freie_frage(kern)
            if antwort:
                return antwort
            if re.search(PERSOENLICH, kern, re.I):  # [TE] eine Frage über dich: nie raten lassen
                self.letzte_fakten, self.letzte_art = [], "fakten"
                self._schritt("Gefunden", "nichts - Lücke (eine Frage über dich geht nicht ans Sprachzentrum)")
                return ("Das steht nicht in meinem Speicher.\n"
                        "Wenn du es mir sagst, merke ich es mir – ich frage vorher nach.")
        else:
            if zusatz:                          # [TE] ab 1.5/1.6: Bedingung/Quelle abtrennen, Rest zerlegen lassen
                kern = self.v.ohne_gruss(zusatz["rest"])[2]
            ohne, vermutet = self.v.ohne_hecke(kern)
            if FAKT_VERB.search(ohne) and not re.search(VERNEINUNG, ohne, re.I):
                self._schritt("Vorgangsart", "Aussage ohne feste Satzform -> das Sprachzentrum soll sie zerlegen")
                vorschlag = self._verstehen_lassen(ohne)
                if vorschlag is not None:
                    if vermutet:
                        vorschlag["vermutet"] = True
                    if zusatz:
                        vorschlag["bedingung"] = zusatz["bedingung"]
                        if zusatz["laut"]:
                            vorschlag.update(quelle=zusatz["laut"], laut=True)
                    return self._weiter(vorschlag)
        return self._plaudern(satz)

    def _modul_ergebnis(self, e, antwort, offen):
        if offen is not None:                       # [TE] ab 1.4: dem Modul fehlt etwas -> Rückfrage
            self.wartet = {"art": "modul", "eintrag": e, "eingang": offen}
            self._schritt("Lücke", f"dem Modul {self.module.name(e)} fehlt eine Angabe -> Rückfrage")
            return antwort + "  ('abbrechen' = Frage beenden)"
        self._schritt("Ergebnis", "vom Modul berechnet (Eingang -> Verarbeitung -> Ausgang) – "
                                  "wird nicht gespeichert")
        return antwort

    def _antwort_modul(self, w, text, antwort):
        """Antwort auf die Rückfrage eines Moduls (z. B. "bike" fürs Verkehrsmittel)."""
        if not text:
            return "Eine leere Eingabe ist kein Wert.  ('abbrechen' = Frage beenden)"
        if self._andere_absicht(text, aussagen=False):
            return self._verlassen(text, "(Rückfrage des Moduls verlassen.)")
        neu, offen = self.module.ergaenze(w["eintrag"], w["eingang"], text)
        if neu is None:
            return "Das habe ich für die Rückfrage nicht verstanden. Ich rate nicht.  ('abbrechen' = Frage beenden)"
        self.wartet = None
        return self._modul_ergebnis(w["eintrag"], neu, offen)

    def _freie_frage(self, kern):
        """[TE] Frage ohne feste Form: nur das, was wirklich im Speicher steht."""
        bezug, wort, nur_ich = self.a.freie_frage(kern)
        if bezug is None:
            return None
        vorspann = "Ich bin nicht sicher, ob ich deine Frage genau verstehe. Dazu steht im Speicher:\n"
        if wort:
            treffer = self.a.folge(bezug["id"], wort)
            if treffer:
                self.letzte_fakten, self.letzte_art = [b["id"] for e, b in treffer], "fakten"
                self._schritt("Gefunden", f"{self.f.name(bezug)} · {self.f.wort(wort)}")
                return vorspann + self.f.folge({"wort": wort, "rueckwaerts": False, "mein": None},
                                               bezug, treffer)
        if not nur_ich:
            nachbarn = self.a.nachbarn(bezug["id"])
            self.letzte_fakten = [bezug["id"]] + [n["b"]["id"] for n in nachbarn]
            self.letzte_art = "fakten"
            self._schritt("Gefunden", f"alles über {self.f.name(bezug)}")
            return vorspann + self.f.ueber(bezug, nachbarn)
        return None

    def _verstehen_lassen(self, kern):
        """[LLM-STELLE] Das Sprachzentrum zerlegt den Satz in
        Bezugspunkt | Verbindung | Wert. [TE] Prüfung gegen Erfundenes: Wert und
        Verbindung müssen wörtlich im Satz stehen, die Verbindung als Hauptwort."""
        if self.z is None or not self.z.bereit() or not kern.strip():
            return None
        system, beispiele, satz, grammatik = self.kontext.fuer_verstehen(kern.strip())
        self._schritt("Kontext an Sprachzentrum", "nur dein Satz und 4 feste Beispiele – nichts aus dem Speicher")
        try:
            zeile = self.z.ergaenze(system, beispiele, satz, 40, 0.0, grammatik, PLATZ_VERSTEHEN)
        except Exception:
            return None
        self._schritt("Vorschlag", f"„{zeile}“")
        teile = [t.strip().strip(".").strip() for t in zeile.split("|")]

        def verworfen(grund):
            self._schritt("Prüfung gegen Erfundenes", f"verworfen – {grund}")
            return None
        if len(teile) != 3 or not all(teile):
            return verworfen("keine drei Teile")
        von, wort, wert = teile
        klein = kern.lower()

        def im_satz(x):                         # [TE] als ganzes Wort ("Tim" nicht in "Timo")
            return re.search(rf"(?<!\w){re.escape(x.lower())}(?!\w)", klein) is not None
        if not im_satz(wert) or wort.lower() in (NAME_WORT, von.lower(), wert.lower()):
            return verworfen("Wert steht nicht wörtlich im Satz")
        hauptwoerter = {m.group(0).lower() for m in re.finditer(r"(?<=\s)[A-ZÄÖÜ][\wäöüß-]*", kern)}
        if wort.lower() not in hauptwoerter:
            return verworfen("Verbindung ist kein Hauptwort aus dem Satz")
        if re.fullmatch(r"\d+|eins|zwei|drei|vier|fünf|fuenf|sechs|sieben|acht|neun|zehn|elf|zwölf|zwoelf"
                        r"|keine?n?|viele|mehrere|ein|eine|einen", wert, re.I):
            return verworfen("eine Anzahl ist kein Name")
        if re.match(rf"{PRAEP}\s", wert, re.I):
            return verworfen("Wert beginnt mit einem Verhältniswort")
        if von.lower() in ICH_WOERTER | {"mein", "meine", "meinen", "meinem", "meines"}:
            von = "ich"
        elif not im_satz(von):
            return verworfen("Bezugspunkt steht nicht im Satz")
        werte = [w.strip() for w in re.split(r"\s*,\s*|\s+und\s+", wert) if w.strip()]
        k = Verstehen._ohne_pronomen(Verstehen.aussage(von, wort, werte))
        if k is None:
            return verworfen("Fürwort statt Name")
        self._schritt("Prüfung gegen Erfundenes", "bestanden – Wert und Verbindung stehen wörtlich im Satz")
        k.update(quelle=QUELLE_SPRACHZENTRUM, vom_sprachzentrum=True)
        sf = self._satzform_aus(kern, k)                    # [TE] ab 1.17: Satzform mitlernen
        if sf:
            k["satzform_neu"] = sf
        return k

    def _plaudern(self, satz):
        """[LLM-STELLE] Plaudern über das Sprachzentrum. Wird nie gespeichert."""
        self.letzte_fakten, self.letzte_art = [], "plaudern"
        if self.z is None or not self.z.bereit():
            hinweis = ""
            if self.z is not None and self.z.status == "lädt":
                hinweis = "\n(Mein Sprachzentrum startet noch - feste Sätze verstehe ich schon.)"
            return (f"„{satz.rstrip('.!')}“ – " if self.mehrere else "") + NICHT_ERKANNT + hinweis
        system, verlauf, frage = self.kontext.fuer_plaudern(self.gespraech, satz)
        self._schritt("Vorgangsart", "Plaudern")
        self._schritt("Kontext an Sprachzentrum", "nur dein Rufname und die letzten zwei Plaudersätze")
        try:
            antwort = self.z.ergaenze(system, verlauf, frage, 48, 0.7,           # [TE] kurz = schneller
                                      platz=PLATZ_PLAUDERN, stopp=("\n",))
        except Exception as fehler:
            return f"Mein Sprachzentrum antwortet gerade nicht ({fehler})."
        if antwort and antwort[-1] not in ".!?" and re.search(r"[.!?]", antwort):
            antwort = antwort[:max(antwort.rfind(c) for c in ".!?") + 1]   # halbe Sätze weg
        if not antwort:
            return NICHT_ERKANNT
        gefiltert = self._ohne_anweisung(antwort, system)      # [TE] ab 1.10
        if gefiltert != antwort:
            self._schritt("Prüfung", "Sätze gestrichen – das Sprachzentrum wiederholte seine Anweisung")
        if not gefiltert:
            return ("plaudern", "Dazu habe ich gerade keine sinnvolle Antwort. "
                                "(Mein Sprachzentrum hat nur seine Anweisung wiederholt.)")
        antwort = gefiltert
        self._schritt("Antwort", "vom Sprachzentrum (grau) – wird nie gespeichert")
        self.gespraech = (self.gespraech + [(satz, antwort)])[-2:]
        return ("plaudern", antwort)

    @staticmethod
    def _ohne_anweisung(antwort, system):
        """[TE] ab 1.10: Sätze streichen, die die Anweisung an das Sprachzentrum wiederholen."""
        anweisung = set(woerter(system))
        behalten = []
        for teil in re.split(r"(?<=[.!?])\s+", antwort.strip()):
            w = set(woerter(teil))
            if not w or ANWEISUNG_MARKER.search(teil) or len(w & anweisung) / len(w) >= ANWEISUNG_ANTEIL:
                continue
            name = re.search(r"PC von (\w+)", system)      # [TE] ab 1.14: Luna ist nicht du
            if name and re.search(rf"\bich\s+(?:bin|hei(?:ß|ss)e)\s+{re.escape(name.group(1))}\b", teil, re.I):
                continue
            behalten.append(teil)
        return " ".join(behalten)

    def _hallo(self, absicht):
        name = absicht.get("name") if absicht["art"] in ("name", "ich_bin") else self.kontext.rufname()
        return f"Hallo {name}! " if name else "Hallo! "

    # ------------------ Rückmeldungen zur letzten Antwort ------------------
    def _fakten_saetze(self, ids):
        """[(id, text, ist_beziehung)] für Beziehungen und Einträge."""
        ergebnis = []
        for x in ids:
            b = self.s.beziehung(x)
            if b is not None:
                if b["typ"] not in META:
                    ergebnis.append((x, self.f.satz(b), True))
                continue
            e = self.s.aktuell(x)
            if e is not None:
                text = (f"Du heißt {e['bezeichnung']}" if e["typ"] == INHABER_TYP else
                        f"Eintrag {self.f.name(e)}")
                ergebnis.append((x, text, False))
        return ergebnis

    def _woher(self):
        """Provenienz (Gesamtplan Punkt 25): woher stammt, was ich zuletzt gesagt habe?"""
        if self.letzte_art == "plaudern":
            return ("Das war Plaudern: die graue Antwort kam vom Sprachzentrum. Sie stammt nicht aus "
                    "meinem Speicher und kann falsch sein.")
        if self.letzte_art == "modul":
            return "Das hat ein Modul berechnet – aus deinen Angaben im Satz, nicht aus dem Speicher."
        fakten = self._fakten_saetze(self.letzte_fakten)
        if not fakten:
            return "Worauf beziehst du dich? Frag mich zuerst etwas – dann sage ich dir, woher ich es weiß."
        zeilen = []
        for x, text, ist_beziehung in fakten[:8]:
            ids = self.s.gleiche_kette(x) if ist_beziehung else [x]
            belege = self.s.belege(ids)
            zeilen.append(f"{text}:")
            if belege:
                zeilen += self.f.belege(belege[-4:])
            else:
                eintrag = self.s.beziehung(x) or self.s.aktuell(x)
                zeilen.append(f"  kein Beleg gespeichert (Quelle: {eintrag['quelle']}, "
                              f"{kurzzeit(eintrag['zeitpunkt'])[:16]} – vor Version 1.1)")
        if len(fakten) > 8:
            zeilen.append(f"… und {len(fakten) - 8} weitere ('zeige <Name>' zeigt alles).")
        return "\n".join(zeilen)

    def _verneint(self, k):
        """"Meine Frau heißt nicht Stefanie." - Verneinungen speichere ich nicht.
        Steht genau das im Speicher, biete ich an, es als widerlegt zu markieren."""
        if k.get("art") == "aussage":
            if k.get("von_ref"):
                treffer = self.a.finde(f"{k['von_ref']['mein']} {k['von_ref']['wort']}")
            elif k["von"].lower() in ICH_WOERTER:
                treffer = [self.s.inhaber()]
            else:
                treffer = self.a.finde(k["von"])
            if len(treffer) == 1 and self.a.bekannt(k["wort"]):
                werte = {w.lower() for w in k["werte"]}
                passend = [(e, b) for e, b in self.a.folge(treffer[0]["id"], k["wort"])
                           if e["bezeichnung"].lower() in werte]
                if passend:
                    self.letzte_fakten, self.letzte_art = [b["id"] for e, b in passend], "fakten"
                    return self._stimmt_nicht(False)
        return ("Verneinungen speichere ich nicht – ich merke mir nur, was stimmt.\n"
                "Sag mir einfach, wie es richtig ist (z. B.: Meine Frau heißt …).")

    def _stimmt_nicht(self, mehr):
        if self.letzte_art == "plaudern":
            return ("Die graue Antwort kam vom Sprachzentrum und ist nicht gespeichert – da gibt es "
                    "nichts zu korrigieren. Danke für den Hinweis!")
        fakten = [self.s.beziehung(x) for x in self.letzte_fakten]
        fakten = [b for b in fakten if b is not None and b["status"] not in GILT_NICHT
                  and b["typ"] not in META]
        if not fakten:
            if any(self.s.aktuell(x) is not None and self.s.aktuell(x)["typ"] == INHABER_TYP
                   for x in self.letzte_fakten):
                return "Dann sag mir, wie es richtig ist, zum Beispiel: Ich heiße …"
            return "Worauf beziehst du dich? Frag mich zuerst etwas – dann kannst du sagen, was nicht stimmt."
        if len(fakten) == 1:
            return self._widerlegen_frage(fakten[0], mehr)
        self.wartet = {"art": "welche_falsch", "fakten": [b["id"] for b in fakten], "mehr": mehr}
        return (f"Welche Angabe stimmt nicht{' mehr' if mehr else ''}?\n"
                + self._nummern(self.f.satz(b, False) for b in fakten) + "\n(Nummer oder nein)")

    def _widerlegen_frage(self, b, mehr):
        satz = self.f.satz(b, False)
        if mehr:
            text = f"„{satz}“ stimmt nicht mehr.\nIch markiere es als veraltet – es bleibt im Verlauf erhalten."
        else:
            text = f"„{satz}“ stimmt nicht.\nIch markiere es als widerlegt – es bleibt im Verlauf erhalten."

        def speichern():
            if mehr:
                self.s.veralten(b)
                return [(b["id"], MACHT_VERALTET)], "Als veraltet markiert."
            self.s.belege_verwerfen(self.s.gleiche_kette(b["id"]))
            return [(self.s.neuer_zustand(b, WIDERLEGT, QUELLE_INHABER), WIDERSPRICHT)], \
                "Als widerlegt markiert. Wenn du magst, sag mir, wie es richtig ist."
        return self._bestaetigen(text, speichern, frage="Einverstanden?")

    def _stimmt(self):
        vermutete = [b for b in (self.s.beziehung(x) for x in self.letzte_fakten)
                     if b is not None and b["status"] == VERMUTET]
        if vermutete:
            return self._aufwerten(vermutete, "Das steht bisher nur als Vermutung im Speicher:")
        if self.letzte_art == "plaudern" and self.beleg_text:
            return self._plaudern(self.beleg_text[0])
        return "Gut."

    def _zeige_vermutungen(self):
        liste = [b for b in self.s.nach_status(VERMUTET) if b["typ"] not in META]
        if not liste:
            return "Es gibt keine Vermutungen im Speicher."
        self.letzte_fakten, self.letzte_art = [b["id"] for b in liste], "fakten"
        return ("Vermutungen im Speicher:\n"
                + "\n".join(f"  - {self.f.satz(b, False)}  (seit {kurzzeit(b['zeitpunkt'])[:10]})"
                            for b in liste)
                + "\nNacheinander prüfen: prüfe vermutungen")

    def _pruefe_vermutungen(self):
        liste = [b for b in self.s.nach_status(VERMUTET) if b["typ"] not in META]
        if not liste:
            return "Es gibt keine Vermutungen im Speicher."
        self.wartet = {"art": "pruefen", "liste": [b["id"] for b in liste], "i": 0}
        return self._pruef_frage()

    def _pruef_frage(self):
        w = self.wartet
        b = self.s.beziehung(w["liste"][w["i"]])
        return (f"Vermutung {w['i'] + 1} von {len(w['liste'])}: {self.f.satz(b, False)}\n"
                "Stimmt das? (ja = bestätigt · nein = widerlegt · weiter = offen lassen)")

    # ------------------------- Merken (Gesamtplan Punkt 19) -------------------------
    def _merken(self, text):
        """"Merk dir Herr Wölkchen." -> nicht raten, sondern fragen, was gemeint ist."""
        text = text.strip().strip("\"'„“”").strip().rstrip(".")
        a = self.v.verstehe(text)
        if a is not None and a["art"] in ("aussage", "name", "ich_bin", "benennen", "deixis", "umbenennen",
                                          "auftrag"):
            return self._behandle(a)                    # ein ganzer Satz: wie immer vorlegen
        if len(text.split()) > 6 or FAKT_VERB.search(text):
            vorschlag = self._verstehen_lassen(text)
            if vorschlag is not None:
                return self._weiter(vorschlag)
            return ("Diesen Satz verstehe ich nicht sicher genug zum Merken. Sag es mir bitte "
                    "einfacher, zum Beispiel: Herr Wölkchen ist mein Kuscheltier.")
        treffer = self.a.finde(text)
        if len(treffer) == 1:
            e = treffer[0]
            self.wartet = {"art": "bedeutung", "begriff": e["bezeichnung"], "e": e["id"]}
            return (f"„{self.f.name(e)}“ kenne ich schon:\n"
                    f"{self.f.was_ist(e, self.a.nachbarn(e['id']))}\n"
                    "Was möchtest du dazu ergänzen? ('abbrechen' = nichts)")
        self.wartet = {"art": "bedeutung", "begriff": text}
        self._schritt("Lücke", f"Bedeutung von „{text}“ unbekannt -> Rückfrage statt raten")
        return f"Was meinst du mit „{text}“?  ('abbrechen' = nicht merken)"

    @staticmethod
    def _erklaerung_als_satz(begriff, text):
        """"Das ist mein Kuscheltier." -> "Herr Wölkchen ist mein Kuscheltier." """
        t = text.strip().rstrip(".!")
        m = re.match(r"(?:das|dies|er|sie|es)\s+(ist|sind|war|hei(?:ß|ss)t)\s+(.+)", t, re.I)
        if m:
            return f"{begriff} {m.group(1).lower()} {m.group(2)}"
        m = re.match(r"(?:damit\s+meine\s+ich|ich\s+meine|gemeint\s+ist|das\s+bedeutet)\s*:?\s*(.+)", t, re.I)
        if m:
            t = m.group(1)
        if begriff.lower() in t.lower():
            return t
        return f"{begriff} ist {t}"

    def _bedeutung_vorlegen(self, begriff, erklaerung, eid=None):
        """Deine Erklärung als Bedeutung speichern (wenn ich sie nicht als
        Beziehung verstehe) - im Wortlaut, nichts daran geraten."""
        if eid is not None:
            e = self.s.aktuell(eid)
            inhalt = dict(json.loads(e["inhalt"]), **{BEDEUTUNG: erklaerung})
            text = f"{self.f.name(e)} – Bedeutung (deine Erklärung): {erklaerung}"

            def speichern():
                self.s.neue_fassung(e, e["bezeichnung"], inhalt, BESTAETIGT, QUELLE_INHABER)
                return [(e["id"], PRAEZISIERT)]
        else:
            text = f"Neu im Speicher: {begriff}\n  Bedeutung (deine Erklärung): {erklaerung}"

            def speichern():
                return [(self.s.neu(begriff, UNBESTIMMT, {BEDEUTUNG: erklaerung}, BESTAETIGT,
                                    QUELLE_INHABER), ERGAENZT)]
        return self._bestaetigen(text, speichern)

    # --------------- Rückfrage für bestimmte Wörter (Dennis' Regel) ---------------
    def _wort_aus_text(self, text):
        t = re.sub(r"^(?:dem|der|den|die|das)\s+", "", text.strip().lower())
        for kandidat in (t, re.sub(r"n$", "", t), re.sub(r"en$", "", t), re.sub(r"s$", "", t)):
            if kandidat and kandidat not in EINGEBAUT and self.s.wort(kandidat) is not None:
                return self.a.kanonisch(kandidat)
        return None

    def _rueckfrage_schalten(self, text, fragen):
        """"frag nicht mehr bei Spitzname" / "frag wieder bei Spitzname" -
        Grundregel bleibt: erst fragen, dann speichern."""
        wort = self._wort_aus_text(text)
        if wort is None:
            if text.strip().lower() in ("name", "namen", "dem namen", "meinem namen"):
                return "Bei deinem Namen frage ich immer – der ist zu wichtig."
            return (f"Das Beziehungswort „{text.strip()}“ kenne ich noch nicht. "
                    "('zeige wörter' zeigt alle, die ich kenne)")
        knoten = self.s.wort(wort)
        inhalt = json.loads(knoten["inhalt"])
        anzeige = self.f.wort(wort)
        if fragen:
            if not inhalt.get("ohne_rueckfrage"):
                return f"Bei „{anzeige}“ frage ich ohnehin vor dem Speichern."

            def speichern():
                self.s.neue_fassung(knoten, wort, dict(inhalt, ohne_rueckfrage=False), BESTAETIGT, QUELLE_INHABER)
                return [(knoten["id"], PRAEZISIERT)], f"Ab jetzt frage ich bei „{anzeige}“ wieder vor dem Speichern."
            return self._ausfuehren(speichern)[1]
        if inhalt.get("ohne_rueckfrage"):
            return f"Bei „{anzeige}“ frage ich schon nicht mehr."

        def speichern():
            self.s.neue_fassung(knoten, wort, dict(inhalt, ohne_rueckfrage=True), BESTAETIGT, QUELLE_INHABER)
            return [(knoten["id"], PRAEZISIERT)], (f"Eingestellt: Neue Angaben zu „{anzeige}“ speichere ich "
                                                   "ohne Rückfrage – und sage dir jedes Mal, was ich gespeichert habe.")
        return self._bestaetigen(
            f"Neue Angaben zu „{anzeige}“ würde ich dann ohne Rückfrage speichern und dir jedes Mal "
            "zeigen, was gespeichert wurde.\nFragen werde ich weiter bei Änderungen (ersetzen), bei "
            "Vorschlägen vom Sprachzentrum und bei neuen Wörtern.", speichern, frage="Soll ich das so einstellen?")

    # ------------------------------ Module ------------------------------
    def _modul_schalten(self, text, an):
        e = self.module.finde(text) if self.module is not None else None
        if e is None:
            if modul(text) is not None:
                return f"„{modul(text).name}“ gehört zum Kern von Luna und bleibt immer an."
            return (f"Ein Modul „{text.strip()}“ habe ich im Ordner '{ORDNER_MODULE}' nicht gefunden. "
                    "('zeige module' zeigt alle)")
        name = self.module.name(e)
        if not an:
            if e.get("zustand") != "an":
                return f"Das Modul {name} ist schon aus."
            self.module.ausschalten(e)
            return f"Das Modul {name} ist jetzt aus."
        if e.get("zustand") == "an":
            return f"Das Modul {name} ist schon eingeschaltet."
        b = e["beschreibung"]
        if not b:
            return f"Das Modul in {e['datei']} kann ich nicht einschalten: {e.get('grund')}"

        gesehen = e.get("sha256")

        def einschalten():
            if self.module.einschalten(e, gesehen):
                beispiele = b.get("beispiele") or []
                return [], (f"Das Modul {name} ist eingeschaltet."
                            + (f"\nZum Beispiel: {beispiele[0]}" if beispiele else ""))
            return [], f"Das Modul {name} ließ sich nicht einschalten: {e.get('grund')}"
        return self._bestaetigen(
            f"Modul „{name}“ (Datei {ORDNER_MODULE}\\{e['datei']})\n"
            f"  Zweck: {b['zweck']}\n"
            f"  Eingang: {b['eingang']}  ->  Verarbeitung: {b['verarbeitung']}  ->  Ausgang: {b['ausgang']}\n"
            + self._lesen_text(b) + "\n"
            "Ein Modul ist Programmcode, der auf diesem PC läuft. Schalte nur Module ein, "
            "deren Herkunft du kennst.", einschalten, frage="Soll ich es einschalten?")

    # ---------------------- Ziele (ab 1.9, Blaupause Regel 9 und 10) ----------------------
    def _ziel_eintrag(self, name):
        treffer = [e for e in self.s.aktuelle(nur=ZIEL_TYP) if e["bezeichnung"].lower() == name.lower()]
        return treffer[0] if treffer else None

    @staticmethod
    def _anforderung_text(a):
        text = f"{a['wort'].capitalize()} von {a['bezug']}"
        if a.get("bedingung"):
            text += f", wenn {a['bedingung']}"
        if a.get("messgroesse"):                        # [TE] ab 1.18 (C2)
            text += f", gemessen als {a['messgroesse']}"
        n = a.get("urspruenge", 1)
        return text + (f", mit {n} Ursprüngen" if n > 1 else "")

    def _ziel_festlegen(self, name, rest):
        """Blaupause ZIEL: was ein Ziel braucht, legst du fest - Luna leitet es nicht ab."""
        n, bedingung = 1, None
        m = re.search(r",?\s*mit\s+(\d+|\w+)\s+(?:unabhängigen\s+|unabhaengigen\s+)?urspr(?:ü|ue)ng(?:en|e)?\b", rest, re.I)
        if m:
            wert = m.group(1).lower()
            n = int(wert) if wert.isdigit() else ZAHLWORT.get(wert)
            if not n:
                return f"„{m.group(1)}“ verstehe ich nicht als Anzahl. Bitte als Zahl, z. B.: mit 2 Ursprüngen"
            rest = rest[:m.start()] + rest[m.end():]
        messgroesse = None                              # [TE] ab 1.18 (C2)
        m = re.search(r",?\s*gemessen\s+als\s+([^,]+)", rest, re.I)
        if m:
            messgroesse, rest = m.group(1).strip(), rest[:m.start()] + rest[m.end():]
        m = re.search(r",?\s*(?:wenn|falls|sofern)\s+([^,]+)", rest, re.I)
        if m:
            bedingung, rest = bedingung_norm(m.group(1)), rest[:m.start()] + rest[m.end():]
        m = re.fullmatch(rf"\s*(?:{ARTIKEL}\s+)?(?P<wort>\w+)\s+(?:von|vom|des|der)\s+(?P<bezug>.+?)\s*,?\s*", rest, re.I)
        if not m:
            return ("So verstehe ich die Anforderung nicht. Form:\n"
                    "  Ziel Festpreis Möbelmontage braucht Dauer von Möbelmontage, wenn normal, mit 2 Ursprüngen.")
        anforderung = {"wort": self.a.kanonisch(m.group("wort").lower()), "bezug": m.group("bezug").strip(),
                       "bedingung": bedingung, "urspruenge": n}
        if messgroesse:
            anforderung["messgroesse"] = messgroesse
        alt = self._ziel_eintrag(name)
        inhalt = json.loads(alt["inhalt"]) if alt else {"braucht": [], "zustand": "offen"}
        if anforderung in inhalt["braucht"]:
            return f"Das steht schon im Ziel „{name}“."
        inhalt = dict(inhalt, braucht=inhalt["braucht"] + [anforderung])
        zeilen = [f"Ziel „{name}“ braucht:"] + [f"  - {self._anforderung_text(a)}" for a in inhalt["braucht"]]
        zeilen.append("Prüfen mit: prüfe Ziel " + name)

        def speichern():
            if alt:
                self.s.neue_fassung(alt, alt["bezeichnung"], inhalt, BESTAETIGT, QUELLE_INHABER)
                return [(alt["id"], PRAEZISIERT)], "Gespeichert."
            return [(self.s.neu(name, ZIEL_TYP, inhalt, BESTAETIGT, QUELLE_INHABER), ERGAENZT)], "Gespeichert."
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _anforderung_pruefen(self, a):
        """Liefert (erfüllt-Text oder None, [(lücke, aktion)])."""
        wort, satzwort = a["wort"], self.f.wort(a["wort"])
        wenn = f", wenn {a['bedingung']}" if a.get("bedingung") else ""
        sag = f"Sag es mir: Die {satzwort} von {a['bezug']} ist …{wenn}."
        treffer = self.a.finde(a["bezug"])
        if not treffer:
            return None, [(f"fehlt: „{a['bezug']}“ steht nicht im Speicher", sag)]
        if len(treffer) > 1:
            return None, [(f"nicht eindeutig: „{a['bezug']}“ passt zu {len(treffer)} Einträgen",
                           "Im Ziel einen genaueren Namen verwenden (oder Zusammenführung klären).")]
        werte = self.a.folge(treffer[0]["id"], wort) if self.a.bekannt(wort) else []
        if a.get("bedingung"):
            werte = [(e, b) for e, b in werte if gleiche_bedingung(b, a["bedingung"])]
        if a.get("messgroesse") and werte:              # [TE] ab 1.18 (C2): nur Werte mit dieser Messgröße
            alle = werte
            werte = [(e, b) for e, b in werte if (self._messgroesse(b) or "").lower() == a["messgroesse"].lower()]
            if not werte:
                ohne = [self.f.name(e) for e, b in alle if not self._messgroesse(b)]
                return None, [(f"fehlt: {satzwort} von {a['bezug']}{wenn}, gemessen als {a['messgroesse']}"
                               + (f" (bei {', '.join(ohne)} ist nicht gesagt, was gemessen wurde)" if ohne else ""),
                               f"Nach „Was ist die {satzwort} von {a['bezug']}?“ sagen: Das ist gemessen als …")]
        if not werte:
            return None, [(f"fehlt: {satzwort} von {a['bezug']}{wenn}", sag)]
        luecken = []
        gruppen = {}
        for e, b in werte:
            gruppen.setdefault((bedingung_von(b) or "").lower(), []).append((e, b))
        for g, liste in gruppen.items():
            if len({e["id"] for e, b in liste}) > 1 and self._verschiedene_messgroessen(liste):   # [TE] ab 1.18 (C2)
                luecken.append(("verschiedene Messgrößen (kein Widerspruch): "
                                + ", ".join(f"{self.f.name(e)} ({self._messgroesse(b)})" for e, b in liste),
                                "Im Ziel festlegen, welche gebraucht wird: …, gemessen als <Messgröße>."))
                continue
            if len({e["id"] for e, b in liste}) > 1:
                luecken.append((f"widersprüchlich: {', '.join(self.f.name(e) for e, b in liste)}"
                                + (f" (wenn {g})" if g else " (ohne Bedingung)"),
                                "Bedingung ergänzen (…, wenn …) oder „Das stimmt nicht“ zum falschen Wert."))
                v = self._vorrang_vorschlag(liste)      # [TE] ab 1.11: Vorrangregel (nur Vorschlag)
                if v is not None:
                    l, aktion = luecken[-1]
                    luecken[-1] = (l, f"Vorschlag nach deiner Vorrangregel „{v[2]}“: {self.f.name(v[0])}. "
                                      f"Du entscheidest – {aktion}")
        if any(not self._messgroesse(b) for e, b in werte):   # [TE] ab 1.18 (C2): vielleicht misst es was anderes
            luecken = [(l, a_ + " Oder misst ein Wert etwas anderes? Dann nach der Frage: Das ist gemessen als …")
                       if l.startswith("widersprüchlich") else (l, a_) for l, a_ in luecken]
        sicher = [(e, b) for e, b in werte if b["status"] != VERMUTET and self.f.urspruenge(b)]
        if not sicher:
            luecken.append(("unsicher: nur vermutet oder Herkunft unbekannt",
                            "Bestätigen („prüfe vermutungen“) oder eine Quelle angeben (…, laut X)."))
        else:
            beste = max(sicher, key=lambda x: len(self.f.urspruenge(x[1])))
            anzahl = len(self.f.urspruenge(beste[1]))
            if anzahl < a.get("urspruenge", 1):
                luecken.append((f"zu wenig belegt: {self.f.name(beste[0])} hat {anzahl} von "
                                f"{a['urspruenge']} unabhängigen Ursprüngen",
                                "Eine weitere unabhängige Quelle (…, laut X) oder eine eigene Messung"
                                " (z. B. die nächsten Aufträge mit tatsächlicher Zeit)."))
        if luecken:
            return None, luecken
        erfuellt = ", ".join(self.f.name(e) + self.f.bedingung(b) + self.f.herkunft(b) for e, b in werte)
        return f"{self._anforderung_text(a)}: {erfuellt}", []

    def _ziel_pruefen(self, name):
        """Gesamtplan Punkt 25: Ziel -> benötigter Zustand -> aktueller Zustand ->
        Lücke -> Aktion -> ... -> Ziel erreicht? -> STOPP."""
        ziel = self._ziel_eintrag(name)
        if ziel is None:
            return (f"Ein Ziel „{name}“ steht nicht im Speicher. Festlegen so:\n"
                    f"  Ziel {name} braucht Dauer von Möbelmontage.")
        inhalt = json.loads(ziel["inhalt"])
        self._schritt("Ziel", name)
        self._schritt("Benötigter Zustand", "; ".join(self._anforderung_text(a) for a in inhalt["braucht"]))
        erfuellt, luecken = [], []
        for a in inhalt["braucht"]:
            ok, l = self._anforderung_pruefen(a)
            if ok:
                erfuellt.append(ok)
            luecken += l
        self._schritt("Aktueller Zustand", f"{len(erfuellt)} von {len(inhalt['braucht'])} Anforderungen erfüllt")
        for l, aktion in luecken:
            self._schritt("Lücke", l)
            self._schritt("Mögliche Aktion", aktion)
        neu = "erreicht" if not luecken else "offen"
        self._schritt("Ziel erreicht?", "ja -> STOPP" if neu == "erreicht" else "nein -> nächster Schritt: eine Lücke schließen")
        if neu == "erreicht":
            zeilen = [f"Ziel „{name}“ erreicht – STOPP. Weitersuchen ist nicht nötig."]
            zeilen += [f"  ✓ {t}" for t in erfuellt]
        else:
            zeilen = [f"Ziel „{name}“ noch nicht erreicht."]
            zeilen += [f"  ✓ {t}" for t in erfuellt]
            zeilen.append("Lücken:")
            for nr, (l, aktion) in enumerate(luecken, 1):
                zeilen += [f"  {nr}) {l}", f"     nächste Aktion: {aktion}"]
            zeilen.append("Danach wieder: prüfe Ziel " + name)
        self.letzte_fakten, self.letzte_art = [ziel["id"]], "fakten"
        if inhalt.get("zustand") == neu:
            return "\n".join(zeilen)

        def speichern():                        # [TE] neuer Zustand nur nach deinem "ja" (Regel 1: Fassung)
            stand = dict(inhalt, zustand=neu, luecken=[l for l, aktion in luecken])
            self.s.neue_fassung(ziel, ziel["bezeichnung"], stand, BESTAETIGT, QUELLE_INHABER)
            return [(ziel["id"], PRAEZISIERT)], f"Neuer Zustand gespeichert: {neu}."
        return self._bestaetigen("\n".join(zeilen) + f"\nZustand bisher: {inhalt.get('zustand', 'offen')} -> jetzt: {neu}",
                                 speichern, frage="Soll ich den neuen Zustand festhalten?")

    def _zeige_ziele(self):
        ziele = self.s.aktuelle(nur=ZIEL_TYP)
        if not ziele:
            return "Noch keine Ziele. Festlegen so:  Ziel grober Preis Möbelmontage braucht Dauer von Möbelmontage."
        zeilen = ["Ziele:"]
        for z in ziele:
            inhalt = json.loads(z["inhalt"])
            zeilen.append(f"  - {z['bezeichnung']} ({inhalt.get('zustand', 'offen')}): "
                          + "; ".join(self._anforderung_text(a) for a in inhalt["braucht"]))
        return "\n".join(zeilen)

    # ---------------------- Vorrang (ab 1.11, Blaupause §5) ----------------------
    def _vorrang_regeln(self):
        """Deine Vorrangregeln: [(quelle_a, quelle_b, beziehung)] für "a vor b"."""
        regeln = []
        for b in self.s.beziehungen(typen=[VORRANG]):
            a, z = self.s.aktuell(b["von"]), self.s.aktuell(b["nach"])
            if a is not None and z is not None:
                regeln.append((a["bezeichnung"], z["bezeichnung"], b))
        return regeln

    @staticmethod
    def _passt_quelle(seite, quelle):
        """[TE] "Hersteller" passt zu "Hersteller A"; "ich"/"du" zu deinen eigenen Angaben."""
        s = (seite or "").lower().strip()
        if s in ICH_WOERTER | {"du", "inhaber"}:
            return quelle in (QUELLE_INHABER, QUELLE_SPRACHZENTRUM)
        teile = set(woerter(s))
        return bool(teile) and teile <= set(woerter(quelle or ""))

    def _quellen_mit_ursprung(self, b):
        quellen = set(self.f.quellen(b))
        for q in list(quellen):
            if q != QUELLE_UNBEKANNT:
                quellen |= self.a.ursprung(q) - {"du"}
        return quellen

    def _vorrang_vorschlag(self, treffer):
        """Mehrere Werte für dieselbe Sache: welcher kommt nach deinen Regeln zuerst?
        Liefert (eintrag, beziehung, regel) oder None. Luna entscheidet nicht."""
        regeln = self._vorrang_regeln()
        if len(treffer) < 2 or not regeln:
            return None
        quellen = {b["id"]: self._quellen_mit_ursprung(b) for e, b in treffer}

        def schlaegt(x, y):
            for a, z, r in regeln:
                if (any(self._passt_quelle(a, q) for q in quellen[x[1]["id"]])
                        and any(self._passt_quelle(z, q) for q in quellen[y[1]["id"]])):
                    return f"{a} vor {z}"
            return None
        for x in treffer:
            andere = [y for y in treffer if y[1]["id"] != x[1]["id"]]
            gruende = [schlaegt(x, y) for y in andere]
            if andere and all(gruende) and not any(schlaegt(y, x) for y in andere):
                return x[0], x[1], gruende[0]
        return None

    def _vorrang_zeile(self, treffer):
        v = self._vorrang_vorschlag(treffer)
        if v is None:
            return ""
        e, b, regel = v
        self._schritt("Vorrang", f"deine Regel „{regel}“ -> Vorschlag: {self.f.name(e)}")
        return (f"\nVorschlag nach deiner Vorrangregel „{regel}“: {self.f.name(e)}{self.f.bedingung(b)}."
                "\nDu entscheidest – gespeichert oder ersetzt wird dadurch nichts.")
    def _vorrang_festlegen(self, a, z):
        """Blaupause §5: Vorrangregel - nur für Vorschläge, das letzte Wort hast du."""
        def ohne(x):
            return re.sub(r"^(?:die|der|das|den|dem)\s+", "", re.sub(r"\s+", " ", x).strip(), flags=re.I)
        a, z = ohne(a), ohne(z)
        if ERFAHRUNG_LAUT.fullmatch(a):
            a = QUELLE_ERFAHRUNG
        if ERFAHRUNG_LAUT.fullmatch(z):
            z = QUELLE_ERFAHRUNG
        if a.lower() == z.lower():
            return "Eine Quelle kann keinen Vorrang vor sich selbst haben – das speichere ich nicht."
        regeln = self._vorrang_regeln()
        if any(x.lower() == a.lower() and y.lower() == z.lower() for x, y, r in regeln):
            return "Das steht schon im Speicher."
        gegen = [r for x, y, r in regeln if x.lower() == z.lower() and y.lower() == a.lower()]
        zeilen = [f"Vorrangregel: {a} vor {z}.",
                  f"Gibt es für dieselbe Sache Werte aus beiden, schlage ich zuerst den von „{a}“ vor.",
                  "Entscheiden tust weiter du: gespeichert oder ersetzt wird nur nach deinem „ja“."]
        if gegen:
            zeilen.insert(0, f"Achtung – Widerspruch zu deiner Regel „{z} vor {a}“ (Kontrolle auch bei dir selbst).")
            zeilen.append(f"Bei „ja“ gilt die neue Regel; „{z} vor {a}“ bleibt als „veraltet“ erhalten.")
        kreis = self._vorrang_kreis(a, z, ohne={r["id"] for r in gegen})   # [TE] ab 1.23: Kreise erkennen
        if kreis:
            zeilen.insert(0, "Achtung – damit entsteht ein Kreis: " + " · ".join(kreis + [f"{a} vor {z}"])
                          + " – dafür kann ich keinen Vorschlag machen (du entscheidest).")

        def speichern():
            for r in gegen:
                self.s.veralten(r)
            bid = self.s.neue_beziehung(self._quellknoten(a), VORRANG, self._quellknoten(z), BESTAETIGT,
                                        QUELLE_INHABER)
            return [(bid, ERGAENZT)] + [(r["id"], MACHT_VERALTET) for r in gegen], "Vorrangregel gespeichert."
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _zeige_vorrang(self):
        regeln = self._vorrang_regeln()
        if not regeln:
            return "Noch keine Vorrangregeln. Festlegen so:  Vorrang: eigene Erfahrung vor Hersteller."
        return ("Deine Vorrangregeln (nur für Vorschläge – du entscheidest):\n"
                + "\n".join(f"  - {a} vor {z}" for a, z, r in regeln))

    # ---------------------- Regelbox (ab 1.23, Plan A + M) ----------------------
    def _regelbox_satz(self, teil, st):
        """[TE] ab 1.23: feste Satzformen der Regelbox, des Ausgangs und „prüfe eingang <Datei>“.
        Liefert die Antwort oder None - dann geht der Satz normal weiter (nicht raten)."""
        m = EINGANG_DATEI.match(st)
        if m:
            return self._eingang_pruefen(m.group("datei"))
        if REGELN_PRUEFEN.match(st):
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Regeln prüfen (feste Satzform)")
            return self._pruefe_regeln()
        m = REGELN_ZEIGEN.match(st)
        if m:
            self._neuer_vorgang(teil)
            return self._zeige_regeln(m.group("box"))
        m = REGEL_WEG.match(st)
        if m:
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Regel zurücknehmen (feste Satzform)")
            return self._regel_zuruecknehmen(int(m.group("nr") or m.group("nr2")))
        m = REGEL_BUENDEL.match(st)
        if m:
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Regeln bündeln (feste Satzform)")
            return self._regel_buendeln([int(x) for x in re.findall(r"\d+", m.group("nrn"))], m.group("box"))
        m = REGEL_SATZ.match(st)
        if m:
            self._neuer_vorgang(teil)
            self._schritt("Vorgangsart", "Regel festlegen (feste Satzform U–B–U)")
            return self._regel_festlegen(m.group("von"), m.group("wort"), m.group("nach"))
        if AUSGANG_ZEIGEN.match(st):
            self._neuer_vorgang(teil)
            return self._zeige_ausgang()
        if AUSGANG_OEFFNEN.match(st):
            return self._ausgang_oeffnen()
        m = DARF_SATZ.match(st)
        if m:
            antwort = self._darf(teil, m.group("was"), m.group("ziel"))
            if antwort is not None:
                return antwort
        m = NICHT_MEHR_SATZ.match(st)
        if m:
            antwort = self._ausgang(teil, m.group("was"), m.group("ziel"), nicht_mehr=True)
            if antwort is not None:
                return antwort
        m = BRAUCHE_SATZ.match(st)
        if m:
            antwort = self._ausgang(teil, m.group("was"), m.group("ziel"), nicht_mehr=bool(m.group("nicht")))
            if antwort is not None:
                return antwort
        m = GIB_WEITER_SATZ.match(st)
        if m:
            antwort = self._ausgang(teil, m.group("was") or m.group("was2"), m.group("ziel") or m.group("ziel2"))
            if antwort is not None:
                return antwort
        return None

    def _ist_regelbox_satz(self, st):
        """[TE] ab 1.23: Satz der Regelbox oder des Ausgangs? (damit er eine offene Rückfrage verlässt)"""
        if any(r.match(st) for r in (REGEL_SATZ, REGEL_WEG, REGEL_BUENDEL, REGELN_ZEIGEN, REGELN_PRUEFEN,
                                     AUSGANG_ZEIGEN, AUSGANG_OEFFNEN, EINGANG_DATEI)):
            return True
        m = DARF_SATZ.match(st)
        if m and self._punkt(m.group("was")) is not None:
            return True
        for r in (NICHT_MEHR_SATZ, BRAUCHE_SATZ):
            m = r.match(st)
            if m and self._datei_punkt(m.group("was")) is not None:
                return True
        m = GIB_WEITER_SATZ.match(st)
        return bool(m) and self._datei_punkt(m.group("was") or m.group("was2")) is not None

    # ---------------- Fotos und Texte als Punkte (Regel-Seite, Prüfstelle, Ausgang) ----------------
    def _bilddateien(self):
        ordner = self._bilder_ordner()
        return sorted(f for f in os.listdir(ordner)
                      if os.path.isfile(os.path.join(ordner, f)) and f.lower().endswith(BILD_ENDUNGEN))

    def _datei_eintrag(self, art, datei, anlegen=False):
        """Eintrag (Wegweiser, Grundregel 3) zu einer Datei in 'bilder' oder 'texte' - auf Wunsch neu."""
        typ = FOTO_TYP if art == FOTO_TYP else TEXT_TYP
        for e in self.s.aktuelle(nur=typ):
            if json.loads(e["inhalt"]).get("datei") == datei:
                return e["id"]
        if not anlegen:
            return None
        name = f"Foto {datei}" if typ == FOTO_TYP else f"Text {datei[:-4]}"
        return self.s.neu(name, typ, {"datei": datei}, BESTAETIGT, QUELLE_INHABER)

    def _fund_punkt(self, fund):
        art, nr, e, datei = fund
        if art == FOTO_TYP:
            kurz = f"Foto {nr}" if nr else f"Foto {datei}"
            return {"art": FOTO_TYP, "datei": datei, "eid": e["id"] if e is not None else None, "kurz": kurz,
                    "name": f"{kurz} ({datei})" if nr else kurz}
        return {"art": TEXT_TYP, "datei": datei, "eid": self._datei_eintrag(TEXT_TYP, datei),
                "kurz": f"Text {datei[:-4]}", "name": f"Text {datei[:-4]}"}

    def _datei_punkt_aus(self, e):
        datei = json.loads(e["inhalt"]).get("datei", "")
        if e["typ"] == FOTO_TYP:
            nr = next((n for n, (x, d, z) in enumerate(self._fotos(), 1) if x["id"] == e["id"]), 0)
            return self._fund_punkt((FOTO_TYP, nr, e, datei))
        return self._fund_punkt((TEXT_TYP, 0, e, datei))

    def _datei_punkt(self, text):
        """[TE] ab 1.23: „Foto 3“, „das Foto Voliere“, „Text Einkaufsliste“, „das“ (zuletzt gezeigt) ->
        {"art", "datei", "eid", "name", "kurz"}. ("fehler", meldung), wenn du ausdrücklich Foto oder Text
        gesagt hast, es aber nicht eindeutig ist. None, wenn es keine Datei ist (dann geht der Satz normal weiter)."""
        t = re.sub(r"\s+", " ", (text or "").strip().strip("„“\"'")).strip()
        t = re.sub(r"^(?:das|die|den|dem|der|mein(?:e|en|em)?)\s+(?=\S)", "", t, flags=re.I)
        if t.lower() in ("das", "dies", "es", "dieses", "diese"):
            for x in reversed(self.letzte_fakten):
                e = self.s.aktuell(x)
                if e is not None and e["typ"] in (FOTO_TYP, TEXT_TYP):
                    return self._datei_punkt_aus(e)
            return None
        m = re.match(r"(?P<art>foto|bild|text|datei|diktat)\b\.?\s*(?:nr\.?|nummer)?\s*(?P<was>.*)$", t, re.I)
        art = None
        if m:
            art = FOTO_TYP if m.group("art").lower() in ("foto", "bild") else TEXT_TYP
            t = re.sub(r"^(?:von|vom|mit|zu|zum|zur)\s+", "", m.group("was").strip(), flags=re.I)
            t = re.sub(r"^(?:der|die|das|dem|den|einer|einem)\s+", "", t, flags=re.I).strip()
        tl, funde = t.lower(), []
        if art in (None, FOTO_TYP):
            fotos = self._fotos()
            if art and tl.isdigit():
                n = int(tl)
                funde += [(FOTO_TYP, n, fotos[n - 1][0], fotos[n - 1][1])] if 0 < n <= len(fotos) else []
            else:
                for nr, (e, datei, zeigt) in enumerate(fotos, 1):
                    genau = bool(tl) and (tl in (datei.lower(), os.path.splitext(datei)[0].lower())
                                          or tl in [z.lower() for z in zeigt])
                    teils = bool(tl) and tl in (datei + " " + " ".join(zeigt)).lower()
                    if genau or (art and (teils or not tl)):
                        funde.append((FOTO_TYP, nr, e, datei))
                if art and not funde and tl:
                    bekannt = {d for x, d, z in fotos}
                    funde += [(FOTO_TYP, 0, None, f) for f in self._bilddateien() if f not in bekannt
                              and tl in (f.lower(), os.path.splitext(f)[0].lower())]
        if art in (None, TEXT_TYP) and tl:
            vl = self._vl()
            genau = [f for f in vl.dateien() if tl in (f[:-4].lower(), f.lower())]
            funde += [(TEXT_TYP, 0, None, f) for f in (genau if (genau or not art) else vl.finde(t))]
        if not funde:
            if art is None:
                return None
            wo, liste = ("Foto", "zeige fotos") if art == FOTO_TYP else ("Text", "zeige texte")
            return ("fehler", f"Ein {wo} „{t}“ finde ich nicht. ('{liste}' zeigt alle)" if t
                    else f"Welches {wo}? ('{liste}' zeigt alle)")
        if len(funde) > 1:
            if art is None:
                return None
            if art == TEXT_TYP:                 # [TE] ab 1.25: Texte mit ihrer Nummer aus „zeige texte“
                vl = self._vl()
                alle = vl.dateien()
                return ("fehler", f"Dazu passen {len(funde)} Texte – welcher? Sag „Text <Nummer>“:\n"
                        + "\n".join(f"  {alle.index(f[3]) + 1}) {vl.anzeige(f[3])}" for f in funde[:12] if f[3] in alle)
                        + (f"\n  … und {len(funde) - 12} weitere" if len(funde) > 12 else ""))
            return ("fehler", f"Dazu passen {len(funde)} " + ("Fotos" if art == FOTO_TYP else "Texte")
                    + " – welches genau?\n" + "\n".join(f"  - {self._fund_punkt(f)['name']}" for f in funde[:8]))
        return self._fund_punkt(funde[0])

    def _punkt(self, text):
        """[TE] ab 1.23: Datei (Foto/Text) oder ein Eintrag im Speicher -> dict, ("fehler", meldung) oder None."""
        d = self._datei_punkt(text)
        if d is not None:
            return d
        t = re.sub(r"\s+", " ", (text or "").strip().strip("„“\"'")).strip()
        t = re.sub(r"^(?:der|die|das|den|dem)\s+(?=\S)", "", t, flags=re.I)
        if not t or t.lower() in PRONOMEN:
            return None
        treffer = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == t.lower()
                   and not (e["typ"] == INHABER_TYP and e["bezeichnung"] == INHABER_PLATZHALTER)]
        if not treffer:
            treffer = [e for e in self.a.finde(t) if e is not None]
        if len(treffer) > 1:
            return ("fehler", self._mehrdeutig(t, treffer))
        if not treffer:
            return None
        e = treffer[0]
        return {"art": e["typ"], "datei": json.loads(e["inhalt"]).get("datei"), "eid": e["id"],
                "name": self.f.name(e), "kurz": self.f.name(e)}

    @staticmethod
    def _bereich_name(text):
        t = re.sub(r"^(?:das|die|der|alles?)\s+", "", (text or "").strip().lower()).replace("oe", "ö")
        if re.fullmatch(r"privat(?:e[snrm]?|es|sachen)?", t):
            return "privat"
        if re.fullmatch(r"arbeit(?:ssachen)?", t):
            return "Arbeit"
        if re.fullmatch(r"öffentlich(?:e[snrm]?)?", t):
            return "öffentlich"
        return None

    def _regel_seite(self, text, ziel=False):
        """Eine Seite einer Regel: Bereich, Foto/Text, vorhandener Eintrag oder neu.
        Liefert {"eid" (None = neu), "name", "art", "datei"} oder ("fehler", meldung)."""
        t = re.sub(r"\s+", " ", text or "").strip().strip("„“\"'")
        t = re.sub(r"^(?:alles\s+)?(?:aus\s+)?(?:dem\s+)?bereich\s+", "", t, flags=re.I).strip()
        b = None if ziel else self._bereich_name(t)
        if b:
            da = [e for e in self.s.aktuelle(nur=BEREICH_TYP) if e["bezeichnung"] == b]
            return {"eid": da[0]["id"] if da else None, "name": b, "art": "bereich", "datei": None}
        p = self._punkt(t)
        if isinstance(p, tuple):
            return p
        if p is not None:
            return {"eid": p["eid"], "name": p["name"], "art": p["art"], "datei": p.get("datei")}
        t = re.sub(r"^(?:den|die|das|dem|der)\s+", "", t, flags=re.I)
        return {"eid": None, "name": (t[:1].upper() + t[1:]) if ziel else t, "art": "neu", "datei": None}

    # ---------------- Regeln lesen (über die Übergabestelle, Plan E) ----------------
    def _regeln(self, alle=False):
        """[TE] ab 1.23: deine Regeln, gelesen über die Übergabestelle (Plan E: in jeder Box gleich).
        Die Nummer ist die Reihenfolge des ersten Speicherns und bleibt - auch wenn eine Regel
        zurückgenommen wird. alle=True: auch zurückgenommene."""
        kennungen = []
        for b in self.s.beziehungen(typen=list(REGEL_WOERTER), alle=True):
            if kennung_von(b) not in kennungen:
                kennungen.append(kennung_von(b))
        heute, ergebnis = datetime.now().date(), []
        for nr, k in enumerate(kennungen, 1):
            u, b = self.s.uebergabe(k), self.s.beziehung_aktuell(k)
            if u is None or b is None:
                continue
            r = {"nr": nr, "kennung": k, "u": u, "b": b, "wort": u["inhalt"]["bezug"], "von": u["inhalt"]["von"],
                 "nach": u["inhalt"]["nach"], "zeit": u["zeit"], "zustand": u["zustand"], "gilt": True, "grund": None}
            r.update(self._regel_zeitraum(k))
            if u["zustand"] in GILT_NICHT:
                am = [x["zeitpunkt"] for x in self._regel_belege(k) if x["art"] == MACHT_VERALTET]
                r["gilt"], r["grund"] = False, "zurückgenommen" + (f" am {tag(am[-1])}" if am else "")
            elif r["ab"] and heute < r["ab"]:
                r["gilt"], r["grund"] = False, f"gilt erst ab {r['ab'].strftime('%d.%m.%Y')}"
            elif r["bis"] and heute > r["bis"]:
                r["gilt"], r["grund"] = False, f"abgelaufen (galt bis {r['bis'].strftime('%d.%m.%Y')})"
            if alle or u["zustand"] not in GILT_NICHT:
                ergebnis.append(r)
        return ergebnis

    def _regel_zeitraum(self, k):
        """Grundregel 8: Zeit an einer Regel („Das gilt bis 31.12.2026.“) - als Datum gelesen, sonst nicht geprüft."""
        z = {"ab": None, "bis": None, "ab_text": None, "bis_text": None}
        for x in self.s.beziehungen(von=k):
            w = self.a.kanonisch(x["typ"])
            if w in ("ab", "seit", "bis"):
                feld = "bis" if w == "bis" else "ab"
                text = self.f.punkt_name(x["nach"])
                z[feld], z[feld + "_text"] = datum_lesen(text, ende=feld == "bis"), text
        return z

    def _regel_belege(self, k):
        ids = [z["id"] for z in self.s.db.execute("SELECT id FROM beziehung WHERE kennung = ? ORDER BY rowid", (k,))]
        return self.s.belege(ids)

    def _regel_text(self, r):
        if r.get("text"):
            return r["text"]
        return (f"Regel {r['nr']}: [{self.f.punkt_name(r['von'])}] --{REGEL_WOERTER.get(r['wort'], r['wort'])}--> "
                f"[{self.f.punkt_name(r['nach'])}]")

    def _regel_info(self, r):
        """Wer, wann, was (Grundregel 11) - und ab/bis (Grundregel 8)."""
        teile = [f"seit {tag(r['zeit'])}"]
        belege = self._regel_belege(r["kennung"])
        m = re.search(r"\(Vorschlag aus [^\\]+\\(?P<d>[^,]+), Zeile", belege[0]["original"]) if belege else None
        teile.append(f"Vorschlag von {self._ki_name(m.group('d'))}, von dir bestätigt" if m else "von dir")
        if r.get("ab_text"):
            teile.append(f"ab {r['ab_text']}" + ("" if r["ab"] else " (Datum nicht lesbar)"))
        if r.get("bis_text"):
            teile.append(f"bis {r['bis_text']}" + ("" if r["bis"] else " (Datum nicht lesbar)"))
        buendel = [self.f.punkt_name(b["nach"]) for b in self.s.beziehungen(von=r["kennung"], typen=[GEHOERT_ZU])]
        if buendel:
            teile.append("Bündel: " + ", ".join(buendel))
        if not r["gilt"] and r.get("grund"):
            teile.append(r["grund"])
        return " · ".join(teile)

    # ---------------- Box in Box (Grundregel 7) ----------------
    def _huellen(self, eid):
        """[TE] ab 1.23: Box in Box - eid selbst und jede Box, in der es steckt (Bereich, „gehört zu“, bei Fotos
        auch, was sie zeigen), beliebig tief. Kreise werden erkannt (Grundregel 9: Ziel erreicht - STOPP).
        Liefert {punkt_id: [Beziehungen auf dem Weg dorthin]}."""
        wege, offen = {eid: []}, [eid]
        while offen:
            k = offen.pop(0)
            for b in self.s.beziehungen(von=k, typen=[GEHOERT_ZU, BEREICH, ZEIGT]):
                if b["nach"] not in wege:
                    wege[b["nach"]] = wege[k] + [b]
                    offen.append(b["nach"])
        return wege

    def _ziel_huellen(self, zid):
        """Wohin? Facebook steckt in „soziale Dienste“, wenn Facebook dazugehört (nur „gehört zu“)."""
        wege, offen = {zid: []}, [zid]
        while offen:
            k = offen.pop(0)
            for b in self.s.beziehungen(von=k, typen=[GEHOERT_ZU]):
                if b["nach"] not in wege:
                    wege[b["nach"]] = wege[k] + [b]
                    offen.append(b["nach"])
        return wege

    def _weg_text(self, weg):
        worte = {GEHOERT_ZU: "gehört zu", BEREICH: "ist im Bereich", ZEIGT: "zeigt"}
        return " · ".join(f"{self.f.punkt_name(b['von'])} {worte.get(b['typ'], self.f.wort(b['typ']))} "
                          f"{self.f.punkt_name(b['nach'])}" for b in weg)

    # ---------------- Prüfstelle (Grundregel 4 + 6) ----------------
    def _empfaenger(self, ziel_text):
        """[TE] ab 1.23: wohin? (Facebook, ChatGPT …) -> (eintrag oder None, name)."""
        name = re.sub(r"\s+", " ", ziel_text or "").strip().strip("„“\"'")
        name = re.sub(r"^(?:den|die|das|dem|der)\s+", "", name, flags=re.I).strip()
        treffer = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == name.lower()]
        if treffer:
            return treffer[0], treffer[0]["bezeichnung"]
        return None, name[:1].upper() + name[1:]

    def _pruefstelle(self, punkt, ziel_text):
        """Grundregel 4 + 6: erst prüfen, dann handeln - nur die passenden Regeln, aber alle.
        Liefert {"ergebnis": NUR_MIT_JA | NIE | DRIN, "zeilen", "ziel" (Eintrag oder None), "ziel_name"}."""
        ziel, ziel_name = self._empfaenger(ziel_text)
        self._schritt("Prüfstelle", f"{punkt['name']} → {ziel_name} (Grundregel 4: erst prüfen, dann handeln)")
        huellen = self._huellen(punkt["eid"]) if punkt.get("eid") else {}
        zhuellen = self._ziel_huellen(ziel["id"]) if ziel is not None else {}
        boxen = [self.f.punkt_name(k) for k in huellen if k != punkt.get("eid")]
        self._schritt("Boxen", ", ".join(boxen) if boxen else "keine – steckt in nichts")
        alle = self._regeln()
        passend = [r for r in alle if r["gilt"] and r["von"] in huellen and r["nach"] in zhuellen]
        self._schritt("Regeln", f"{len(passend)} von {len(alle)} passen (Grundregel 6: nur die passenden, aber alle)")
        zeilen = [f"{punkt['name']} → {ziel_name}"]
        for r in passend:
            weg = huellen[r["von"]] + zhuellen[r["nach"]]
            zeilen.append(f"  - {self._regel_text(r)} greift" + (f"  (weil: {self._weg_text(weg)})" if weg else ""))
        if passend:
            nie = [r for r in passend if r["wort"] == NIE]
            if nie and len(nie) < len(passend):
                zeilen.append("  - Widerspruch: „nie“ und „nur mit ja“ greifen beide – bis du entscheidest, "
                              "gilt die strengere: nie.")
            ergebnis = NIE if nie else NUR_MIT_JA
        else:
            zeilen.append("  - Keine passende Regel – auch das ist eine Information (Grundregel 12).")
            info = self.bereich_karte().get(punkt["eid"]) if punkt.get("eid") else None   # [TE] ab 1.29 (B3)
            eigene = list(info["bereiche"]) if info else []
            woher = (info.get("woher") or "eigener Bereich") if eigene else "eigener Bereich"
            if eigene and woher != "eigener Bereich":
                woher = f"geerbt: {woher}"
            if "öffentlich" in eigene:
                zeilen.append(f"  - Bereich {', '.join(eigene)} ({woher}) → öffentlich darf raus, "
                              "aber nur nach deinem „ja“.")
                ergebnis = NUR_MIT_JA
            else:
                zeilen.append(f"  - Bereich: {', '.join(eigene) if eigene else 'keiner'} → nicht öffentlich, "
                              "also bleibt es drin.")
                ergebnis = DRIN
        for k, weg in huellen.items():          # zeigen, nicht entscheiden (Grundregel 4)
            if len(weg) == 1 and weg[0]["typ"] == ZEIGT and "privat" in self.bereiche_von(k) and ergebnis != NIE:
                zeilen.append(f"  - Achtung: {punkt['name']} zeigt {self.f.punkt_name(k)} – das ist privat.")
        self._schritt("Ergebnis", {NUR_MIT_JA: "nur mit deinem „ja“", NIE: "nie", DRIN: "bleibt drin"}[ergebnis])
        return {"ergebnis": ergebnis, "zeilen": zeilen, "ziel": ziel, "ziel_name": ziel_name}

    def _darf(self, teil, was, ziel_text):
        """„Darf Foto 1 an Facebook?“ - Probe an der Prüfstelle: ich prüfe, ich handle nicht."""
        punkt = self._punkt(was)
        if punkt is None:
            return None
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Probe an der Prüfstelle (feste Satzform) – ohne Handeln")
        if isinstance(punkt, tuple):
            return punkt[1]
        p = self._pruefstelle(punkt, ziel_text)
        ende = {NUR_MIT_JA: "Ergebnis: NUR MIT DEINEM „JA“ – ich würde fragen, bevor etwas rausgeht.",
                NIE: "Ergebnis: NIE – das gebe ich nicht raus, auch nicht mit „ja“. Ändern kannst nur du "
                     "(Regel zurücknehmen: zeige regeln).",
                DRIN: "Ergebnis: BLEIBT DRIN – dafür fehlt eine Freigabe (Bereich öffentlich oder eine Regel)."}
        zeilen = ["Probe – ich prüfe nur, ich handle nicht:"] + p["zeilen"] + [ende[p["ergebnis"]]]
        if punkt.get("art") in (FOTO_TYP, TEXT_TYP) and p["ergebnis"] == NUR_MIT_JA:
            zeilen.append(f"Weitergeben (Kopie in den Ausgang):  Ich brauche {punkt['kurz']} für {p['ziel_name']}.")
        self.letzte_fakten, self.letzte_art = ([punkt["eid"]] if punkt.get("eid") else []), "fakten"
        return "\n".join(zeilen)

    # ---------------------- Ausgang (ab 1.23 - einmalige Freigabe) ----------------------
    def _ausgang_ordner(self, anlegen=True):
        ordner = os.path.join(os.path.dirname(self._vl().ordner), ORDNER_AUSGANG)
        if anlegen:
            os.makedirs(ordner, exist_ok=True)
        return ordner

    @staticmethod
    def _ziel_ordnername(name):
        return re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", name or "").strip().strip(".")[:40].strip() or "Ziel"

    def _ausgang_pfade(self):
        try:
            pfade = self._einstellungen()[0]().get("ausgang", {})
        except Exception:
            pfade = {}
        return pfade if isinstance(pfade, dict) else {}

    def _ausgang_merken(self, kennung, rel):
        laden, speichern = self._einstellungen()
        daten = laden()
        daten.setdefault("ausgang", {})[kennung] = rel
        speichern(daten)

    def _ausgang_vergessen(self, kennung):
        laden, speichern = self._einstellungen()
        daten = laden()
        if kennung in daten.get("ausgang", {}):
            del daten["ausgang"][kennung]
            speichern(daten)

    def _freigaben(self, alle=False):
        """Vermerke im Speicher: was ist für wen freigegeben (aktiv) - alle=True: auch beendete."""
        pfade, ordner, ergebnis = self._ausgang_pfade(), self._ausgang_ordner(anlegen=False), []
        for b in self.s.beziehungen(typen=[FREIGEGEBEN], alle=alle):
            e, z = self.s.aktuell(b["von"]), self.s.aktuell(b["nach"])
            datei = json.loads(e["inhalt"]).get("datei") if e is not None else None
            rel = pfade.get(kennung_von(b)) or (os.path.join(self._ziel_ordnername(z["bezeichnung"]), datei)
                                                if z is not None and datei else None)
            pfad = os.path.join(ordner, rel) if rel else None
            name = (self._datei_punkt_aus(e)["name"] if e is not None and e["typ"] in (FOTO_TYP, TEXT_TYP)
                    else self.f.name(e) if e is not None else "?")
            ergebnis.append({"b": b, "eid": b["von"], "name": name,
                             "ziel_name": z["bezeichnung"] if z is not None else "?", "seit": tag(b["zeitpunkt"]),
                             "kopie": pfad, "kopie_rel": os.path.join(ORDNER_AUSGANG, rel) if rel else "?",
                             "da": bool(pfad and os.path.exists(pfad)), "aktiv": b["status"] not in GILT_NICHT})
        return ergebnis

    def _ausgang(self, teil, was, ziel_text, nicht_mehr=False):
        """„Ich brauche Foto 1 für Facebook.“ - erst die Prüfstelle, dann dein „ja“, dann eine KOPIE in den Ausgang.
        Luna geht nicht ins Internet: hochladen tust du selbst."""
        punkt = self._datei_punkt(was)
        if punkt is None:
            return None
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Ausgang: " + ("Freigabe beenden" if nicht_mehr else "einmalige Freigabe")
                      + " (feste Satzform)")
        if isinstance(punkt, tuple):
            return punkt[1]
        if nicht_mehr:
            return self._ausgang_beenden(punkt, ziel_text)
        p = self._pruefstelle(punkt, ziel_text)
        if p["ergebnis"] != NUR_MIT_JA:
            rat = ("Ändern kannst nur du: die Regel zurücknehmen (zeige regeln)." if p["ergebnis"] == NIE else
                   "Wenn es raus soll: Bereich auf öffentlich setzen (Baum „Bereiche“, „Fotos“ oder „Texte“) oder "
                   f"eine Regel, z. B.:  Regel: privat nur mit ja an {p['ziel_name']}.")
            return "\n".join(["Das gebe ich nicht frei:"] + p["zeilen"] + [rat])
        aktiv = [f for f in self._freigaben() if f["eid"] == punkt["eid"]
                 and f["ziel_name"].lower() == p["ziel_name"].lower()]
        if aktiv and aktiv[0]["da"]:
            return (f"Liegt schon im Ausgang: {aktiv[0]['kopie_rel']} (seit {aktiv[0]['seit']}).\n"
                    f"Nicht mehr gebraucht?  {punkt['kurz']} für {p['ziel_name']} brauche ich nicht mehr.")
        quelle = os.path.join(self._bilder_ordner() if punkt["art"] == FOTO_TYP else self._texte_ordner(),
                              punkt["datei"])
        if not os.path.exists(quelle):
            return f"„{punkt['datei']}“ liegt nicht mehr im Ordner – da kann ich nichts kopieren."
        unter = self._ziel_ordnername(p["ziel_name"])
        zeilen = ["Prüfstelle (Grundregel 4 – erst prüfen, dann handeln):"] + p["zeilen"] + [
            f"Bei „ja“ lege ich eine KOPIE nach {os.path.join(ORDNER_AUSGANG, unter, punkt['datei'])}. "
            "Das Original bleibt, wo es ist.",
            "Hochladen tust du selbst – ich gehe nicht ins Internet.",
            f"Danach wieder weg damit:  {punkt['kurz']} für {p['ziel_name']} brauche ich nicht mehr."]
        if aktiv:
            zeilen.append("(Die alte Kopie fehlt im Ordner – ich lege sie neu ab.)")

        def speichern():
            self._ohne_bereichsfrage = True
            ordner = os.path.join(self._ausgang_ordner(), unter)
            os.makedirs(ordner, exist_ok=True)
            name, (stamm, endung), n = punkt["datei"], os.path.splitext(punkt["datei"]), 2
            while os.path.exists(os.path.join(ordner, name)):
                name, n = f"{stamm} ({n}){endung}", n + 1
            pfad = os.path.join(ordner, name)
            shutil.copy2(quelle, pfad)
            try:
                wirkungen = []
                eid = punkt["eid"] or self._datei_eintrag(punkt["art"], punkt["datei"], anlegen=True)
                zid = p["ziel"]["id"] if p["ziel"] is not None else self.s.neu(p["ziel_name"], UNBESTIMMT, {},
                                                                              BESTAETIGT, QUELLE_INHABER)
                for f in aktiv:
                    self.s.veralten(f["b"])
                    wirkungen.append((f["b"]["id"], MACHT_VERALTET))
                bid = self.s.neue_beziehung(eid, FREIGEGEBEN, zid, BESTAETIGT, QUELLE_INHABER)
                self._ausgang_merken(bid, os.path.join(unter, name))
            except Exception:
                os.remove(pfad)
                raise
            return ([(bid, ERGAENZT)] + wirkungen,
                    f"Freigegeben: Die Kopie liegt in {os.path.join(ORDNER_AUSGANG, unter, name)} – "
                    "das Original bleibt.")
        return self._bestaetigen("\n".join(zeilen), speichern, frage="Freigeben?")

    def _ausgang_beenden(self, punkt, ziel_text):
        ziel, ziel_name = self._empfaenger(ziel_text)
        aktiv = [f for f in self._freigaben() if f["eid"] == punkt["eid"]
                 and f["ziel_name"].lower() == ziel_name.lower()]
        if not aktiv:
            return f"Für {ziel_name} liegt von {punkt['kurz']} nichts im Ausgang. ('zeige ausgang')"
        f = aktiv[0]
        zeilen = [f"Freigabe beenden: {f['name']} → {f['ziel_name']} (seit {f['seit']})",
                  f"Ich lösche die Kopie {f['kopie_rel']}." if f["da"] else "Die Kopie liegt schon nicht mehr im Ordner.",
                  "Der Vermerk bleibt: was, wann, an wen (Grundregel 11).",
                  f"Was schon hochgeladen ist, hole ich nicht zurück – das geht nur bei {f['ziel_name']} selbst."]

        def speichern():
            self._ohne_bereichsfrage = True
            self.s.veralten(f["b"])
            if f["da"] and os.path.exists(f["kopie"]):
                os.remove(f["kopie"])
            self._ausgang_vergessen(kennung_von(f["b"]))
            return ([(f["b"]["id"], MACHT_VERALTET)],
                    "Freigabe beendet – " + ("Kopie gelöscht" if f["da"] else "die Kopie war schon weg")
                    + ", der Vermerk bleibt.")
        return self._bestaetigen("\n".join(zeilen), speichern, frage="Kopie löschen und Freigabe beenden?")

    def _zeige_ausgang(self):
        alle = self._freigaben(alle=True)
        if not alle:
            return "Im Ausgang liegt nichts. Freigeben so:  Ich brauche Foto 1 für Facebook."
        aktiv = [f for f in alle if f["aktiv"]]
        beendet = [f for f in alle if not f["aktiv"]]
        zeilen = (["Im Ausgang (einmalig freigegeben – hochladen tust du selbst):"] if aktiv
                  else ["Im Ausgang liegt gerade nichts."])
        zeilen += [f"  - {f['name']} → {f['ziel_name']} · seit {f['seit']} · "
                   + (f"Kopie: {f['kopie_rel']}" if f["da"] else "Kopie fehlt im Ordner") for f in aktiv]
        if beendet:
            zeilen.append("Beendet (der Vermerk bleibt – Grundregel 11):")
            for f in beendet:
                am = [x["zeitpunkt"] for x in self.s.belege([f["b"]["id"]]) if x["art"] == MACHT_VERALTET]
                zeilen.append(f"  - {f['name']} → {f['ziel_name']} · freigegeben am {f['seit']}"
                              + (f" · beendet am {tag(am[-1])}" if am else ""))
        zeilen.append("Ordner öffnen: öffne ausgang  ·  beenden: „… für … brauche ich nicht mehr.“")
        self.letzte_fakten, self.letzte_art = [f["b"]["id"] for f in aktiv], "fakten"
        return "\n".join(zeilen)

    def _ausgang_oeffnen(self):
        try:
            self._oeffnen(self._ausgang_ordner())
        except Exception as fehler:
            return f"Den Ordner konnte ich nicht öffnen ({fehler})."
        return f"Der Ordner '{ORDNER_AUSGANG}' ist geöffnet – von dort lädst du hoch."

    # ---------------------- Regeln festlegen, zeigen, prüfen ----------------------
    def _regel_festlegen(self, von_text, wort_text, nach_text):
        """Grundregel 1 + 2: eine Regel hat genau die Form U–B–U - fehlt ein Teil, speichere ich nichts."""
        wort = NIE if re.match(r"\s*(?:nie|nicht)", wort_text, re.I) else NUR_MIT_JA
        von, nach = self._regel_seite(von_text), self._regel_seite(nach_text, ziel=True)
        for seite in (von, nach):
            if isinstance(seite, tuple):
                return seite[1]
        if not von["name"].strip() or not nach["name"].strip():
            return ("Eine Regel braucht zwei Seiten und einen Bezug (ohne 2 keine 3), so:  "
                    "Regel: privat nur mit ja an Facebook.")
        if (von["eid"] is not None and von["eid"] == nach["eid"]) or von["name"].lower() == nach["name"].lower():
            return "Beide Seiten sind gleich – ohne Unterschied gibt es nichts zu regeln (Grundregel 1)."
        alle = self._regeln()
        gleich = [r for r in alle if von["eid"] is not None and nach["eid"] is not None
                  and r["von"] == von["eid"] and r["nach"] == nach["eid"]]
        schon = [r for r in gleich if r["wort"] == wort]
        if schon:
            self.letzte_fakten, self.letzte_art = [schon[0]["kennung"]], "fakten"
            return f"Das steht schon im Speicher: {self._regel_text(schon[0])}."
        gegen = [r for r in gleich if r["wort"] != wort]
        nr = len(self._regeln(alle=True)) + 1
        neu = {"nr": nr, "wort": wort, "von": von["eid"], "nach": nach["eid"], "kennung": None, "gilt": True,
               "text": f"Regel {nr}: [{von['name']}] --{REGEL_WOERTER[wort]}--> [{nach['name']}]"}
        zeilen = [neu["text"]]
        if wort == NUR_MIT_JA:
            zeilen.append(f"Heißt: {von['name']} darf an {nach['name']} – aber nur nach deinem „ja“, jedes Mal einzeln.")
        else:
            zeilen.append(f"Heißt: {von['name']} gebe ich nie an {nach['name']} – auch nicht mit „ja“. "
                          "Ändern kannst nur du.")
        if von["art"] == "bereich" and von["name"] != "öffentlich" and wort == NUR_MIT_JA:
            zeilen.append(f"(Ohne diese Regel bliebe „{von['name']}“ drin – raus darf sonst nur Öffentliches.)")
        if von["art"] == "neu":
            zeilen.append(f"Neu im Speicher: {von['name']} – die Regel gilt für alles, was dazugehört (Box in Box).")
        if nach["art"] == "neu":
            zeilen.append(f"Neu im Speicher: {nach['name']}.")
        if gegen:
            zeilen.insert(0, "Achtung – Widerspruch zu " + ", ".join(self._regel_text(r) for r in gegen)
                          + " (Kontrolle auch bei dir selbst).")
            zeilen.append("Bei „ja“ gilt die neue Regel; die alte bleibt als „zurückgenommen“ sichtbar.")
        andere = [r for r in alle if r["gilt"] and all(r["kennung"] != g["kennung"] for g in gegen)]
        for r1, r2, v, n in self._ueberschneidungen([neu] + andere, nur=neu):
            anderer = r2 if r1 is neu else r1
            wo = "; ".join(x for x in (v, n) if x and x != "gleich") or "gleiche Seiten"
            zeilen.append(f"Achtung – Überschneidung mit {self._regel_text(anderer)} ({wo}): "
                          "beim Handeln gilt dann die strengere (nie). Du entscheidest.")

        def speichern():
            self._ohne_bereichsfrage = True
            vid = von["eid"]
            if vid is None:
                if von["art"] == "bereich":
                    vid = self._bereich_eintrag(von["name"])
                elif von.get("datei"):
                    vid = self._datei_eintrag(von["art"], von["datei"], anlegen=True)
                else:
                    vid = self.s.neu(von["name"], UNBESTIMMT, {}, BESTAETIGT, QUELLE_INHABER)
            nid = nach["eid"]
            if nid is None:
                nid = (self._datei_eintrag(nach["art"], nach["datei"], anlegen=True) if nach.get("datei")
                       else self.s.neu(nach["name"], UNBESTIMMT, {}, BESTAETIGT, QUELLE_INHABER))
            for r in gegen:
                self.s.veralten(r["b"])
            bid = self.s.neue_beziehung(vid, wort, nid, BESTAETIGT, QUELLE_INHABER)
            return ([(bid, ERGAENZT)] + [(r["b"]["id"], MACHT_VERALTET) for r in gegen],
                    f"Regel {nr} gespeichert.  (Zeit dazu: „Das gilt bis …“ · prüfen: prüfe regeln)")
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _verschachtelt(self, a, b, huellen):
        """Überschneiden sich zwei Seiten? None = getrennt; sonst „gleich“ oder „X steckt in Y“ (Box in Box)."""
        if a is None or b is None:
            return None
        if a == b:
            return "gleich"
        if b in huellen(a):
            return f"{self.f.punkt_name(a)} steckt in {self.f.punkt_name(b)}"
        if a in huellen(b):
            return f"{self.f.punkt_name(b)} steckt in {self.f.punkt_name(a)}"
        return None

    def _ueberschneidungen(self, regeln, nur=None):
        """Grundregel 7: eine Regel gilt für alle Boxen darin - „nie“ und „nur mit ja“ auf sich überschneidenden
        Seiten widersprechen sich. Liefert [(regel_1, regel_2, wo_von, wo_nach)]."""
        ergebnis = []
        for i, r1 in enumerate(regeln):
            for r2 in regeln[i + 1:]:
                if r1["wort"] == r2["wort"] or (nur is not None and nur is not r1 and nur is not r2):
                    continue
                v = self._verschachtelt(r1["von"], r2["von"], self._huellen)
                n = self._verschachtelt(r1["nach"], r2["nach"], self._ziel_huellen) if v else None
                if v and n:
                    ergebnis.append((r1, r2, v, n))
        return ergebnis

    @staticmethod
    def _kreis_weg(kanten, start, ziel):
        """Weg von start nach ziel über kanten {knoten: [nachfolger]} - Liste der Knoten oder None."""
        vorher, offen = {start: None}, [start]
        while offen:
            k = offen.pop(0)
            if k == ziel:
                weg = []
                while k is not None:
                    weg.append(k)
                    k = vorher[k]
                return weg[::-1]
            for n in kanten.get(k, []):
                if n not in vorher:
                    vorher[n] = k
                    offen.append(n)
        return None

    def _vorrang_kanten(self, ohne=()):
        kanten, namen = {}, {}
        for a, z, r in self._vorrang_regeln():
            if r["id"] in ohne:
                continue
            kanten.setdefault(a.lower(), []).append(z.lower())
            namen[a.lower()], namen[z.lower()] = a, z
        return kanten, namen

    def _vorrang_kreis(self, a, z, ohne=()):
        """Entsteht mit „a vor z“ ein Kreis (z vor … vor a)? Liefert die Regeln des Weges oder None."""
        kanten, namen = self._vorrang_kanten(ohne)
        weg = self._kreis_weg(kanten, z.lower(), a.lower())
        if not weg or len(weg) < 2:
            return None
        return [f"{namen.get(x, x)} vor {namen.get(y, y)}" for x, y in zip(weg, weg[1:])]

    def _vorrang_kreise(self):
        kanten, namen = self._vorrang_kanten()
        kreise, gesehen = [], set()
        for a, ziele in kanten.items():
            for z in ziele:
                weg = self._kreis_weg(kanten, z, a)
                if weg and frozenset(weg) not in gesehen:
                    gesehen.add(frozenset(weg))
                    weg = weg + [weg[0]]
                    kreise.append([f"{namen.get(x, x)} vor {namen.get(y, y)}" for x, y in zip(weg, weg[1:])])
        return kreise

    def _gehoert_kreise(self):
        """Box in sich selbst? (A gehört zu B, B gehört zu A) - erkannt wird es überall (STOPP), gezeigt hier."""
        kanten = {}
        for b in self.s.beziehungen(typen=[GEHOERT_ZU]):
            kanten.setdefault(b["von"], []).append(b["nach"])
        kreise, gesehen = [], set()
        for a, ziele in kanten.items():
            for z in ziele:
                weg = self._kreis_weg(kanten, z, a)
                if weg and frozenset(weg) not in gesehen:
                    gesehen.add(frozenset(weg))
                    weg = weg + [weg[0]]
                    kreise.append([f"{self.f.punkt_name(x)} gehört zu {self.f.punkt_name(y)}"
                                   for x, y in zip(weg, weg[1:])])
        return kreise

    def _regel_funde(self):
        """Grundregel 4: was bei deinen Regeln nicht zusammenpasst - als Sätze (ich zeige, du entscheidest)."""
        funde = []
        for r1, r2, v, n in self._ueberschneidungen([r for r in self._regeln() if r["gilt"]]):
            wo = "; ".join(x for x in (v, n) if x and x != "gleich") or "gleiche Seiten"
            funde.append(f"Widerspruch: {self._regel_text(r1)} und {self._regel_text(r2)} ({wo}) – "
                         "beim Handeln gilt die strengere: nie.")
        for kreis in self._vorrang_kreise():
            funde.append("Kreis bei Vorrang: " + " · ".join(kreis) + " – dafür mache ich keinen Vorschlag.")
        for kreis in self._gehoert_kreise():
            funde.append("Kreis bei „gehört zu“: " + " · ".join(kreis) + " – ich erkenne ihn und höre dort auf (STOPP).")
        for r in self._regeln():
            if not r["gilt"]:
                funde.append(f"{self._regel_text(r)}: {r['grund']} – bleibt sichtbar.")
        return funde

    def _zeige_regeln(self, box=None):
        if box:
            name = re.sub(r"^(?:den|die|das|dem|der)\s+", "", box.strip().strip("„“\"'"), flags=re.I)
            treffer = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == name.lower()]
            if not treffer:
                return f"„{name}“ steht nicht im Speicher. ('zeige regeln' zeigt alle)"
            regeln = self._regeln_im_buendel(treffer[0]["id"])
            if not regeln:
                return (f"Zu „{treffer[0]['bezeichnung']}“ gehört noch keine Regel. Bündeln so:  "
                        f"Regel 1 gehört zu {treffer[0]['bezeichnung']}.")
            zeilen = [f"Regeln in „{treffer[0]['bezeichnung']}“ (zerlegt – vom Größten zum Kleinsten):"]
        else:
            regeln = self._regeln()
            if not regeln:
                return ("Noch keine Regeln. Festlegen so (U–B–U):  Regel: privat nur mit ja an Facebook.\n"
                        "Ohne Regel gilt: öffentlich → nur mit deinem „ja“; privat, Arbeit, kein Bereich → bleibt drin.")
            zeilen = ["Deine Regeln (gelesen über die Übergabestelle – in jeder Box gleich):"]
        zeilen += [f"  {self._regel_text(r)}   · {self._regel_info(r)}" for r in regeln]
        if not box:
            zeilen.append("Ohne passende Regel gilt: öffentlich → nur mit deinem „ja“; privat, Arbeit, kein Bereich "
                          "→ bleibt drin.")
            weg = [r for r in self._regeln(alle=True) if r["zustand"] in GILT_NICHT]
            if weg:
                zeilen.append(f"Zurückgenommen: {len(weg)} (sichtbar im Baum „Regeln“).")
            zeilen.append("Prüfen: prüfe regeln  ·  Probe: Darf Foto 1 an Facebook?  ·  Zeit: Das gilt bis 31.12.2026.")
        self.letzte_fakten, self.letzte_art = [r["kennung"] for r in regeln], "fakten"
        return "\n".join(zeilen)

    def _pruefe_regeln(self):
        """Grundregel 4: Kontrolle auch bei dir selbst - ich zeige, du entscheidest."""
        regeln, vorrang = self._regeln(), self._vorrang_regeln()
        funde = self._regel_funde()
        self._schritt("Prüfung", f"{len(regeln)} Regel(n), {len(vorrang)} Vorrangregel(n), „gehört zu“ auf Kreise")
        if not funde:
            return (f"Keine Widersprüche und keine Kreise gefunden ({len(regeln)} Regel(n), {len(vorrang)} "
                    "Vorrangregel(n) geprüft). Auch das ist eine Information (Grundregel 12).")
        return ("Regelprüfung – Kontrolle auch bei dir selbst (ich zeige, du entscheidest):\n"
                + "\n".join(f"  - {f}" for f in funde))

    def _regel_zuruecknehmen(self, nr):
        r = next((x for x in self._regeln(alle=True) if x["nr"] == nr), None)
        if r is None:
            return f"Eine Regel {nr} gibt es nicht. ('zeige regeln' zeigt alle)"
        if r["zustand"] in GILT_NICHT:
            return f"{self._regel_text(r)} gilt schon nicht mehr ({r['grund']})."
        zeilen = [f"Zurücknehmen: {self._regel_text(r)}",
                  "Sie bleibt sichtbar – wer, wann, was (Grundregel 11) –, gilt aber nicht mehr."]

        def speichern():
            self.s.veralten(r["b"])
            return [(r["b"]["id"], MACHT_VERALTET)], f"Regel {nr} gilt nicht mehr (sie bleibt sichtbar)."
        return self._bestaetigen("\n".join(zeilen), speichern, frage="Zurücknehmen?")

    def _regel_buendeln(self, nummern, box):
        """Vom Kleinsten zum Größten (Grundregel 5): Regeln zu einem Bündel zusammenfassen."""
        alle = {r["nr"]: r for r in self._regeln()}
        fehlt = [n for n in nummern if n not in alle]
        if fehlt:
            return f"Regel {fehlt[0]} gibt es nicht (oder sie gilt nicht mehr). ('zeige regeln' zeigt alle)"
        box = re.sub(r"\s+", " ", box).strip().strip("„“\"'")
        box = re.sub(r"^(?:den|die|das|dem|der)\s+", "", box, flags=re.I).strip()
        if not box:
            return "Wozu sollen die Regeln gehören? Zum Beispiel:  Regel 1 gehört zu Datenschutz."
        gleich = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == box.lower()
                  and e["typ"] != INHABER_TYP]
        if len(gleich) > 1:
            return self._mehrdeutig(box, gleich)
        ziel = gleich[0] if gleich else None
        regeln = [alle[n] for n in dict.fromkeys(nummern)]
        neu = [r for r in regeln if ziel is None or not any(
            b["nach"] == ziel["id"] for b in self.s.beziehungen(von=r["kennung"], typen=[GEHOERT_ZU]))]
        if not neu:
            return "Das steht schon im Speicher."
        name = ziel["bezeichnung"] if ziel else box
        zeilen = [f"[Regel {r['nr']}] --gehört zu--> [{name}]" for r in neu]
        if ziel is None:
            zeilen.append(f"Neu im Speicher: {name} (ein Bündel – „Was gehört zu {name}?“ zerlegt es wieder).")

        def speichern():
            self._ohne_bereichsfrage = True
            zid = ziel["id"] if ziel else self.s.neu(name, REGELBUENDEL_TYP, {}, BESTAETIGT, QUELLE_INHABER)
            return ([(self.s.neue_beziehung(r["kennung"], GEHOERT_ZU, zid, BESTAETIGT, QUELLE_INHABER), ERGAENZT)
                     for r in neu], "Gespeichert – gebündelt.")
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _regeln_im_buendel(self, eid):
        """Vom Größten zum Kleinsten: alle geltenden Regeln, die (beliebig tief) zu eid gehören."""
        boxen, offen = {eid}, [eid]
        while offen:
            k = offen.pop()
            for b in self.s.beziehungen(nach=k, typen=[GEHOERT_ZU]):
                if b["von"] not in boxen:
                    boxen.add(b["von"])
                    offen.append(b["von"])
        return [r for r in self._regeln() if r["kennung"] in boxen]

    def _eingang_uebersicht(self, neu):
        """[TE] ab 1.23: Schutz für den Eingang - erst die Übersicht je Datei."""
        zaehler = {}
        for d, nr, s in neu:
            zaehler[d] = zaehler.get(d, 0) + 1
        reihe = sorted(zaehler.items(), key=lambda x: (not x[0].lower().startswith("von"), x[1], x[0].lower()))
        zeilen = [f"Im Eingang liegen {len(neu)} neue Zeilen in {len(zaehler)} Datei(en) – zu viele, um sie alle "
                  "auf einmal in die Prüfliste zu legen – nimm eine Datei nach der anderen.",
                  "Zeilen ohne meine feste Satzform überspringe ich – das Sprachzentrum frage ich dafür nicht "
                  "(es bräuchte auf diesem PC bis zu einer Minute pro Zeile).",
                  "Nimm eine Datei:  prüfe eingang <Name>   (Vorschläge anderer KIs „von-…“ zuerst, dann die kleinen)"]
        zeilen += [f"  - {d[:-4]}  ({n} Zeile{'n' if n != 1 else ''})" for d, n in reihe[:25]]
        if len(reihe) > 25:
            zeilen.append(f"  … und {len(reihe) - 25} weitere Dateien (der Baum „Lernen“ zeigt alle)")
        zeilen.append(f"Der Eingang ist für kurze Vorschläge anderer KIs in meinen Satzformen (z. B. von-chatgpt.txt). "
                      f"Bücher und Notizen gehören in den Ordner '{ORDNER_TEXTE}' – dort lese ich vor, ohne zu speichern.")
        return "\n".join(zeilen)

    # ---------------------- Dateien: öffnen und Bereich (ab 1.23) ----------------------
    def datei_oeffnen(self, art, datei):
        """[TE] ab 1.23: ein Foto oder einen Text genau mit diesem Dateinamen öffnen."""
        ordner = self._bilder_ordner() if art == FOTO_TYP else self._texte_ordner()
        pfad = os.path.join(ordner, datei)
        if not os.path.exists(pfad):
            return f"„{datei}“ liegt nicht mehr im Ordner '{os.path.basename(ordner)}'."
        try:
            self._oeffnen(pfad)
        except Exception as fehler:
            return f"Die Datei konnte ich nicht öffnen ({fehler})."
        return f"„{text_anzeige(datei) if art == TEXT_TYP else datei}“ ist geöffnet."

    def datei_bereiche(self, art, datei):
        eid = self._datei_eintrag(art, datei)
        return self.bereiche_von(eid) if eid else []

    def datei_bereiche_setzen(self, art, datei, gewuenscht):
        """[TE] ab 1.23: Bereich einer Datei setzen - legt den Wegweiser an, wenn es noch keinen gibt."""
        eid = self._datei_eintrag(art, datei)
        if eid is None:
            if not gewuenscht:
                return "Nichts geändert (die Datei hat noch keinen Bereich)."
            try:
                eid = self._datei_eintrag(art, datei, anlegen=True)
            except Exception as fehler:
                self.s.verwerfen()
                return f"Bereich nicht geändert ({fehler})."
        return self.bereiche_setzen(eid, gewuenscht)

    # ---------------------- Bäume: Regeln, Bereiche, Fotos, Texte (ab 1.23) ----------------------
    def regeln_baum(self):
        """[TE] ab 1.23: Baum „Regeln“ - [(text, [(kind, aktion, [enkel])])]."""
        alle = self._regeln(alle=True)
        gelten = [r for r in alle if r["gilt"]]

        def knoten(r):
            enkel = [(self._regel_info(r), None)]
            enkel += [(f"gehört zu: {self.f.punkt_name(b['nach'])}", None)
                      for b in self.s.beziehungen(von=r["kennung"], typen=[GEHOERT_ZU])]
            return (self._regel_text(r), ("einfuegen", f"Regel {r['nr']} gilt nicht mehr."), enkel)
        buendel, ohne = {}, []
        for r in gelten:
            namen = [self.f.punkt_name(b["nach"]) for b in self.s.beziehungen(von=r["kennung"], typen=[GEHOERT_ZU])]
            for n in namen:
                buendel.setdefault(n, []).append(r)
            if not namen:
                ohne.append(r)
        regeln = [knoten(r) for r in ohne] + [(f"Bündel: {n} ({len(rs)})", ("senden", f"zeige regeln {n}"),
                                               [knoten(r) for r in rs]) for n, rs in sorted(buendel.items())]
        funde, vorrang, rechte = self._regel_funde(), self._vorrang_regeln(), []
        if self.module is not None:
            try:
                for von, ziele in (self.module.laden().get("weitergeben", {}) or {}).items():
                    for z in ziele:
                        rechte.append((f"{self._modul_fuer_recht(von)[1] or von} darf an "
                                       f"{self._modul_fuer_recht(z)[1] or z} weitergeben", None))
            except Exception:
                rechte = []
        weg = [(f"{self._regel_text(r)} – {r['grund']}", None, [(self._regel_info(r), None)])
               for r in alle if not r["gilt"]]
        return [
            (f"Deine Regeln ({len(gelten)}) – Doppelklick: zum Zurücknehmen ins Eingabefeld", regeln),
            ("Neu und Probe – Doppelklick setzt ins Eingabefeld", [
                ("Regel: … nur mit ja an …", ("einfuegen", "Regel: … nur mit ja an …")),
                ("Regel: … nie an …", ("einfuegen", "Regel: … nie an …")),
                ("Darf … an …?", ("einfuegen", "Darf … an …?")),
                ("Regel … gehört zu …", ("einfuegen", "Regel … gehört zu …")),
                ("prüfe regeln", ("senden", "prüfe regeln"))]),
            (f"Widersprüche und Kreise ({len(funde)}) – Doppelklick: prüfe regeln",
             [(f, ("senden", "prüfe regeln")) for f in funde]),
            (f"Vorrang ({len(vorrang)})", [(f"{a} vor {z}", None) for a, z, r in vorrang]),
            (f"Rechte der Module ({len(rechte)})", rechte),
            (f"Zurückgenommen / abgelaufen ({len(weg)})", weg),
            ("Grundsätze A – deine 12 Grundregeln (fest eingebaut)",
             [(f"{nr}. {t}", None) for nr, t in enumerate(GRUNDSAETZE_A, 1)]),
            ("Grundsätze M – Gesamtliste (fest eingebaut)",
             [(f"{nr}. {t}", None) for nr, t in enumerate(GRUNDSAETZE_M, 1)])]

    def bereiche_baum(self):
        """[TE] ab 1.23: Baum „Bereiche“ - was steckt in privat, Arbeit, öffentlich - und was in keinem
        (keine Information ist auch eine Information). Liefert [(titel, [(zeile, info)])]."""
        raus = {}
        for f in self._freigaben():
            raus.setdefault(f["eid"], []).append(f["ziel_name"])
        gruppen, ohne = {b: [] for b in BEREICHE}, []
        ziele = {r["nach"] for r in self._regeln(alle=True)} | {b["nach"] for b in self.s.beziehungen(
            typen=[FREIGEGEBEN], alle=True)}           # Empfänger wie Facebook sind Ziele, keine Inhalte
        for e in self.s.aktuelle(ohne=self.OHNE_BEREICH):
            bs = self.bereiche_von(e["id"])
            if not bs and (e["id"] in ziele or (e["typ"] == UNBESTIMMT and datum_lesen(e["bezeichnung"]))):
                continue                                # ... und ein Datum („bis 31.12.“) ist kein Inhalt
            datei = json.loads(e["inhalt"]).get("datei") if e["typ"] in (FOTO_TYP, TEXT_TYP) else None
            info = {"pid": e["id"], "name": self.f.name(e), "typ": e["typ"], "datei": datei,
                    "art": e["typ"] if datei else None}
            zusatz = f"  · im Ausgang: {', '.join(raus[e['id']])}" if e["id"] in raus else ""
            for b in bs:
                andere = [x for x in bs if x != b]
                gruppen[b].append((info["name"] + (f"  (auch: {', '.join(andere)})" if andere else "") + zusatz, info))
            if not bs:
                ohne.append((info["name"] + zusatz, info))
        texte = {json.loads(e["inhalt"]).get("datei") for e in self.s.aktuelle(nur=TEXT_TYP)}
        ohne += [(f"Text {f[:-4]}  (noch ohne Eintrag)", {"pid": None, "name": f"Text {f[:-4]}", "typ": TEXT_TYP,
                                                         "datei": f, "art": TEXT_TYP})
                 for f in self._vl().dateien() if f not in texte]
        fotos = {json.loads(e["inhalt"]).get("datei") for e in self.s.aktuelle(nur=FOTO_TYP)}
        ohne += [(f"Foto {f}  (noch ohne Beschreibung)", {"pid": None, "name": f"Foto {f}", "typ": FOTO_TYP,
                                                          "datei": f, "art": FOTO_TYP})
                 for f in self._bilddateien() if f not in fotos]
        regeln, zweige = self._regeln(), []
        for b in BEREICHE:
            be = [e["id"] for e in self.s.aktuelle(nur=BEREICH_TYP) if e["bezeichnung"] == b]
            rz = [(f"Regel: {self._regel_text(r)}", {"regel": r["nr"]}) for r in regeln if r["von"] in be]
            vorgabe = "darf raus, aber nur nach deinem „ja“" if b == "öffentlich" else "bleibt drin – raus nur mit Regel"
            zweige.append((f"{b} ({len(gruppen[b])}) – ohne Regel: {vorgabe}",
                           rz + sorted(gruppen[b], key=lambda z: z[0].lower())))
        zweige.append((f"ohne Bereich ({len(ohne)}) – gilt nicht als öffentlich",
                       sorted(ohne, key=lambda z: z[0].lower())))
        return zweige

    def fotos_baum(self):
        """[TE] ab 1.23: Baum „Fotos“."""
        raus = {}
        freigaben = self._freigaben()
        for f in freigaben:
            raus.setdefault(f["eid"], []).append(f)
        fotos, zeilen = self._fotos(), []
        for nr, (e, datei, zeigt) in enumerate(fotos, 1):
            bs = self.bereiche_von(e["id"])
            enkel = [(f"zeigt: {', '.join(zeigt)}" if zeigt else "zeigt: (nichts gesagt)", None),
                     (f"Bereich: {', '.join(bs) if bs else 'keiner – gilt nicht als öffentlich'}  (Doppelklick: ändern)",
                      ("bereich", (FOTO_TYP, datei)))]
            enkel += [(f"gehört zu: {self.f.punkt_name(b['nach'])}", None)
                      for b in self.s.beziehungen(von=e["id"], typen=[GEHOERT_ZU])]
            enkel += [(f"im Ausgang für {f['ziel_name']} seit {f['seit']}" + ("" if f["da"] else " (Kopie fehlt)"), None)
                      for f in raus.get(e["id"], [])]
            zeilen.append((f"{nr}) {datei}" + (f" – {', '.join(zeigt)}" if zeigt else ""), (FOTO_TYP, datei), enkel))
        bekannt = {d for e, d, z in fotos}
        ohne = [(f, (FOTO_TYP, f), [("Bereich: keiner  (Doppelklick: ändern)", ("bereich", (FOTO_TYP, f)))])
                for f in self._bilddateien() if f not in bekannt]
        im_ausgang = [(f"{f['name']} → {f['ziel_name']} · seit {f['seit']}", None) for f in freigaben
                      if (self.s.aktuell(f["eid"]) or {"typ": None})["typ"] == FOTO_TYP]
        return [(f"Fotos ({len(fotos)}) – Doppelklick öffnet", zeilen),
                (f"Ohne Beschreibung ({len(ohne)})", ohne),
                (f"Im Ausgang ({len(im_ausgang)})", im_ausgang)]

    def texte_baum(self):
        """[TE] ab 1.23: Baum „Texte“ (Ordner 'texte')."""
        vl, raus, zeilen = self._vl(), {}, []
        gelernt = self._lern_laden()["texte"]  # [TE] ab 1.24
        freigaben = self._freigaben()
        for f in freigaben:
            raus.setdefault(f["eid"], []).append(f)
        for nr, datei in enumerate(vl.dateien(), 1):     # [TE] ab 1.25: nummeriert wie „zeige texte“
            eid = self._datei_eintrag(TEXT_TYP, datei)
            bs = self.bereiche_von(eid) if eid else []
            enkel = [(f"Bereich: {', '.join(bs) if bs else 'keiner – gilt nicht als öffentlich'}  (Doppelklick: ändern)",
                      ("bereich", (TEXT_TYP, datei)))]
            if eid:
                enkel += [(f"gehört zu: {self.f.punkt_name(b['nach'])}", None)
                          for b in self.s.beziehungen(von=eid, typen=[GEHOERT_ZU])]
                enkel += [(f"im Ausgang für {f['ziel_name']} seit {f['seit']}" + ("" if f["da"] else " (Kopie fehlt)"),
                           None) for f in raus.get(eid, [])]
            enkel.append(self._lern_zeile(datei, gelernt))   # [TE] ab 1.24
            stelle = vl.lesezeichen(datei)
            if stelle:
                try:
                    anzahl = len(vl.zerlegen(vl.lesen(os.path.join(vl.ordner, datei))))
                except OSError:
                    anzahl = 0
                enkel.append(("zu Ende gelesen" if anzahl and stelle >= anzahl
                              else f"Lesezeichen: Stück {stelle + 1} von {anzahl}", ("senden", f"lies vor {datei[:-4]}")))
            zeilen.append((f"{nr}) {vl.anzeige(datei)}", (TEXT_TYP, datei), enkel))
        im_ausgang = [(f"{f['name']} → {f['ziel_name']} · seit {f['seit']}", None) for f in freigaben
                      if (self.s.aktuell(f["eid"]) or {"typ": None})["typ"] == TEXT_TYP]
        return [(f"Texte ({len(zeilen)}) – Doppelklick öffnet im Editor", zeilen),
                (f"Im Ausgang ({len(im_ausgang)})", im_ausgang)]

    # ---------------------- Lernen aus Texten (ab 1.24): Prüfliste und Erklär-Liste ----------------------
    LERN_FUELL = {"und", "oder", "aber", "dass", "weil", "wenn", "als", "ob", "denn", "doch", "dann", "danach",
                  "gestern", "heute", "morgen", "jetzt", "hier", "dort", "da", "so", "auch", "noch", "nur", "schon",
                  "sehr", "mal", "wieder", "immer", "nie", "nicht", "kein", "keine", "man", "wir", "ihr", "uns",
                  "es", "sie", "er", "du", "dich", "dir", "mich", "mir", "was", "wer", "wie", "wo", "wann", "warum",
                  "ist", "sind", "war", "waren", "hat", "haben", "wird", "werden", "kann", "muss", "soll", "will"}

    def _lern_laden(self):
        """[TE] ab 1.24: Prüfliste, Entscheidungen und Erklär-Liste - in luna-einstellungen.json, denn es sind
        Vorschläge, keine Tatsachen. Gespeichert im Speicher wird erst nach deinem „gut“."""
        daten = self._einstellungen()[0]()
        lernen = daten.get("lernen") if isinstance(daten, dict) else None
        lernen = lernen if isinstance(lernen, dict) else {}
        for schluessel, art in (("pruef", list), ("erledigt", dict), ("erklaer", list), ("erklaer_weg", list),
                                ("texte", dict)):
            if not isinstance(lernen.get(schluessel), art):
                lernen[schluessel] = art()
        for schluessel in ("pruef_nr", "erklaer_nr"):
            if not isinstance(lernen.get(schluessel), int):
                lernen[schluessel] = 1
        return lernen

    def _lern_sichern(self, lernen):
        if not lernen["pruef"]:
            lernen["pruef_nr"] = 1                 # leer -> die Nummern beginnen wieder bei 1
        if not lernen["erklaer"]:
            lernen["erklaer_nr"] = 1
        laden, speichern = self._einstellungen()
        daten = laden()                         # [TE] frisch laden: nur „lernen“ ersetzen, alles andere bleibt
        daten = daten if isinstance(daten, dict) else {}
        daten["lernen"] = lernen
        speichern(daten)

    def pruef_anzahl(self):
        try:
            return len(self._lern_laden()["pruef"])
        except Exception:
            return 0

    def pruefliste(self):
        return [dict(p) for p in self._lern_laden()["pruef"]]

    @staticmethod
    def _lern_text(p):
        return p.get("text") or p["satz"]

    @staticmethod
    def _lern_schluessel(datei, satz):
        return hashlib.sha1(f"lernen|{datei}|{satz}".encode("utf-8")).hexdigest()[:16]

    @staticmethod
    def _nr_text(nummern):
        """[1, 2, 3, 5] -> "1–3, 5" """
        n, teile, i = sorted(set(nummern)), [], 0
        while i < len(n):
            j = i
            while j + 1 < len(n) and n[j + 1] == n[j] + 1:
                j += 1
            teile.append(str(n[i]) if i == j else f"{n[i]}, {n[j]}" if j == i + 1 else f"{n[i]}–{n[j]}")
            i = j + 1
        return ", ".join(teile)

    def _satzformen_geladen(self):
        """[TE] ab 1.24: deine gelernten Satzformen einmal laden (neueste zuerst) - für einen ganzen Text."""
        formen = []
        for e in reversed(self.s.aktuelle(nur=SATZFORM_TYP)):
            try:
                sf = json.loads(e["inhalt"])
                formen.append((e["bezeichnung"], re.compile(sf["muster"], re.I), sf))
            except (re.error, KeyError, TypeError, ValueError):
                continue
        return formen

    @staticmethod
    def _gross(text):
        """„hagen“ -> „Hagen“, „walther von der vogelweide“ -> „Walther von der Vogelweide“ (diktierte Texte)."""
        return " ".join(w if i > 0 and w.lower() in NAMENSTEILCHEN else w[:1].upper() + w[1:]
                        for i, w in enumerate(text.split()))

    @staticmethod
    def _klein_geschrieben(zeilen):
        """[TE] ab 1.24: diktierter Text? (Spracheingabe schreibt fast alles klein - nur bekannte Namen groß)"""
        probe = [w for zeile in zeilen[:2000] for w in re.findall(r"[^\W\d_]{4,}", zeile)[1:]]
        return len(probe) >= 8 and sum(1 for w in probe if w[:1].isupper()) < 0.1 * len(probe)

    def _text_absicht(self, satz, formen, klein=False):
        """[TE] ab 1.24: Was würde ich aus einem Satz eines Textes speichern? Nur Aussagen in fester oder
        gelernter Satzform - ohne Sprachzentrum, ohne Rückfrage, ohne etwas zu verändern. klein = diktierter
        Text: Bezugspunkt und Werte bekommen große Anfangsbuchstaben (Namen und Hauptwörter).
        Liefert (k, "aussage") · (None, "anderes") für Fragen, Befehle, Namen · (None, "unklar")."""
        a = self.v.verstehe(satz)
        if a is not None and a.get("art") != "aussage":
            return None, "anderes"              # Fragen, Befehle, „Ich heiße …“: aus einem Text nie
        if a is None:
            kern = self.v.ohne_gruss(satz)[2].strip()
            if not kern or self.v.ist_frage(kern):
                return None, "anderes"
            for name, muster, sf in formen:
                m = muster.fullmatch(kern)
                if not m:
                    continue
                g = m.groupdict()
                wort = (g.get("wort") or sf.get("wort_fest") or "").strip()
                wert = (g.get("wert") or "").strip()
                if not wort or not wert:
                    continue
                k = Verstehen._ohne_pronomen(Verstehen.aussage(g.get("von") or sf.get("von_fest") or "ich", wort,
                                                               [wert]))
                if k is not None:
                    a = dict(k, satzform=name)
                    break
        if a is not None and klein:
            von = a["von"] if a["von"].lower() in ICH_WOERTER else self._gross(a["von"])
            b = Verstehen.aussage(von, a["wort"], [self._gross(w) for w in a["werte"]], mein=a.get("mein"),
                                  artikel=a.get("artikel"))
            a = dict(a, von=b["von"], werte=b["werte"])
            a.pop("von_ref", None)
            if b.get("von_ref"):
                a["von_ref"] = b["von_ref"]
        if a is None or not self._lern_plausibel(a):
            return None, "unklar"
        return dict(a), "aussage"

    def _lern_plausibel(self, a):
        """[TE] ab 1.24: Aus einem Text nur kurze, klare Aussagen: Bezugspunkt und Wert höchstens 4 Wörter,
        groß geschrieben (Namen, Hauptwörter), ohne Bindewörter. Die festen Formen sind für deine eigenen
        Sätze gebaut - in langen Textsätzen würden sie sonst Unsinn herauslesen."""
        def klar(text, ich=False):
            t = re.sub(rf"^(?:{ARTIKEL}|{EIN})\s+", "", text.strip(), flags=re.I)
            ws = t.split()
            if not ws or len(ws) > LERN_WORTE_MAX or re.search(r"[,;:()\"„“”]", t):
                return False
            if ich and t.lower() in ICH_WOERTER:
                return True
            for i, w in enumerate(ws):
                wl = w.lower()
                if i > 0 and wl in NAMENSTEILCHEN and wl != "und":
                    continue                    # „Walther von der Vogelweide“
                if wl in self.LERN_FUELL or re.fullmatch(PRAEP, wl) or not (w[:1].isupper() or w[:1].isdigit()):
                    return False
            return True
        if a.get("art") != "aussage" or not a.get("werte") or not a.get("wort"):
            return False
        return (bool(a.get("von_ref")) or klar(a["von"], ich=True)) and all(klar(w) for w in a["werte"])

    def _lern_stand(self, k):
        """[TE] ab 1.24: Steht das schon im Speicher? -> ("bekannt" | "neu", [bisherige andere Werte]). Nur lesen."""
        von_e = None
        if k["von"].lower() in ICH_WOERTER:
            von_e = self.s.inhaber()
        elif k.get("von_ref"):
            ref = k["von_ref"]
            treffer = [e for e, b in self.a.folge(self.s.inhaber()["id"], ref["wort"])]
            if ref.get("name"):
                treffer = [e for e in treffer if e["bezeichnung"].lower() == ref["name"].lower()]
            von_e = treffer[0] if len(treffer) == 1 else None
        else:
            treffer = self.a.finde(k["von"])
            von_e = treffer[0] if len(treffer) == 1 else None
        if von_e is None:
            return "neu", []
        werte = {w.lower() for w in k["werte"]}
        vorhanden = self.a.folge(von_e["id"], self.a.kanonisch(k["wort"]))
        if werte <= {e["bezeichnung"].lower() for e, b in vorhanden}:
            return "bekannt", []
        if k["wort"] in EINGEBAUT:
            return "neu", []
        return "neu", sorted({e["bezeichnung"] for e, b in vorhanden if e["bezeichnung"].lower() not in werte})

    def _lern_anzeige(self, k):
        """[TE] ab 1.24: was ich nach deinem „gut“ speichern würde - so, wie es danach im Speicher steht."""
        if k["von"].lower() in ICH_WOERTER:
            von = self.f.name(self.s.inhaber())
        elif k.get("von_ref"):
            ref = k["von_ref"]
            von = (("deiner " if ref["mein"] in ("meine", "meiner") else "deinem ") + self.f.wort(ref["wort"])
                   + (f" {ref['name']}" if ref.get("name") else ""))
        else:
            von = re.sub(r"^(?:der|die|das|den|dem)\s+(?=\S)", "", k["von"].strip(), flags=re.I)
        text = self.f.satz_aus(von, self.a.kanonisch(k["wort"]), ", ".join(k["werte"]), k.get("artikel"))
        return text + (" (als Vermutung)" if k.get("vermutet") else "")

    def _lern_inhalt(self, k):
        von = ("ich" if k["von"].lower() in ICH_WOERTER
               else f"{k['von_ref']['mein']} {k['von_ref']['wort']}" if k.get("von_ref") else k["von"])
        return "|".join([von.lower(), self.a.kanonisch(k["wort"]), *sorted(w.lower() for w in k["werte"])])

    def _lern_scan(self, datei, lernen, formen):
        """[TE] ab 1.24: einen Text lesen (nur lesen, nichts speichern): Aussagen in die Prüfliste,
        Unverstandenes (die besten je Text) in die Erklär-Liste. Liefert die Zählung."""
        vl = self._vl()
        zeilen = vl.lesen(os.path.join(vl.ordner, datei)).replace("\r\n", "\n").split("\n")
        offen = {p["key"] for p in lernen["pruef"]}
        inhalte = {p.get("inhalt") for p in lernen["pruef"]}
        weg = set(lernen["erklaer_weg"])
        klein = self._klein_geschrieben(zeilen)
        z = {"saetze": 0, "neu": [], "bekannt": 0, "entschieden": 0, "offen": 0, "anderes": 0, "unklar": 0,
             "gekuerzt": len(zeilen) > LERN_GRENZE_ZEILEN, "verstanden": 0, "klein": klein}
        kandidaten = {}
        for absatz, anfaenge in self._lern_absaetze(zeilen[:LERN_GRENZE_ZEILEN], verbinden=not klein):
            try:                                # [TE] ab 1.26: umbrochene Zeilen = ein Satz; in die Erklär-Liste
                roh, ganz_von, zeile_von, pos = [], [], [], 0      # kommt der GANZE Satz, kein Bruchstück
                for ganz in self._ganze_saetze(absatz):
                    i = absatz.find(ganz, pos)
                    pos = i + len(ganz) if i >= 0 else pos
                    teile = self.v.saetze(ganz)
                    roh += teile
                    ganz_von += [ganz] * len(teile)
                    zeile_von += [self._zeile_bei(anfaenge, max(i, 0))] * len(teile)
                saetze = self._fuerwoerter(roh)     # „sie wohnt …“ -> „meine schwester wohnt …“ (nur zum Verstehen)
            except Exception:
                continue
            verstanden_ganz, unklar_ganz = set(), {}
            for original, satz, ganz, nr in zip(roh, saetze, ganz_von, zeile_von):
                satz, ganz = re.sub(r"\s+", " ", satz).strip(), re.sub(r"\s+", " ", ganz).strip()
                original = ganz                 # angezeigt wird der ganze Satz (mit „sie“ und allem)
                if not satz.strip(" .!?"):
                    continue
                z["saetze"] += 1
                key = self._lern_schluessel(datei, satz)
                if key in lernen["erledigt"]:
                    z["entschieden"] += 1
                    verstanden_ganz.add(ganz)
                    continue
                if key in offen:
                    z["offen"] += 1
                    verstanden_ganz.add(ganz)
                    continue
                k, art = (self._text_absicht(satz, formen, klein) if len(satz.split()) <= LERN_SATZ_MAX
                          else (None, "unklar"))
                if art == "anderes":
                    z["anderes"] += 1
                    continue
                if k is None:
                    z["unklar"] += 1
                    unklar_ganz.setdefault(ganz, nr)
                    continue
                verstanden_ganz.add(ganz)
                stand, bisher = self._lern_stand(k)
                inhalt = self._lern_inhalt(k)
                if stand == "bekannt" or inhalt in inhalte:
                    z["bekannt"] += 1
                    continue
                inhalte.add(inhalt)
                offen.add(key)
                p = {"nr": lernen["pruef_nr"], "key": key, "datei": datei, "zeile": nr, "satz": satz,
                     "text": original, "anzeige": self._lern_anzeige(k), "inhalt": inhalt, "seit": jetzt()}
                if bisher:
                    p["bisher"] = bisher[:3]
                if k.get("satzform"):
                    p["satzform"] = k["satzform"]
                if k["von"].lower() in ICH_WOERTER or k.get("von_ref"):
                    p["ich"] = True
                if klein:
                    p["klein"] = True
                lernen["pruef"].append(p)
                lernen["pruef_nr"] += 1
                z["neu"].append(p["nr"])
            for ganz, nr in unklar_ganz.items():   # [TE] ab 1.26: nur Sätze, von denen ich gar nichts verstehe
                gkey = self._lern_schluessel(datei, ganz)
                if ganz not in verstanden_ganz and gkey not in weg:
                    kandidaten.setdefault(gkey, (nr, ganz, ganz))
        z["verstanden"] = self._erklaer_auffrischen(datei, lernen, kandidaten, klein)
        lernen["texte"][datei] = {"zuletzt": jetzt(), "saetze": z["saetze"]}
        return z

    def _erklaer_auffrischen(self, datei, lernen, kandidaten, klein=False):
        """[TE] ab 1.24: Erklär-Liste dieses Textes - was ich jetzt verstehe, fällt heraus; freie Plätze bekommen
        die besten unverstandenen Sätze (kurz, mit bekannten Namen oder einem Tatsachen-Verb).
        Liefert, wie viele herausgefallen sind (jetzt verstanden oder nicht mehr im Text)."""
        bleiben, raus = [], 0
        for e in lernen["erklaer"]:
            if e["datei"] != datei:
                bleiben.append(e)
            elif e["key"] in kandidaten:
                bleiben.append(e)
                kandidaten.pop(e["key"])
            else:
                raus += 1
        lernen["erklaer"] = bleiben
        frei = min(ERKLAER_JE_TEXT - sum(1 for e in bleiben if e["datei"] == datei), ERKLAER_MAX - len(bleiben))
        if frei > 0 and kandidaten:
            namen = {w for e in self.s.aktuelle(ohne=self.NICHT_IM_NETZ) for w in woerter(e["bezeichnung"])
                     if len(w) > 2}

            def punkte(satz):
                ws = re.findall(r"\w+", satz)
                if not 3 <= len(ws) <= 12 or not (klein or any(w[:1].isupper() for w in ws[1:])):
                    return None
                return sum(3 for w in ws if w.lower() in namen) + (2 if FAKT_VERB.search(satz) else 0) - len(ws) / 10
            gewertet = [(punkte(original), nr, key, satz, original) for key, (nr, satz, original) in kandidaten.items()]
            gewertet = sorted((g for g in gewertet if g[0] is not None), key=lambda g: (-g[0], g[1]))[:frei]
            for p, nr, key, satz, original in sorted(gewertet, key=lambda g: g[1]):
                lernen["erklaer"].append({"nr": lernen["erklaer_nr"], "key": key, "datei": datei, "zeile": nr,
                                          "satz": satz, "text": original, "seit": jetzt()})
                lernen["erklaer_nr"] += 1
        return raus

    def _lerne_aus(self, teil, titel):
        """[TE] ab 1.24: „lerne aus Brief“ - den Text lesen und die Prüfliste füllen. Gespeichert wird hier nichts."""
        vl = self._vl()
        self._texte_ordner()
        titel = (titel or "").strip().strip("„“\"'")
        treffer = vl.finde(titel) if titel else []
        vorschlag = self._text_aehnlich(titel) if not treffer and (titel or '').strip() else None   # [TE] 1.25
        if vorschlag:                           # genau nichts - ähnlich klingende zur Auswahl
            return vorschlag
        if not treffer:
            return (f"„{titel}“ finde ich im Ordner '{ORDNER_TEXTE}' nicht. ('zeige texte' zeigt alle)" if titel
                    else "Aus welchem Text? Sag z. B.: lerne aus Brief  ('zeige texte' zeigt alle)")
        if len(treffer) > 1:
            return self._textwahl(titel, treffer)      # [TE] ab 1.25: nummeriert zur Auswahl
        datei = treffer[0]
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "aus einem Text lernen (feste Satzform) – feste und gelernte Satzformen, "
                                     "ohne Sprachzentrum")
        lernen = self._lern_laden()
        try:
            z = self._lern_scan(datei, lernen, self._satzformen_geladen())
        except OSError as fehler:
            return f"„{datei[:-4]}“ kann ich nicht lesen ({fehler})."
        self._lern_sichern(lernen)
        self.letzte_fakten, self.letzte_art = [], "lernen"
        gekuerzt = f" (nur die ersten {LERN_GRENZE_ZEILEN} Zeilen)" if z["gekuerzt"] else ""
        self._schritt("Gelesen", f"{datei}: {z['saetze']} Sätze{gekuerzt}")
        self._schritt("Geprüft", f"{len(z['neu'])} neu · {z['bekannt']} schon bekannt · {z['entschieden']} schon "
                                 f"entschieden · {z['unklar']} nicht verstanden · {z['anderes']} Fragen, Befehle u. Ä. "
                                 "übersprungen" + (" · diktiert (klein geschrieben)" if z["klein"] else ""))
        self._schritt("Vorlage", "Prüfliste – gespeichert wird erst nach deinem „gut“")
        teile = [f"neu: {len(z['neu'])}"] + [f"{text}: {z[s]}" for s, text in (
            ("bekannt", "schon bekannt"), ("entschieden", "schon entschieden"), ("offen", "schon in der Prüfliste"),
            ("unklar", "nicht verstanden"), ("anderes", "Fragen, Befehle u. Ä. übersprungen")) if z[s]]
        zeilen = [f"„{vl.anzeige(datei)}“ gelesen: {z['saetze']} Sätze{gekuerzt}.", "  " + " · ".join(teile)]
        if z["klein"]:
            zeilen.append("  (fast alles klein geschrieben, wohl diktiert – Namen und Hauptwörter schreibe ich groß)")
        im_erklaeren = sum(1 for e in lernen["erklaer"] if e["datei"] == datei)
        if im_erklaeren:
            zeilen.append((f"  {im_erklaeren} Sätze, die ich nicht verstehe, stehen" if im_erklaeren > 1 else
                           "  1 Satz, den ich nicht verstehe, steht") + " in der Erklär-Liste (zeige erklärliste).")
        if z["unklar"] and len(lernen["erklaer"]) >= ERKLAER_MAX:
            zeilen.append(f"  Die Erklär-Liste ist voll ({ERKLAER_MAX} Sätze) – neue nehme ich erst auf, wenn du "
                          "welche erklärst oder weglässt.")
        if z["neu"]:
            zeilen.append(self._pruef_text(lernen, nur=set(z["neu"])))
        elif lernen["pruef"]:
            zeilen.append(f"Nichts Neues zum Speichern. In der Prüfliste sind noch {len(lernen['pruef'])} offen "
                          "(zeige prüfliste).")
        else:
            zeilen.append("Nichts Neues zum Speichern.")
        return "\n".join(zeilen)

    def _pruef_text(self, lernen, nur=None):
        liste = [p for p in lernen["pruef"] if nur is None or p["nr"] in nur]
        if not liste:
            return "Die Prüfliste ist leer. Füllen mit: lerne aus <Titel>  ('zeige texte' zeigt deine Texte)"
        zeilen = ["Prüfliste – was ich speichern würde:" if nur is not None else f"Prüfliste – {len(liste)} offen:"]
        for p in liste[:LERN_ANZEIGE]:
            zeilen.append(f"  {p['nr']}) {p['anzeige']}" + (f"   (bisher: {', '.join(p['bisher'])})"
                                                            if p.get("bisher") else ""))
            zeilen.append(f"       Vorschlag von {p.get('ki') or self._ki_name(p['datei'])} – "   # [TE] ab 1.28
                          f"{text_anzeige(p['datei'])}, Zeile {p['zeile']}" if p.get("eingang") else
                          f"       Vorschlag von {KI_NAME} – warum: {p.get('warum', '')}" if p.get("knoten") else   # 1.29
                          f"       „{self._lern_text(p)}“ – {text_anzeige(p['datei'])}, Zeile {p['zeile']}")
        if len(liste) > LERN_ANZEIGE:
            zeilen.append(f"  … und {len(liste) - LERN_ANZEIGE} weitere (Knopf „Prüfliste“ zeigt alle)")
        if nur is not None and len(lernen["pruef"]) > len(liste):
            zeilen.append(f"(Insgesamt offen: {len(lernen['pruef'])} – zeige prüfliste)")
        if any(p.get("ich") for p in liste):
            zeilen.append("(„ich“ und „mein“ im Text lese ich als dich – passt das nicht: nicht gut.)")
        zeilen.append("Sag je Nummer gut oder nicht gut, z. B.: 1 gut, 2 gut, 3 nicht gut  ·  1 bis 5 gut  ·  alle gut\n"
                      "Oder „einzeln“: ich frage einen nach dem anderen – du sagst nur „das ist gut“ oder „nicht gut“.")
        return "\n".join(zeilen)

    def _zeige_pruefliste(self):
        return self._pruef_text(self._lern_laden())

    def _pruef_entscheiden(self, teil, e):
        """[TE] ab 1.24: „1 gut, 2 gut, 3 nicht gut“ - nicht gut wird gemerkt, gut wird nacheinander gespeichert.
        „alle …“ frage ich vorher noch einmal (ein Hörfehler soll nicht alles auf einmal entscheiden)."""
        lernen = self._lern_laden()
        offen = {p["nr"]: p for p in lernen["pruef"]}
        if not offen:
            return "In der Prüfliste ist gerade nichts offen. Füllen mit: lerne aus <Titel>"
        gut, nicht = set(e["gut"]), set(e["nicht"])
        if e["alle"]:
            rest = set(offen) - set(e["ausser"]) - gut - nicht
            (gut if e["alle"] == "gut" else nicht).update(rest)
        beides = gut & nicht
        unbekannt = sorted((gut | nicht) - set(offen))
        gut, nicht = (gut - beides) & set(offen), (nicht - beides) & set(offen)
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Prüfliste – deine Entscheidung (feste Satzform)")
        zeilen = []
        if unbekannt:
            zeilen.append(f"Nicht in der Prüfliste: {self._nr_text(unbekannt)}  (zeige prüfliste)")
        if beides:
            zeilen.append(f"{self._nr_text(beides)}: gut und nicht gut zugleich? Das lasse ich offen.")
        if not gut and not nicht:
            return "\n".join(zeilen) or "Dazu gibt es in der Prüfliste nichts zu entscheiden."
        if e["alle"]:
            vorlage = zeilen + ([f"Gut ({len(gut)}): {self._nr_text(gut)}"] if gut else []) \
                + ([f"Nicht gut ({len(nicht)}): {self._nr_text(nicht)}"] if nicht else [])
            return self._bestaetigen("\n".join(vorlage), lambda: ([], self._pruef_umsetzen(gut, nicht)),
                                     frage="So übernehmen?")
        return "\n".join(zeilen + [self._pruef_umsetzen(gut, nicht)])

    def _pruef_umsetzen(self, gut, nicht):
        """[TE] ab 1.24: nicht gut -> merken (kommt nicht wieder); gut -> nacheinander wie dein eigener Satz
        (Rückfragen wie sonst, aber ohne zweites „ja“), am Ende einmal die Bereichsfrage für alles Neue."""
        lernen = self._lern_laden()
        offen = {p["nr"]: p for p in lernen["pruef"]}
        gut, nicht = sorted(n for n in gut if n in offen), sorted(n for n in nicht if n in offen)
        zeilen = []
        if nicht:
            for nr in nicht:
                p = offen[nr]
                lernen["erledigt"][p["key"]] = {"z": "nicht gut", "t": jetzt(), "datei": p["datei"], "satz": p["satz"]}
            lernen["pruef"] = [p for p in lernen["pruef"] if p["nr"] not in nicht]
            self._lern_sichern(lernen)
            self._nicht_gut_merken([offen[nr] for nr in nicht])   # [TE] ab 1.28: abhaken + zum Zurücknehmen
            self._schritt("Bewertung", f"du: nicht gut – {self._nr_text(nicht)} (gemerkt, kommt nicht wieder)")
            zeilen.append(f"Nicht gut: {self._nr_text(nicht)} – gemerkt, das schlage ich nicht wieder vor.")
        if gut:
            self._schritt("Bewertung", f"du: gut – {self._nr_text(gut)} (wird nacheinander gespeichert)")
            bis = self.s.db.execute("SELECT COALESCE(MAX(rowid), 0) FROM eintrag").fetchone()[0]
            self._pruef_bilanz = {"liste": gut}
            self.schlange[:0] = [("pruef", offen[nr]["key"]) for nr in gut] + [("pruef_ende", {"bis": bis})]
            self.mehrere = True
            zeilen.append(f"Gut: {self._nr_text(gut)} – ich speichere jetzt nacheinander.")
        return "\n".join(zeilen)

    def _im_pruef_lauf(self):
        return any(isinstance(s, tuple) and s and s[0] in ("pruef_ende", "pruef_weiter") for s in self.schlange)

    def _pruef_satz(self, key):
        """[TE] ab 1.24: ein Vorschlag, den du gut fandest - wie dein eigener Satz, nur ohne zweites „ja“."""
        p = next((x for x in self._lern_laden()["pruef"] if x["key"] == key), None)
        if p is None:
            return ""                           # inzwischen entschieden
        self._lauf_setzen(p)                    # [TE] ab 1.28: „Satz x von y“ im Tresen
        if p.get("knoten"):                     # [TE] ab 1.29 (B2): Vorschlag „… gehört zu <Knotenpunkt>“
            return self._knoten_gut(p, key)
        if p.get("eingang"):                    # [TE] ab 1.28: Vorschlag aus dem Eingang
            return self._eingang_gut(p)
        if self._pruef_bilanz is not None:
            self._pruef_bilanz["andere"] = True
        self._neuer_vorgang(p["satz"])
        self._schritt("Quelle", f"Text „{text_anzeige(p['datei'])}“, Zeile {p['zeile']} – von dir in der Prüfliste gut genannt")
        k, art = self._text_absicht(p["satz"], self._satzformen_geladen(), p.get("klein", False))
        if k is None:
            return f"Nr. {p['nr']}: Den Satz verstehe ich so nicht mehr (Satzform vergessen?) – bleibt offen."
        k["pruefliste"] = key
        self.beleg_text = [f"{p['satz']}  (aus Text „{p['datei'][:-4]}“, Zeile {p['zeile']} – Prüfliste: gut)"]
        self._schritt("Vorgangsart", "Aussage aus einem Text (Prüfliste)")
        antwort = self._weiter(k)
        if isinstance(antwort, tuple) or not antwort or antwort.startswith("✓"):
            return antwort
        return f"Nr. {p['nr']}) {antwort}"

    def _pruef_speichern(self, k, zeilen):
        """[TE] ab 1.24: aus der Prüfliste - dein „gut“ ist die Freigabe, kein zweites „ja“."""
        self._schritt("Bewertung", "du: gut (Prüfliste) – ohne zweite Rückfrage")
        self._entscheidung_p = next((dict(x) for x in self._lern_laden()["pruef"]   # [TE] ab 1.28: zum
                                     if x["key"] == k["pruefliste"]), None)     # Zurücknehmen merken
        ok, meldung = self._ausfuehren(lambda: self._schreiben(k), k.get("quelle", QUELLE_INHABER))
        if not ok:
            return meldung
        p = self._pruef_erledigen(k["pruefliste"], "gut")
        zeilen = [z for z in zeilen if not z.startswith(("Erkannt über", "So habe ich"))]
        extra = meldung.split("\n")[1:]
        return (f"✓ {'Nr. ' + str(p['nr']) + ' ' if p else ''}gespeichert: {zeilen[0] if zeilen else ''}"
                + (f"  ({' · '.join(zeilen[1:])})" if len(zeilen) > 1 else "")
                + ("\n" + "\n".join(extra) if extra else ""))

    def _pruef_erledigen(self, key, zustand):
        lernen = self._lern_laden()
        p = next((x for x in lernen["pruef"] if x["key"] == key), None)
        if p is None:
            return None
        lernen["pruef"] = [x for x in lernen["pruef"] if x["key"] != key]
        lernen["erledigt"][key] = {"z": zustand, "t": jetzt(), "datei": p["datei"], "satz": p["satz"]}
        self._lern_sichern(lernen)
        if zustand == "nicht gut":              # [TE] ab 1.28: abhaken erst nach deiner Entscheidung
            self._nicht_gut_merken([p])
        elif p.get("eingang"):
            self._eingang_abhaken([key])
        bilanz = getattr(self, "_pruef_bilanz", None)
        if bilanz is not None:
            bilanz.setdefault(zustand, []).append(p["nr"])
        return p

    def _pruef_ende(self, info):
        """[TE] ab 1.24: Ende eines Prüflisten-Laufs - Bilanz und einmal die Bereichsfrage für alles Neue."""
        lernen = self._lern_laden()
        bilanz, self._pruef_bilanz = getattr(self, "_pruef_bilanz", None) or {}, None
        fertig = bilanz.get("gut", []) + bilanz.get("bekannt", [])
        teile = ([f"gespeichert: {self._nr_text(bilanz['gut'])}"] if bilanz.get("gut") else []) \
            + ([f"stand schon im Speicher: {self._nr_text(bilanz['bekannt'])}"] if bilanz.get("bekannt") else []) \
            + ([f"nicht gut: {self._nr_text(bilanz['nicht gut'])}"] if bilanz.get("nicht gut") else []) \
            + ([f"noch offen: {self._nr_text([n for n in bilanz.get('liste', []) if n not in fertig])}"]
               if any(n not in fertig for n in bilanz.get("liste", [])) else [])
        zeilen = ["Prüfliste: " + (" · ".join(teile) if teile else "fertig")
                  + (f" – insgesamt noch {len(lernen['pruef'])} offen (zeige prüfliste)" if lernen["pruef"]
                     else " – alles entschieden.")]
        neu = [i for i in self._neue_bezugspunkte(info.get("bis", 0)) if self.s.aktuell(i) and not self.bereiche_von(i)]
        geerbt = [i for i in neu if self.bereich_wirksam(i)]   # [TE] ab 1.29 (B3): ohne Frage vom Knotenpunkt
        if geerbt:
            neu = [i for i in neu if i not in set(geerbt)]
            zeilen += self._geerbt_zeile(geerbt)
        zeilen += self._bereich_nach_lauf(neu, bilanz)   # [TE] ab 1.28 (A6): einmal pro Eingang-Datei
        return "\n".join(zeilen)

    # ---- Prüfliste einzeln durchgehen (ab 1.24): du sagst nur „das ist gut“, „nicht gut“, „später“, „stopp“ ----
    PRUEF_W_GUT = {"gut", "ja", "jo", "jawohl", "genau", "passt", "richtig", "stimmt", "ok", "okay", "korrekt", "klar",
                   "speichern", "übernehmen", "uebernehmen", "sehr gut", "ja gut", "ja genau", "ja passt", "ja richtig",
                   "ja stimmt", "gut so", "passt so", "auch gut"}
    PRUEF_W_NICHT = {"nicht gut", "nicht so gut", "nichtgut", "nein", "nee", "ne", "falsch", "schlecht", "stimmt nicht",
                     "passt nicht", "nicht richtig", "nicht", "weg", "verwerfen", "streichen", "quatsch", "unsinn",
                     "nein nicht gut", "auch nicht gut", "auch nicht",
                     "nicht speichern"}                      # [TE] ab 1.28: Klartext-Knopf
    PRUEF_W_SPAETER = {"später", "spaeter", "überspringen", "ueberspringen", "weiter", "weiß nicht", "weiss nicht",
                       "keine ahnung", "offen", "offen lassen", "nächster", "naechster", "nächste", "naechste", "egal",
                       "vielleicht", "später entscheiden", "spaeter entscheiden"}
    PRUEF_W_ENDE = {"fertig", "ende", "genug", "aufhören", "aufhoeren", "pause", "schluss", "beenden", "das wars",
                    "das war's", "das reicht", "später weiter", "spaeter weiter", "stopp", "stop", "abbrechen"}

    def _pruef_urteil(self, antwort):
        """[TE] ab 1.24: deine Antwort beim Durchgehen -> "gut" | "nicht" | "spaeter" | "ende" | None.
        „das ist gut“, „finde ich gut“, „ist nicht gut“ … - so, wie du es sagst."""
        a = re.sub(r"\s+", " ", re.sub(r"[.,;:!]+", " ", (antwort or "").lower())).strip()
        a = re.sub(r"^(?:ja|nein|also|hm+|äh+m?|naja)\s+(?=(?:das|der|die|es|dieser|diese|dieses|ist|find)\b)", "", a)
        a = re.sub(r"^(?:(?:das|der|die|es|dieser|diese|dieses)\s+)?(?:ist|wäre|waere|finde?\s+ich)\s+(?=\S)", "", a)
        a = re.sub(r"\s+(?:bitte|danke)$", "", a)
        for urteil, woerter in (("ende", self.PRUEF_W_ENDE), ("nicht", self.PRUEF_W_NICHT),
                                ("gut", self.PRUEF_W_GUT), ("spaeter", self.PRUEF_W_SPAETER)):
            if a in woerter:
                return urteil
        return None

    def _pruef_einzeln_start(self, teil):
        lernen = self._lern_laden()
        if not lernen["pruef"]:
            return "Die Prüfliste ist leer. Füllen mit: lerne aus <Titel>  ('zeige texte' zeigt deine Texte)"
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Prüfliste einzeln durchgehen (feste Satzform)")
        bis = self.s.db.execute("SELECT COALESCE(MAX(rowid), 0) FROM eintrag").fetchone()[0]
        self._pruef_bilanz = {"liste": []}
        return (f"Ich gehe die Prüfliste mit dir durch ({len(lernen['pruef'])} offen). Sag je Vorschlag: "
                "gut · nicht gut · später · stopp\n" + self._pruef_naechster({"art": "pruef_einzeln", "nr": 0, "bis": bis,
                                                                  "gesamt": len(lernen["pruef"])}))

    def _pruef_naechster(self, w):
        """[TE] ab 1.24: den nächsten offenen Vorschlag vorlegen - oder am Ende Bilanz und Bereichsfrage."""
        offen = [p for p in self._lern_laden()["pruef"] if p["nr"] > w.get("nr", 0)]
        if not offen:
            return self._pruef_einzeln_ende(w)
        p = offen[0]
        self.wartet = dict(w, art="pruef_einzeln", key=p["key"], nr=p["nr"], datei=p["datei"],   # [TE] 1.28:
                           pos=max(1, w.get("gesamt", len(offen)) - len(offen) + 1))   # Satz x von y
        zeilen = [f"Nr. {p['nr']}: {p['anzeige']}" + (f"   (bisher: {', '.join(p['bisher'])})" if p.get("bisher") else ""),
                  (f"   Vorschlag von {KI_NAME} – warum: {p.get('warum', '')}" if p.get("knoten") else   # [TE] 1.29
                   f"   Vorschlag von {p.get('ki') or self._ki_name(p['datei'])} – "   # [TE] ab 1.28
                   f"{text_anzeige(p['datei'])}, Zeile {p['zeile']}" if p.get("eingang") else
                   f"   „{self._lern_text(p)}“ – {text_anzeige(p['datei'])}, Zeile {p['zeile']}")
                  + ("   („ich“/„mein“ = du)" if p.get("ich") else ""),
                  "gut · nicht gut · später · stopp" + (f"   (danach noch {len(offen) - 1})" if len(offen) > 1
                                                        else "   (das ist der letzte)")]
        return "\n".join(zeilen)

    def _antwort_pruef_einzeln(self, w, text, antwort):
        """[TE] ab 1.24: Antwort beim Durchgehen. gut = speichern wie bei „1 gut“ (Rückfragen wie sonst),
        nicht gut = merken, später = offen lassen, stopp = Bilanz und einmal die Bereichsfrage."""
        urteil = self._pruef_urteil(antwort)
        if urteil is None:
            if pruef_entscheidung(text) is not None or self._andere_absicht(text):
                return self._verlassen(text, f"(Durchgehen beendet{self._pruef_kurzbilanz()} – der Rest bleibt in "
                                             "der Prüfliste.)")
            return "Bitte: gut · nicht gut · später · stopp"
        self.wartet = None
        if urteil == "ende":
            return self._pruef_einzeln_ende(w)
        p = next((x for x in self._lern_laden()["pruef"] if x["key"] == w["key"]), None)
        if p is None:                           # inzwischen anders entschieden (zweites Fenster)
            return self._pruef_naechster(w)
        if self._pruef_bilanz is None:
            self._pruef_bilanz = {"liste": []}
        if urteil == "gut":
            self._schritt("Bewertung", f"du: gut – Nr. {p['nr']} (einzeln)")
            self._pruef_bilanz.setdefault("liste", []).append(p["nr"])
            self._lauf = (w.get("pos"), w.get("gesamt"), p["datei"])   # [TE] ab 1.28: Tresen
            self.schlange[:0] = [("pruef", p["key"]), ("pruef_weiter", w)]
            return ""
        if urteil == "nicht":
            self._pruef_erledigen(p["key"], "nicht gut")
            self._schritt("Bewertung", f"du: nicht gut – Nr. {p['nr']} (gemerkt, kommt nicht wieder)")
            return f"✗ Nr. {p['nr']} nicht gut – gemerkt.\n" + self._pruef_naechster(w)
        self._schritt("Bewertung", f"du: später – Nr. {p['nr']} bleibt offen")
        return f"Nr. {p['nr']} bleibt offen.\n" + self._pruef_naechster(w)

    def _pruef_einzeln_ende(self, w):
        self.wartet = None
        return self._pruef_ende({"bis": w.get("bis", 0)})

    def _pruef_kurzbilanz(self):
        b, self._pruef_bilanz = self._pruef_bilanz or {}, None
        teile = ([f"gespeichert: {self._nr_text(b['gut'])}"] if b.get("gut") else []) \
            + ([f"nicht gut: {self._nr_text(b['nicht gut'])}"] if b.get("nicht gut") else [])
        return (" – " + " · ".join(teile)) if teile else ""

    def _zeige_erklaerliste(self):
        lernen = self._lern_laden()
        liste = lernen["erklaer"]
        if not liste:
            return "Die Erklär-Liste ist leer." + ("" if lernen["texte"] else
                                                   " Sie füllt sich beim Lernen aus deinen Texten (lerne aus <Titel>).")
        zeilen = [f"Erklär-Liste – {len(liste)} Sätze, die ich nicht verstehe:" if len(liste) > 1 else
                  "Erklär-Liste – 1 Satz, den ich nicht verstehe:"]
        for e in liste[:LERN_ANZEIGE]:
            zeilen.append(f"  Satz {e['nr']}: „{self._lern_text(e)}“ – {text_anzeige(e['datei'])}, Zeile {e['zeile']}")
        if len(liste) > LERN_ANZEIGE:
            zeilen.append(f"  … und {len(liste) - LERN_ANZEIGE} weitere (Knopf „Lernen“ zeigt alle)")
        zeilen.append("Erklär mir einen in fester Form, z. B.:  Satz 3 heißt: Tim wohnt in Hagen.\n"
                      "Dann lerne ich die Satzform und lese deine Texte damit noch einmal.\n"
                      "Nicht jeder Satz ist eine Tatsache – den Rest weglassen:  Satz 3 weglassen  ·  "
                      "Satz 10 bis 19 weglassen  ·  alle Sätze weglassen")
        return "\n".join(zeilen)

    def _erklaere_satz(self, nr, erklaerung=None):
        e = next((x for x in self._lern_laden()["erklaer"] if x["nr"] == nr), None)
        if e is None:
            return f"Einen Satz {nr} gibt es in der Erklär-Liste nicht.  (zeige erklärliste)"
        self.letzter_unverstanden = e["satz"]
        self._schritt("Quelle", f"Erklär-Liste, Satz {nr}: Text „{text_anzeige(e['datei'])}“, Zeile {e['zeile']}")
        if erklaerung is None:
            return (f"Satz {nr}: „{self._lern_text(e)}“ ({text_anzeige(e['datei'])}, Zeile {e['zeile']})\n"
                    "Was heißt das in einer festen Form? Sag z. B.:  Das heißt: Tim wohnt in Hagen.")
        self.beleg_text = [f"{e['satz']}  (aus Text „{e['datei'][:-4]}“, Zeile {e['zeile']}) – du: das heißt: "
                           f"{erklaerung}"]
        return self._satzform_lehren(erklaerung)

    def _satz_weglassen(self, nr):
        lernen = self._lern_laden()
        e = next((x for x in lernen["erklaer"] if x["nr"] == nr), None)
        if e is None:
            return f"Einen Satz {nr} gibt es in der Erklär-Liste nicht.  (zeige erklärliste)"
        lernen["erklaer"] = [x for x in lernen["erklaer"] if x["nr"] != nr]
        lernen["erklaer_weg"].append(e["key"])
        self._lern_sichern(lernen)
        return f"Satz {nr} weggelassen – danach frage ich nicht wieder."

    def _nach_neuer_satzform(self):
        """[TE] ab 1.24: eine neue Satzform - die Texte, aus denen ich schon gelernt habe, noch einmal lesen."""
        try:
            lernen = self._lern_laden()
            if not lernen["texte"]:
                return ""
            formen, vl, neu = self._satzformen_geladen(), self._vl(), []
            for datei in sorted(lernen["texte"]):
                if os.path.isfile(os.path.join(vl.ordner, datei)):
                    neu += self._lern_scan(datei, lernen, formen)["neu"]
            self._lern_sichern(lernen)
        except Exception:
            return ""
        if not neu:
            return ""
        return (f"\nMit der neuen Satzform verstehe ich mehr aus deinen Texten: {len(neu)} neue"
                f"{'r Vorschlag' if len(neu) == 1 else ' Vorschläge'} in der Prüfliste (Nr. {self._nr_text(neu)}).")

    def _lern_zweige(self):
        """[TE] ab 1.24: Baum „Lernen“ - Prüfliste und Erklär-Liste."""
        try:
            lernen = self._lern_laden()
        except Exception:
            return []
        pruef = [(f"{p['nr']}) {p['anzeige']}", ("einfuegen", f"{p['nr']} gut"),
                  [(f"„{self._lern_text(p)}“ – {text_anzeige(p['datei'])}, Zeile {p['zeile']}", None)]
                  + ([(f"bisher: {', '.join(p['bisher'])}", None)] if p.get("bisher") else []))
                 for p in lernen["pruef"]]
        erklaer = [(f"Satz {e['nr']}: „{self._lern_text(e)}“", ("einfuegen", f"Satz {e['nr']} heißt: "),
                    [(f"{text_anzeige(e['datei'])}, Zeile {e['zeile']}", None)]) for e in lernen["erklaer"]]
        return [(f"Prüfliste ({len(pruef)} offen) – Doppelklick: „… gut“ ins Eingabefeld", pruef),
                (f"Erklär-Liste ({len(erklaer)}) – Doppelklick: „Satz … heißt: “ ins Eingabefeld", erklaer)]

    @staticmethod
    def _lern_zeile(datei, gelernt):
        g = gelernt.get(datei)
        if g:
            return (f"gelernt am {tag(g.get('zuletzt'))} ({g.get('saetze', 0)} Sätze) – Doppelklick: noch einmal lernen",
                    ("senden", f"lerne aus {datei[:-4]}"))
        return f"noch nicht gelernt – Doppelklick: lerne aus {datei[:-4]}", ("senden", f"lerne aus {datei[:-4]}")

    @staticmethod
    def _nr_aus(m):
        return zahl_lesen(m.group("nr") or m.group("nr2") or "")

    def _ist_lernen_satz(self, st, entscheidung=False):
        """[TE] ab 1.24: Satz zum Lernen aus Texten? Mit entscheidung=True zählt auch „1 gut“ (für den Eingang)."""
        if any(r.match(st) for r in (LERNE_AUS, PRUEFLISTE_ZEIGEN, ERKLAERLISTE_ZEIGEN, PRUEF_EINZELN)):
            return True
        if ALLE_SAETZE_WEG.match(st) or ERKLAERLISTE_LEEREN.match(st):   # [TE] ab 1.26
            return True
        m = SAETZE_WEG.match(st)
        if m and nummern_lesen(m.group("liste")):
            return True
        for r in (SATZ_HEISST, ERKLAERE_SATZ, SATZ_WEG):
            m = r.match(st)
            if m and self._nr_aus(m) is not None:
                return True
        return entscheidung and pruef_entscheidung(st) is not None

    def _lernen_satz(self, teil, st):
        """[TE] ab 1.24: feste Satzformen zum Lernen aus Texten. Liefert die Antwort oder None (normal weiter)."""
        m = LERNE_AUS.match(st)
        if m:
            return self._lerne_aus(teil, m.group("titel"))
        if PRUEFLISTE_ZEIGEN.match(st):
            self._neuer_vorgang(teil)
            return self._zeige_pruefliste()
        if PRUEF_EINZELN.match(st):
            return self._pruef_einzeln_start(teil)
        if ERKLAERLISTE_ZEIGEN.match(st):
            self._neuer_vorgang(teil)
            return self._zeige_erklaerliste()
        m = SATZ_HEISST.match(st)
        if m and self._nr_aus(m) is not None:
            self._neuer_vorgang(teil)
            return self._erklaere_satz(self._nr_aus(m), m.group("satz").strip())
        m = ERKLAERE_SATZ.match(st)
        if m and self._nr_aus(m) is not None:
            self._neuer_vorgang(teil)
            return self._erklaere_satz(self._nr_aus(m))
        m = SATZ_WEG.match(st)
        if m and self._nr_aus(m) is not None:
            return self._satz_weglassen(self._nr_aus(m))
        antwort = self._lernen_satz_26(teil, st)  # [TE] ab 1.26: mehrere weglassen, Liste leeren
        if antwort is not None:
            return antwort
        e = pruef_entscheidung(st)
        if e is not None:
            return self._pruef_entscheiden(teil, e)
        return None

    # ---------------------- Ganze Sätze beim Lernen, mehrere weglassen (ab 1.26) ----------------------
    LISTE_ANFANG = re.compile(r"^\s*(?:[-*•–·]\s|\d{1,3}[.)]\s|[a-z][.)]\s)")
    LISTE_ZEICHEN = re.compile(r"^(?:[-*•–·]|\d{1,3}[.)]|[a-z][.)])\s+")

    @staticmethod
    def _anzahl_saetze(n):
        return "1 Satz" if n == 1 else f"{n} Sätze"

    def _lern_absaetze(self, zeilen, verbinden=True):
        """[TE] ab 1.26: umbrochene Zeilen wieder zusammensetzen („Pro Punkt wird“ + „entschieden:“) - sonst
        stünden halbe Sätze in der Erklär-Liste. Neu beginnt bei: Leerzeile, Überschrift (#), Aufzählung,
        wenn die Zeile davor mit . ! ? : ; endet - oder wenn sie kurz ist (Überschrift) und die nächste groß
        anfängt. verbinden=False (diktiert, alles klein): jede Zeile für sich.
        Liefert [(Text, [(Stelle im Text, Zeilennummer), …])]."""
        absaetze, text, anfaenge, letzte, liste = [], "", [], "", False
        for nr, roh in enumerate(zeilen, 1):
            z = roh.strip()
            if not z or z.startswith("#"):
                if text:
                    absaetze.append((text, anfaenge))
                text, anfaenge, letzte, liste = "", [], "", False
                continue
            punkt = bool(self.LISTE_ANFANG.match(roh))
            weiter = (verbinden and text and not punkt and not re.search(r"[.!?:;][\"'“”»)]*$", letzte)
                      and (z[:1].islower() if liste else (len(letzte) >= 40 or z[:1].islower())))
            if weiter:                          # (eine Aufzählung geht nur klein geschrieben weiter)
                anfaenge.append((len(text) + 1, nr))
                text += " " + z
            else:
                if text:
                    absaetze.append((text, anfaenge))
                if punkt:
                    z = self.LISTE_ZEICHEN.sub("", z)    # „- passt teils …“ -> „passt teils …“
                text, anfaenge, liste = z, [(0, nr)], punkt
            letzte = z
        if text:
            absaetze.append((text, anfaenge))
        return absaetze

    @staticmethod
    def _zeile_bei(anfaenge, stelle):
        nr = anfaenge[0][1]
        for s, n in anfaenge:
            if s <= stelle:
                nr = n
        return nr

    def _ganze_saetze(self, text):
        """[TE] ab 1.26: nur an Satzenden trennen (wie die erste Stufe von saetze(), ohne „und“ und Komma)."""
        text = (text or "").strip()
        teile, start = [], 0
        for m in re.finditer(r"[.!?]+(?=\s|$)", text):
            if m.end() < len(text):
                davor = re.search(r"(\w+)$", text[start:m.start()])
                wort = davor.group(1).lower() if davor else ""
                if not wort or wort in ABKUERZUNGEN or wort.isdigit():
                    continue
                if len(wort) == 1 and not self.v._name_buchstabe(text[start:m.start()]):
                    continue
            teile.append(text[start:m.end()].strip())
            start = m.end()
        if text[start:].strip():
            teile.append(text[start:].strip())
        return [t for t in teile if t.strip(" .!?")]

    def _saetze_weglassen(self, nummern):
        """[TE] ab 1.26: mehrere Sätze der Erklär-Liste weglassen - danach frage ich nicht wieder."""
        lernen = self._lern_laden()
        da = [e for e in lernen["erklaer"] if e["nr"] in nummern]
        if not da:
            return "Diese Sätze gibt es in der Erklär-Liste nicht.  (zeige erklärliste)"
        weg = {e["nr"] for e in da}
        lernen["erklaer"] = [e for e in lernen["erklaer"] if e["nr"] not in weg]
        lernen["erklaer_weg"] += [e["key"] for e in da]
        self._lern_sichern(lernen)
        fehlen = sorted(set(nummern) - weg)
        return (f"Weggelassen: Satz {self._nr_text(weg)}" + (f" ({self._anzahl_saetze(len(weg))})" if len(weg) > 1 else "")
                + " – danach frage ich nicht wieder."
                + (f"\nNicht in der Erklär-Liste: {self._nr_text(fehlen)}" if fehlen else "")
                + (f"\nIn der Erklär-Liste bleiben {len(lernen['erklaer'])}." if lernen["erklaer"] else
                   "\nDie Erklär-Liste ist jetzt leer."))

    def _erklaerliste_leeren(self):
        lernen = self._lern_laden()
        n = len(lernen["erklaer"])
        lernen["erklaer"] = []
        self._lern_sichern(lernen)
        return (f"Erklär-Liste geleert ({self._anzahl_saetze(n)}). Beim nächsten „lerne aus …“ füllt sie sich neu."
                if n else "Die Erklär-Liste ist schon leer.")

    def _lernen_satz_26(self, teil, st):
        """[TE] ab 1.26: „Satz 10 bis 19 weglassen“, „alle Sätze weglassen“, „erklärliste leeren“."""
        m = SAETZE_WEG.match(st)
        if m:
            nummern = nummern_lesen(m.group("liste"))
            if nummern:
                self._neuer_vorgang(teil)
                return self._saetze_weglassen(nummern)
        if ALLE_SAETZE_WEG.match(st) or ERKLAERLISTE_LEEREN.match(st):
            self._neuer_vorgang(teil)
            n = len(self._lern_laden()["erklaer"])
            if not n:
                return "Die Erklär-Liste ist schon leer."
            if ALLE_SAETZE_WEG.match(st):
                return self._bestaetigen(("Den einen Satz der Erklär-Liste weglassen (kommt nicht wieder)?" if n == 1
                                          else f"Alle {n} Sätze der Erklär-Liste weglassen (kommen nicht wieder)?"),
                                         lambda: ([], self._saetze_weglassen({e["nr"] for e in
                                                                             self._lern_laden()["erklaer"]})),
                                         frage="Wirklich?")
            return self._bestaetigen(f"Die Erklär-Liste leeren ({self._anzahl_saetze(n)})? Beim nächsten Lernen "
                                     "kommen sie wieder.",
                                     lambda: ([], self._erklaerliste_leeren()), frage="Wirklich?")
        return None

    # ---------------------- Texte wählen (ab 1.25): passen mehrere, sagst du die Nummer ----------------------
    def _textwahl(self, titel, treffer):
        """[TE] ab 1.25: Zu einem Titel passen mehrere Texte (z. B. „Notes“ mit Datum dahinter) - ich zeige sie
        nummeriert; du sagst die Nummer, ein Datum, mehr vom Namen oder „die neueste“. Dann mache ich mit
        deinem Satz von eben weiter (dieselbe Prüfung wie sonst)."""
        vl = self._vl()
        satz = getattr(self, "_aktueller_satz", None)
        if isinstance(satz, str):
            self.wartet = {"art": "textwahl", "satz": satz, "titel": vl.schluessel(titel),
                           "anfrage": titel.strip(), "dateien": list(treffer)}
            self._schritt("Rückfrage", f"{len(treffer)} Texte passen zu „{titel.strip()}“ – du wählst")
        return self._textwahl_text(titel.strip(), treffer, frage=isinstance(satz, str))

    def _text_aehnlich(self, titel):
        """[TE] ab 1.25: genau passt nichts - ähnlich klingende Namen zur Auswahl (Hörfehler der Spracheingabe)."""
        vl = self._vl()
        aehnlich = text_suchen(titel, vl.dateien(), locker=True)[:5]
        if not aehnlich:
            return None
        liste = self._textwahl(titel, aehnlich).split("\n")[1:]
        return "\n".join([f"„{titel.strip()}“ finde ich nicht genau – meinst du einen davon?"] + liste
                         + ["(Hört die Spracheingabe ein Wort immer falsch:  Hörfehler: <falsch> = <richtig>)"])

    def _textwahl_text(self, titel, treffer, frage=True):
        vl = self._vl()
        zeilen = [f"Zu „{titel}“ passen {len(treffer)} Texte – welcher?"]
        zeilen += [f"  {nr}) {vl.anzeige(f)}" for nr, f in enumerate(treffer[:TEXTWAHL_MAX], 1)]
        if len(treffer) > TEXTWAHL_MAX:
            zeilen.append(f"  … und {len(treffer) - TEXTWAHL_MAX} weitere – sag mehr vom Namen oder ein Datum")
        zeilen.append("Sag die Nummer – oder ein Datum („vom 9. September“, „um 22 Uhr“), mehr vom Namen, „die neueste“."
                      if frage else "Bitte genauer angeben (mehr vom Namen oder ein Datum).")
        return "\n".join(zeilen)

    def _antwort_textwahl(self, w, text, antwort):
        dateien, vl = w["dateien"], self._vl()
        hoechstens = min(len(dateien), TEXTWAHL_MAX)
        a = re.sub(r"^(?:nimm\s+|lies\s+)?(?:die\s+|den\s+|das\s+|der\s+)?(?:nummer\s+|nr\.?\s*)?", "",
                   antwort.strip().lower()).strip(" .")
        n = zahl_lesen(a) if re.fullmatch(r"\w+", a) else None
        if n is None:
            n = ordnungszahl_lesen(a)
        if n is not None and 1 <= n <= hoechstens:
            return self._textwahl_nehmen(w, dateien[n - 1])
        if re.fullmatch(r"(?:neueste|neuste|letzte|aktuellste|jüngste|juengste)", a):
            return self._textwahl_nehmen(w, max(dateien, key=vl.zeitpunkt))
        if re.fullmatch(r"(?:älteste|aelteste)", a):
            return self._textwahl_nehmen(w, min(dateien, key=vl.zeitpunkt))
        if re.fullmatch(r"(?:kopie|original|ohne\s+kopie)", a):   # „die Kopie“ / „das Original“
            kopie = a == "kopie"
            enger = [f for f in dateien if bool(text_name_zerlegen(f)["kopie"]) == kopie]
            if len(enger) == 1:
                return self._textwahl_nehmen(w, enger[0])
            if enger and len(enger) < len(dateien):
                w["dateien"] = enger
                return self._textwahl_text(w["anfrage"], enger)
        enger = text_suchen(text, dateien)           # mehr vom Namen, ein Datum, eine Uhrzeit
        if enger and len(enger) < len(dateien):
            if len(enger) == 1:
                return self._textwahl_nehmen(w, enger[0])
            w["dateien"] = enger
            return self._textwahl_text(w["anfrage"], enger)
        st = text.strip()
        if any(r.match(st) for r in (LIES_VOR, DATEI_OEFFNEN, LERNE_AUS, ZEIGE_TEXTE)) or self._andere_absicht(text):
            return self._verlassen(text, "(Auswahl übersprungen.)")
        return (f"Bitte eine Nummer von 1 bis {hoechstens}, ein Datum oder mehr vom Namen – oder „abbrechen“."
                if n is None or n > hoechstens else "Bitte eine Nummer ab 1.")

    def _textwahl_nehmen(self, w, datei):
        """[TE] ab 1.25: gewählt - den Satz von eben noch einmal, jetzt mit genau diesem Text."""
        self.wartet = None
        self._schritt("Bewertung", f"du: {self._vl().anzeige(datei)}")
        self._vl().gewaehlt = (w["titel"], datei)
        self.schlange.insert(0, w["satz"])
        return ""

    # ---------------------- Vorlesen und Diktat (ab 1.12, Plan J) ----------------------
    def _vl(self):
        if self.vorleser is None:
            self.vorleser = Vorleser(os.path.join(programmordner(), ORDNER_TEXTE),
                                     einstellungen_laden, einstellungen_speichern)
        return self.vorleser

    def _se(self):
        """[TE] ab 1.13: die lokale Spracheingabe (Plan G)."""
        if self.spracheingabe is None:
            self.spracheingabe = Spracheingabe(os.path.join(programmordner(), ORDNER_SPRACHE))
        return self.spracheingabe

    # ---------------- Gesprochenes verstehen (ab 1.14) ----------------
    @staticmethod
    def _hoerfehler():
        liste = einstellungen_laden().get("hoerfehler", {})
        return liste if isinstance(liste, dict) else {}

    def gesprochen_bereinigen(self, text):
        """[TE] ab 1.14: Erkannten Text an deine Schreibweise anpassen - nur mit deinen
        Daten: deiner Hörfehler-Liste ("lunar" -> "Luna") und den Namen im Speicher
        ("dennis" -> "Dennis"). Geraten wird nichts; du prüfst den Text vor Enter."""
        for falsch, richtig in sorted(self._hoerfehler().items(), key=lambda x: -len(x[0])):
            text = re.sub(rf"(?<!\w){re.escape(falsch)}(?!\w)", lambda m, r=richtig: r, text, flags=re.I)
        namen = {e["bezeichnung"] for e in self.s.aktuelle(ohne=(WORT_TYP, AUFTRAG_TYP, ZIEL_TYP))
                 if e["bezeichnung"] != INHABER_PLATZHALTER and len(e["bezeichnung"]) >= 3}
        ich = self.s.inhaber()
        if ich is not None and ich["bezeichnung"] != INHABER_PLATZHALTER:
            namen |= {w for w in ich["bezeichnung"].split() if len(w) >= 3}
        for n in sorted(namen, key=len, reverse=True):
            if n[:1].isupper():                 # nur Großgeschriebenes übernehmen (Namen, Hauptwörter)
                text = re.sub(rf"(?<!\w){re.escape(n)}(?!\w)", lambda m, r=n: r, text, flags=re.I)
        return text[:1].upper() + text[1:]

    def _hoerfehler_merken(self, falsch, richtig):
        falsch, richtig = re.sub(r"\s+", " ", falsch).strip().lower(), re.sub(r"\s+", " ", richtig).strip()
        if not falsch or not richtig or falsch == richtig.lower():
            return "So verstehe ich das nicht. Form:  Hörfehler: lunar = Luna"
        if self._hoerfehler().get(falsch) == richtig:
            return "Das steht schon in der Hörfehler-Liste."

        def speichern():
            daten = einstellungen_laden()
            liste = daten.get("hoerfehler") if isinstance(daten.get("hoerfehler"), dict) else {}
            liste[falsch] = richtig
            daten["hoerfehler"] = liste
            einstellungen_speichern(daten)
            return [], f"Gemerkt: Aus „{falsch}“ mache ich beim Diktieren „{richtig}“."
        return self._bestaetigen(f"Hörfehler: „{falsch}“ → „{richtig}“\n"
                                 "Gilt nur für die Spracheingabe; der Text kommt weiter erst ins Eingabefeld.",
                                 speichern, frage="Soll ich mir das merken?")

    def _zeige_hoerfehler(self):
        liste = self._hoerfehler()
        if not liste:
            return "Noch keine Hörfehler gemerkt. So geht es:  Hörfehler: lunar = Luna"
        return "Deine Hörfehler-Liste (nur Spracheingabe):\n" + "\n".join(
            f"  „{f}“ → „{r}“" for f, r in sorted(liste.items()))

    @staticmethod
    def _oeffnen(pfad):
        """[TE] ab 1.15: Datei oder Ordner mit dem Windows-Standardprogramm öffnen."""
        if os.name != "nt":
            raise RuntimeError("Öffnen geht nur unter Windows")
        os.startfile(pfad)

    def _texte_oeffnen(self):
        try:
            self._oeffnen(self._texte_ordner())
        except Exception as fehler:
            return f"Den Ordner konnte ich nicht öffnen ({fehler})."
        return f"Der Ordner '{ORDNER_TEXTE}' ist geöffnet – dort kannst du jede Datei anklicken."

    def _datei_oeffnen(self, titel):
        vl = self._vl()
        treffer = vl.finde(titel)
        vorschlag = self._text_aehnlich(titel) if not treffer and (titel or '').strip() else None   # [TE] 1.25
        if vorschlag:                           # genau nichts - ähnlich klingende zur Auswahl
            return vorschlag
        if not treffer:
            return (f"„{titel.strip()}“ finde ich im Ordner '{ORDNER_TEXTE}' nicht. "
                    "('zeige texte' zeigt alle · Knopf „Texte-Ordner“ öffnet den Ordner)")
        if len(treffer) > 1:
            return self._textwahl(titel, treffer)      # [TE] ab 1.25: nummeriert zur Auswahl
        try:
            self._oeffnen(os.path.join(vl.ordner, treffer[0]))
        except Exception as fehler:
            return f"Die Datei konnte ich nicht öffnen ({fehler})."
        return f"„{vl.anzeige(treffer[0])}“ ist geöffnet (Editor). Änderungen dort speicherst du selbst."

    # ---------------------- Bereiche (ab 1.20, Plan B) ----------------------
    OHNE_BEREICH = (WORT_TYP, SATZFORM_TYP, ZIEL_TYP, ZUSAMMEN_TYP, QUELLE_TYP, AUFTRAG_TYP, KATEGORIE,
                    NAME_TYP, INHABER_TYP, BEREICH_TYP, REGELBUENDEL_TYP)   # 1.23: + Regelbündel

    def _neue_bezugspunkte(self, bis):
        """Einträge, die bei diesem Speichern ganz neu entstanden sind (nicht nur neue Fassungen)."""
        zeilen = self.s.db.execute(
            "SELECT DISTINCT id, typ FROM eintrag WHERE rowid > ? AND id NOT IN "
            "(SELECT id FROM eintrag WHERE rowid <= ?)", (bis, bis)).fetchall()
        return [z["id"] for z in zeilen if z["typ"] not in self.OHNE_BEREICH]

    @staticmethod
    def _bereiche_aus(text):
        t = text.lower().replace("oe", "ö")
        if re.search(r"\balle(?:\s+drei)?\b", t):
            return list(BEREICHE)
        return [b for b in BEREICHE if b.lower() in t or (b == "Arbeit" and "arbeit" in t)]

    def _bereich_eintrag(self, name):
        da = [e for e in self.s.aktuelle(nur=BEREICH_TYP) if e["bezeichnung"] == name]
        return da[0]["id"] if da else self.s.neu(name, BEREICH_TYP, {}, BESTAETIGT, QUELLE_SYSTEM)

    def bereiche_von(self, eid):
        namen = []
        for b in self.s.beziehungen(von=eid, typen=[BEREICH]):
            e = self.s.aktuell(b["nach"])
            if e is not None:
                namen.append(e["bezeichnung"])
        return namen

    def _bereiche_schreiben(self, eid, gewuenscht):
        wirkungen = []
        for b in self.s.beziehungen(von=eid, typen=[BEREICH]):
            e = self.s.aktuell(b["nach"])
            if e is not None and e["bezeichnung"] not in gewuenscht:
                self.s.veralten(b)
                wirkungen.append((b["id"], MACHT_VERALTET))
        vorhanden = self.bereiche_von(eid)
        for name in gewuenscht:
            if name not in vorhanden:
                wirkungen.append((self.s.neue_beziehung(eid, BEREICH, self._bereich_eintrag(name), BESTAETIGT,
                                                        QUELLE_INHABER), ERGAENZT))
        return wirkungen

    def _antwort_bereich(self, w, text, antwort):
        if antwort in ("überspringen", "ueberspringen", "weiter", "nein", "ohne", ""):
            self.wartet = None
            return "Ohne Bereich gespeichert (gilt nicht als öffentlich). Ändern: Bezugspunkt anklicken."
        rest = re.sub(r"\b(?:privat|arbeit|(?:ö|oe)ffentlich|und|alle|drei|bereich)\b|[,+/&.!]", " ", text.lower()).strip()
        gewaehlt = self._bereiche_aus(text) if not rest else []      # nur reine Bereichs-Antworten
        if not gewaehlt:
            if rest and (self._andere_absicht(text) or len(rest.split()) > 1):
                return self._verlassen(text, "(Ohne Bereich gespeichert.)")
            return "Bitte privat, Arbeit, öffentlich (auch mehrere) oder überspringen."
        self.wartet = None
        self.beleg_text = [f"Bereich: {text}"]
        if w.get("dateien"):                    # [TE] ab 1.28 (A6): gilt für die ganze Eingang-Datei
            self._eingang_bereich_merken(w["dateien"], gewaehlt)

        def speichern():
            wirkungen = []
            for eid in w["ids"]:
                wirkungen += self._bereiche_schreiben(eid, gewaehlt)
            self._kein_protokoll = True         # [TE] ab 1.28: ein Bereich ist keine „Entscheidung“ zum Zurücknehmen
            return wirkungen, f"Bereich gesetzt: {', '.join(gewaehlt)}."
        return self._ausfuehren(speichern)[1]

    def bereiche_setzen(self, eid, gewuenscht):
        """[TE] ab 1.20: aus dem Fenster (deine Haken = deine Entscheidung). Liefert eine Meldung."""
        try:
            wirkungen = self._bereiche_schreiben(eid, [b for b in BEREICHE if b in gewuenscht])
            if wirkungen:
                self.s.neuer_beleg(f"Bereich im Fenster gesetzt: {', '.join(gewuenscht) or 'keiner'}",
                                   QUELLE_INHABER, wirkungen)
            self.s.festschreiben()
        except Exception as fehler:
            self.s.verwerfen()
            return f"Bereich nicht geändert ({fehler})."
        name = self.s.aktuell(eid)["bezeichnung"]
        return f"Bereich von {name}: {', '.join(gewuenscht) or 'keiner (gilt nicht als öffentlich)'}."

    def _bereich_zeigen(self, wort):
        name = next((b for b in BEREICHE if b.lower() == wort.lower().replace("oe", "ö")), None)
        e = [x for x in self.s.aktuelle(nur=BEREICH_TYP) if x["bezeichnung"] == name]
        drin = [self.s.aktuell(b["von"]) for b in self.s.beziehungen(nach=e[0]["id"], typen=[BEREICH])] if e else []
        drin = [x for x in drin if x is not None]
        eigene = {x["id"] for x in drin}         # [TE] ab 1.29: dazu, was den Bereich vom Knotenpunkt erbt
        geerbt = [(i, info) for i, info in self.bereich_karte().items()
                  if name in info.get("bereiche", []) and i not in eigene and info.get("woher") != "eigener Bereich"]
        if not drin and not geerbt:
            return f"Im Bereich „{name}“ steht noch nichts."
        zeilen = [f"Im Bereich „{name}“:"] + [f"  - {self.f.name(x)}" for x in drin]
        if geerbt:
            zeilen.append(f"  Dazu {len(geerbt)} mit geerbtem Bereich: "
                          + ", ".join(self.f.punkt_name(i) for i, info in geerbt[:12]) + (" …" if len(geerbt) > 12 else ""))
        return "\n".join(zeilen)

    # ---------------------- Zuordnen (ab 1.19, Plan R) ----------------------
    def bezugspunkte_rangliste(self, anzahl=6):
        """Bezugspunkte, zu denen etwas gehört - meistbenutzte zuerst: [(name, anzahl)]."""
        zaehler = {}
        for b in self.s.beziehungen(typen=[GEHOERT_ZU]):
            zaehler[b["nach"]] = zaehler.get(b["nach"], 0) + 1
        liste = []
        for eid, n in zaehler.items():
            e = self.s.aktuell(eid)
            if e is not None and e["typ"] != INHABER_TYP:
                liste.append((e["bezeichnung"], n))
        return sorted(liste, key=lambda x: (-x[1], x[0].lower()))[:anzahl]

    def verbindungen(self, name):
        """[TE] ab 1.19: alle direkten Verbindungen eines Bezugspunkts (beide Richtungen).
        Liefert (titel, [(zeile, partner_name, partner_typ, datei)]) oder None."""
        treffer = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == name.lower()]
        if len(treffer) != 1:
            treffer = self.a.finde(name)
        if len(treffer) != 1:
            return None
        e = treffer[0]
        zeilen = []
        for n in self.a.nachbarn(e["id"]):
            partner = self.s.aktuell(n["anderer"])
            pname = self.f.name(partner) if partner is not None else self.f.punkt_name(n["anderer"])
            wort = self.f.wort(n["wort"])
            text = f"{wort}: {pname}" if n["richtung"] == "vor" else f"{pname}  ({wort} {self.f.name(e)})"
            datei = json.loads(partner["inhalt"]).get("datei") if partner is not None else None
            zeilen.append((text + self.f.status(n["b"]), pname, partner["typ"] if partner is not None else "beziehung",
                           datei))
        return self.f.name(e), zeilen, e["id"]

    # ---------------- Bäume: Sätze, Wörter, Lernen (ab 1.22) ----------------
    SATZ_BEISPIELE = [
        ("Über dich", ["Ich heiße …", "Mein Spitzname ist …", "Ich wohne in …", "Ich arbeite bei …",
                       "Ich bin … von Beruf.", "Wer bin ich?", "Wo wohne ich?", "Was weißt du über mich?"]),
        ("Menschen und Beziehungen", ["Meine Frau heißt …", "Meine Kinder heißen … und …",
                                      "Ich habe einen Kater namens …", "Ich glaube, meine Nachbarin heißt …",
                                      "Wer ist meine Frau?", "Was weißt du über …?", "Was hängt mit … zusammen?",
                                      "Was gehört zu …?", "… gehört zu …", "… ist ein …"]),
        ("Nach einer Antwort", ["Woher weißt du das?", "Das stimmt nicht.", "Das stimmt.",
                                "Wie bist du darauf gekommen?", "Das gilt seit …", "Das steht in …",
                                "Dazu: … ist …", "Was weißt du darüber?", "Das ist gemessen als …", "zeige übergabe"]),
        ("Quellen, Ziele, Vorrang", ["Die Dauer von … ist …, laut …", "Die Dauer von … ist …, wenn komplex.",
                                     "Die Dauer von … ist …, gemessen als …", "… hat es von …",
                                     "Vorrang: eigene Erfahrung vor Hersteller.", "Ziel … braucht Dauer von …",
                                     "prüfe Ziel …", "… ist vermutlich dasselbe wie …, weil …"]),
        ("Aufträge", ["Auftrag: kunde=…; leistung=…; datum=…; geplante zeit=…", "ändern Auftrag 1: geplante zeit=…"]),
        ("Texte, Fotos, Sprache", ["zeige texte", "lies vor …", "stopp", "lies weiter", "wo war ich?",
                                   "Diktat: …", "Diktat Ende", "öffne …", "ich möchte ein Foto geben",
                                   "zeige fotos", "zeige foto …", "hör zu"]),
        ("Zuordnen und Bereiche", ["ordne zu: …", "füge zusammen: …", "zeige öffentlich", "zeige privat",
                                   "zeige arbeit"]),
        ("Lernen und Eingang", ["Das heißt: …", "merk dir …", "zeige satzformen", "vergiss satzform …",
                                "zeige vermutungen", "prüfe vermutungen", "prüfe eingang",
                                "prüfe eingang …", "letzte Entscheidung zurücknehmen",
                                "nimm alles aus … zurück", "zeige zurückgenommen"]),
        ("Knotenpunkte und Protokoll", ["zeige … links", "neuer Knotenpunkt …", "nimm … links weg",   # [TE] 1.29
                                        "schiebe … nach oben", "was hängt an …?", "Bereich von …: Arbeit",
                                        "suche passendes zu …", "zeige widersprüche", "zeige protokoll",
                                        "zeige protokoll laut Claude", "Protokoll … zurücknehmen",
                                        "verbinde … mit …", "prüfe doppelte"]),
        ("Regeln und Ausgang", ["Regel: privat nur mit ja an Facebook.", "Regel: … nie an …", "zeige regeln",
                                "prüfe regeln", "Darf Foto … an …?", "Regel … gehört zu …", "Regel … gilt nicht mehr.",
                                "Ich brauche Foto … für …", "Foto … für … brauche ich nicht mehr.", "zeige ausgang",
                                "öffne ausgang"]),
        ("Aus Texten lernen", ["lerne aus …", "zeige prüfliste", "1 gut, 2 gut, 3 nicht gut", "1 bis 5 gut",
                               "alle gut", "alle gut außer …", "einzeln", "zeige erklärliste", "Satz … heißt: …",
                               "Satz … weglassen", "Satz … bis … weglassen", "alle Sätze weglassen",
                               "erklärliste leeren"]),
        ("Anzeigen und Module", ["zeige alles", "zeige …", "zeige wörter", "zeige module", "modul einschalten …",
                                 "zeige rechte", "zeige vorrang", "zeige ziele", "hilfe"]),
    ]

    def saetze_baum(self):
        zweige = [(k, [(s, ("einfuegen", s)) for s in liste]) for k, liste in self.SATZ_BEISPIELE]
        gelernt = [(f"„{json.loads(e['inhalt']).get('anzeige')}“  ({e['bezeichnung']})",
                    ("einfuegen", json.loads(e["inhalt"]).get("beispiel", "")))
                   for e in self.s.aktuelle(nur=SATZFORM_TYP)]
        return zweige + [("Gelernt von dir", gelernt)]

    def woerter_baum(self):
        zweige = []
        for k in self.s.aktuelle(nur=WORT_TYP):
            w = k["bezeichnung"]
            grund = self.a.kanonisch(w)
            kinder = [(f"gleich wie: {self.f.wort(grund)}", None)] if grund != w else []
            kinder += [(f"Gegenrichtung: {self.f.wort(r)}", None) for r in sorted(self.a.rueckwoerter(w))]
            inhalt = json.loads(k["inhalt"])
            if inhalt.get("bei_neuem_wert"):
                kinder.append((f"bei neuem Wert: {inhalt['bei_neuem_wert']}", None))
            if inhalt.get("ohne_rueckfrage"):
                kinder.append(("speichert ohne Rückfrage", None))
            zweige.append((f"{self.f.wort(w)}  ({len(self.s.beziehungen(typen=[w]))}×)", kinder))
        zweige.sort(key=lambda z: z[0].lower())
        zweige.append(("Eingebaut", [("gehört zu", None), ("ist ein", None)]))
        zweige.append(("Vorrangregeln", [(f"{a} vor {z}", None) for a, z, r in self._vorrang_regeln()]))
        mess = sorted({self.f.punkt_name(b["nach"]) for b in self.s.beziehungen(typen=[MISST])})
        zweige.append(("Messgrößen", [(m, None) for m in mess]))
        zweige.append(("Quellen", [(f"{e['bezeichnung']}  (Ursprung: {', '.join(sorted(self.a.ursprung(e['bezeichnung'])))})",
                                    None) for e in self.s.aktuelle(nur=QUELLE_TYP)]))
        return zweige

    def lernen_baum(self):
        vermutet = [(self.f.satz(b, False), ("senden", "prüfe vermutungen"))
                    for b in self.s.nach_status(VERMUTET) if b["typ"] not in META]
        ziele = [(f"{e['bezeichnung']} – {json.loads(e['inhalt']).get('zustand', 'offen')}",
                  ("senden", f"prüfe Ziel {e['bezeichnung']}")) for e in self.s.aktuelle(nur=ZIEL_TYP)]
        formen = [(f"{nr}) „{json.loads(e['inhalt']).get('anzeige')}“  – Doppelklick: vergessen?",
                   ("senden", f"vergiss satzform {nr}")) for nr, e in enumerate(self.s.aktuelle(nur=SATZFORM_TYP), 1)]
        try:
            neu = self.eingang_neu()
        except Exception:
            neu = []
        if len(neu) > EINGANG_GRENZE:           # [TE] ab 1.23: viele Zeilen - je Datei eine Zeile
            zaehler = {}
            for d, nr, s in neu:
                zaehler[d] = zaehler.get(d, 0) + 1
            reihe = sorted(zaehler.items(), key=lambda x: (not x[0].lower().startswith("von"), x[1], x[0].lower()))
            eingang = [(f"{d[:-4]}  ({n} Zeile{'n' if n != 1 else ''}) – Doppelklick: prüfe eingang {d[:-4]}",
                        ("senden", f"prüfe eingang {d[:-4]}")) for d, n in reihe]
        else:
            eingang = [(f"{self._ki_name(d)}: {s}", ("senden", "prüfe eingang")) for d, nr, s in neu]
        return self._lern_zweige() + [(f"Vermutungen ({len(vermutet)}) – Doppelklick: prüfen", vermutet),
                (f"Ziele ({len(ziele)}) – Doppelklick: prüfen", ziele),
                (f"Gelernte Satzformen ({len(formen)})", formen),
                (f"Eingang ({len(neu)} neu) – Doppelklick: prüfe eingang", eingang)]

    NICHT_IM_NETZ = (WORT_TYP, SATZFORM_TYP, BEREICH_TYP)

    def netz_wurzeln(self):
        """[TE] ab 1.21: alle Bezugspunkte mit Anzahl Verbindungen, meistverbundene zuerst."""
        liste = []
        for e in self.s.aktuelle(ohne=self.NICHT_IM_NETZ):
            if e["typ"] == INHABER_TYP and e["bezeichnung"] == INHABER_PLATZHALTER:
                continue
            liste.append((e["id"], self.f.name(e), len(self.a.nachbarn(e["id"]))))
        return sorted(liste, key=lambda x: (-x[2], x[1].lower()))

    def netz_kinder(self, pid):
        """[TE] ab 1.21: direkte Verbindungen eines Punkts (Eintrag oder Beziehung), beide Richtungen.
        Liefert [(zeile, partner_id, partner_typ, datei, partner_name)]."""
        ergebnis = []
        name = self.f.punkt_name(pid)
        for n in self.a.nachbarn(pid):
            partner = self.s.aktuell(n["anderer"])
            pname = self.f.name(partner) if partner is not None else self.f.punkt_name(n["anderer"])
            wort = self.f.wort(n["wort"])
            zeile = f"{wort}: {pname}" if n["richtung"] == "vor" else f"{pname}  ({wort} {name})"
            datei = json.loads(partner["inhalt"]).get("datei") if partner is not None else None
            ergebnis.append((zeile + self.f.status(n["b"]) + self.f.zusatz(n["b"]), n["anderer"],
                             partner["typ"] if partner is not None else "beziehung", datei, pname))
        return ergebnis

    # ---------------------- Universum (ab 1.27): dein Netz als Bild - nur lesen ----------------------
    def _netz_nachbarn(self, eid):
        """[TE] ab 1.29: Nachbarn im Netz - dazu „dasselbe“ aus einer Zusammenführung (bestätigt oder vermutet),
        damit z. B. Müller und Herr Müller verbunden sind (beide Einträge bleiben unverändert, Regel 2).
        Liefert [(anderer, wort)]."""
        liste = [(n["anderer"], self.f.wort(n["wort"])) for n in self.a.nachbarn(eid)]
        for zf, partner in self.a.zusammenfuehrungen(eid):
            if zf["status"] in (BESTAETIGT, VERMUTET):
                wort = "dasselbe" if zf["status"] == BESTAETIGT else "vielleicht dasselbe"
                liste += [(p["id"], wort) for p in partner if p["id"] != eid]
        return liste

    def universum(self, mitte=None, tiefe=2):
        """[TE] ab 1.27: Das „Universum“ - dein Beziehungsnetz rund um einen Punkt: in der Mitte ein Punkt (ohne
        Angabe: du), dann alles, was direkt verbunden ist, dann deren Verbindungen … (ab 1.29 als freies Netz
        gezeichnet; jede gespeicherte Verbindung zwischen den gezeigten Punkten ist eine Linie). Nur lesen.
        Liefert {"mitte", "knoten": {id: {…}}, "kanten": [(von, nach, wort, baum)], "mehr"}."""
        if mitte is None or (self.s.aktuell(mitte) is None and not self.a.nachbarn(mitte)):
            mitte = self.s.inhaber()["id"]
        grenzen = {1: 28, 2: 70, 3: 110}
        knoten, kanten, paare, mehr = {}, [], set(), 0
        nachbarn = {}

        def nb(eid):
            if eid not in nachbarn:
                nachbarn[eid] = self._netz_nachbarn(eid)
            return nachbarn[eid]

        def info(eid, ring, eltern):
            e = self.s.aktuell(eid)
            inhalt = {}
            if e is not None:
                try:
                    inhalt = json.loads(e["inhalt"] or "{}")
                except (TypeError, ValueError):
                    inhalt = {}
            return {"id": eid, "name": self.f.name(e) if e is not None else self.f.punkt_name(eid),
                    "typ": e["typ"] if e is not None else "beziehung",
                    "bereiche": self.bereich_wirksam(eid) if e is not None else [],   # [TE] 1.29: auch geerbt
                    "ring": ring, "eltern": eltern, "grad": len(nb(eid)),
                    "datei": inhalt.get("datei") if isinstance(inhalt, dict) else None}
        knoten[mitte] = info(mitte, 0, None)
        rand = [mitte]
        for ring in range(1, tiefe + 1):
            neu = []
            for pid in rand:
                for aid, wort in nb(pid):
                    paar = frozenset((pid, aid))
                    if aid in knoten:
                        if paar not in paare:
                            paare.add(paar)
                            kanten.append((pid, aid, wort, False))
                        continue
                    partner = self.s.aktuell(aid)
                    if partner is not None and partner["typ"] in self.NICHT_IM_NETZ:
                        continue
                    if len(neu) >= grenzen.get(ring, 110):
                        mehr += 1
                        continue
                    knoten[aid] = info(aid, ring, pid)
                    paare.add(paar)
                    kanten.append((pid, aid, wort, True))
                    neu.append(aid)
            rand = neu
        for pid in rand:                        # Querverbindungen zwischen den äußeren Punkten
            for aid, wort in nb(pid):
                paar = frozenset((pid, aid))
                if aid in knoten and paar not in paare:
                    paare.add(paar)
                    kanten.append((pid, aid, wort, False))
        return {"mitte": mitte, "knoten": knoten, "kanten": kanten, "mehr": mehr}

    def universum_suche(self, text):
        """[TE] ab 1.27: Punkte für „in die Mitte“ - wie „Wer ist …“, sonst Teil des Namens. Meistverbundene zuerst."""
        t = (text or "").strip().strip("„“\"'")
        if not t:
            return []
        treffer = [e for e in self.a.finde(t) if e is not None and e["typ"] not in self.NICHT_IM_NETZ]
        if not treffer:
            tl = t.lower()
            treffer = [e for e in self.s.aktuelle(ohne=self.NICHT_IM_NETZ) if tl in self.f.name(e).lower()]
        liste = {e["id"]: (e["id"], self.f.name(e), len(self.a.nachbarn(e["id"]))) for e in treffer}
        return sorted(liste.values(), key=lambda x: (-x[2], x[1].lower()))

    def _zuordnen_start(self, box):
        box = re.sub(r"\s+", " ", box).strip().strip("\"'„“”")
        if not box:
            return "Wozu soll etwas gehören? Zum Beispiel: ordne zu: Theoriebuch"
        gleich = [e for e in self.s.aktuelle(ohne=(WORT_TYP,)) if e["bezeichnung"].lower() == box.lower()
                  and e["typ"] != INHABER_TYP]
        ziel = gleich[0] if len(gleich) == 1 else None
        if len(gleich) > 1:
            return self._mehrdeutig(box, gleich)
        schon = []
        if ziel is not None:
            schon = [self.s.aktuell(b["von"]) for b in self.s.beziehungen(nach=ziel["id"], typen=[GEHOERT_ZU])]
            schon = [e for e in schon if e is not None]
        schon_ids = {e["id"] for e in schon}
        texte_schon = {json.loads(e["inhalt"]).get("datei") for e in schon if e["typ"] == TEXT_TYP}
        kandidaten = [{"art": "text", "datei": f, "name": f"Text {f[:-4]}"} for f in self._vl().dateien()
                      if f not in texte_schon]
        kandidaten += [{"art": "eintrag", "id": e["id"], "name": e["bezeichnung"]}
                       for e in self.s.aktuelle(nur=FOTO_TYP) if e["id"] not in schon_ids]
        bekannt = {json.loads(e["inhalt"]).get("datei") for e in self.s.aktuelle(nur=FOTO_TYP)}
        ordner = self._bilder_ordner()
        kandidaten += [{"art": "bild", "datei": f, "name": f"Foto {f}"} for f in sorted(os.listdir(ordner))
                       if os.path.isfile(os.path.join(ordner, f)) and f not in bekannt
                       and f.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".heic"))]
        zeilen = ([f"Zu „{ziel['bezeichnung']}“ gehört schon: " + ", ".join(self.f.name(e) for e in schon) + "."]
                  if schon else [f"Zu „{box}“ gehört noch nichts" + ("" if ziel else " – das Wort ist neu und wird "
                                 "gespeichert, sobald etwas dazugehört (ohne 2 keine 3).")])
        self.letzte_fakten, self.letzte_art = ([ziel["id"]] if ziel else []), "fakten"
        if not kandidaten:
            return "\n".join(zeilen + ["Es gibt keine weiteren Texte oder Fotos zum Zuordnen."])
        self.wartet = {"art": "zuordnen", "box": box, "ziel": ziel["id"] if ziel else None, "kandidaten": kandidaten}
        zeilen.append("Was soll noch dazugehören? Nummern, z. B. 1, 3  ('abbrechen' = nichts):")
        zeilen += [f"  {nr}) {k['name']}" for nr, k in enumerate(kandidaten, 1)]
        return "\n".join(zeilen)

    def _antwort_zuordnen(self, w, text, antwort):
        nummern = [int(x) for x in re.findall(r"\d+", text)]
        if not nummern:
            if self._andere_absicht(text) or ZUORDNEN.match(text.strip()):
                return self._verlassen(text)
            return "Bitte Nummern angeben, z. B. 1, 3  ('abbrechen' = nichts)"
        falsch = [n for n in nummern if not 1 <= n <= len(w["kandidaten"])]
        if falsch:
            return f"Die Nummer {falsch[0]} gibt es nicht (1 bis {len(w['kandidaten'])})."
        self.wartet = None
        gewaehlt = [w["kandidaten"][n - 1] for n in dict.fromkeys(nummern)]
        zeilen = [f"[{k['name']}] --gehört zu--> [{w['box']}]" for k in gewaehlt]
        if w["ziel"] is None:
            zeilen.append(f"Neu im Speicher: {w['box']}.")

        def speichern():
            wirkungen = []
            ziel = w["ziel"] or self.s.neu(w["box"], UNBESTIMMT, {}, BESTAETIGT, QUELLE_INHABER)
            for k in gewaehlt:
                if k["art"] == "text":
                    da = [e for e in self.s.aktuelle(nur=TEXT_TYP) if json.loads(e["inhalt"]).get("datei") == k["datei"]]
                    von = da[0]["id"] if da else self.s.neu(k["name"], TEXT_TYP, {"datei": k["datei"]}, BESTAETIGT,
                                                            QUELLE_INHABER)
                elif k["art"] == "bild":
                    von = self.s.neu(k["name"], FOTO_TYP, {"datei": k["datei"]}, BESTAETIGT, QUELLE_INHABER)
                else:
                    von = k["id"]
                if not any(b["nach"] == ziel for b in self.s.beziehungen(von=von, typen=[GEHOERT_ZU])):
                    wirkungen.append((self.s.neue_beziehung(von, GEHOERT_ZU, ziel, BESTAETIGT, QUELLE_INHABER), ERGAENZT))
            return wirkungen, "Gespeichert." if wirkungen else "Das steht schon im Speicher."
        return self._bestaetigen("\n".join(zeilen), speichern)

    # ---------------------- Vergleichbarkeit (ab 1.18, Plan C2) ----------------------
    def _messgroesse(self, b):
        """Was misst dieser Wert? ([Beziehung] --misst--> [Messgröße]) oder None (nicht gesagt)."""
        for x in self.s.beziehungen(von=kennung_von(b)):
            if x["typ"] in (MISST, "messgröße", "messgroesse"):
                return self.f.punkt_name(x["nach"])
        return None

    def _verschiedene_messgroessen(self, liste):
        mgs = {(self._messgroesse(b) or "?").lower() for e, b in liste}
        return "?" not in mgs and len(mgs) > 1

    # ---------------------- Satzformen lernen (ab 1.17, Plan H) ----------------------
    def _satzform_aus(self, satz, k):
        """Aus deinem Satz und dem, was er bedeutet (k), eine Satzform machen.
        Wert und Bezugspunkt müssen wörtlich im Satz stehen (nicht raten)."""
        s = re.sub(r"\s+", " ", (satz or "").strip()).rstrip(" .!")
        werte = k.get("werte") or []
        if len(werte) != 1 or not s:
            return None
        ich = k["von"].lower() in ICH_WOERTER
        rollen = [("wert", werte[0])] + ([] if ich else [("von", k["von"])])
        if k["wort"] not in EINGEBAUT:
            rollen.append(("wort", k["wort"]))
        spannen = []
        for rolle, inhalt in rollen:
            m = re.search(rf"(?<!\w){re.escape(inhalt)}(?!\w)", s, re.I)
            if m is None or any(m.start() < e and a < m.end() for a, e, r in spannen):
                if rolle == "wort":
                    continue
                return None
            spannen.append((m.start(), m.end(), rolle))
        spannen.sort()
        stuecke, anzeige, fest, pos = [], [], [], 0
        luecke = {"wert": r"(?P<wert>.+?)", "von": r"(?P<von>.+?)", "wort": r"(?P<wort>\w+)"}
        zeichen = {"wert": "…", "von": "<wer>", "wort": "<Wort>"}
        for a, e, rolle in spannen + [(len(s), len(s), None)]:
            text = s[pos:a]
            stuecke.append(re.escape(text).replace("\\ ", r"\s+"))
            anzeige.append(text)
            fest.append(text)
            if rolle:
                stuecke.append(luecke[rolle])
                anzeige.append(zeichen[rolle])
            pos = e
        if len([w for w in woerter(" ".join(fest)) if len(w) >= 2]) < 2:
            return None                         # zu allgemein - das wäre geraten
        wort_luecke = any(r == "wort" for a, e, r in spannen)
        return {"muster": "^" + "".join(stuecke) + r"\s*[.!]?$", "anzeige": "".join(anzeige).strip(),
                "beispiel": satz.strip(), "von_fest": "ich" if ich else None,
                "wort_fest": None if wort_luecke else k["wort"]}

    def _satzform_speichern(self, sf):
        for e in self.s.aktuelle(nur=SATZFORM_TYP):
            if json.loads(e["inhalt"]).get("muster") == sf["muster"]:
                return None                     # kenne ich schon
        nr = self.s.anzahl_typ(SATZFORM_TYP) + 1
        return self.s.neu(f"Satzform {nr}", SATZFORM_TYP, sf, BESTAETIGT, QUELLE_INHABER)

    def _satzform_anwenden(self, satz):
        """Gelernte Formen zuerst (neueste zuerst) - ohne Sprachzentrum, aber mit Vorlage."""
        for e in reversed(self.s.aktuelle(nur=SATZFORM_TYP)):
            sf = json.loads(e["inhalt"])
            try:
                m = re.fullmatch(sf["muster"], satz.strip(), re.I)
            except re.error:
                continue
            if not m:
                continue
            g = m.groupdict()
            wort = (g.get("wort") or sf.get("wort_fest") or "").strip()
            wert = (g.get("wert") or "").strip()
            if not wort or not wert:
                continue
            k = Verstehen._ohne_pronomen(Verstehen.aussage(g.get("von") or sf.get("von_fest") or "ich", wort, [wert]))
            if k is None:
                continue
            k["satzform"] = e["bezeichnung"]
            self._schritt("Vorgangsart", f"Aussage über deine gelernte {e['bezeichnung']} (ohne Sprachzentrum)")
            return self._weiter(k)
        return None

    def _satzform_lehren(self, erklaerung):
        """"Das heißt: ..." - du erklärst den letzten unverstandenen Satz einfacher."""
        satz = getattr(self, "letzter_unverstanden", None)
        if not satz:
            return ("Worauf beziehst du dich? Sag mir erst einen Satz – verstehe ich ihn nicht, "
                    "erklär ihn mir so: Das heißt: Meine Katze heißt Mimi.")
        a = self.v.verstehe(erklaerung.strip())
        if a is None or a["art"] != "aussage":
            return ("Die Erklärung verstehe ich selbst nicht sicher. Sag sie bitte in einer festen Form, "
                    "z. B.: Das heißt: Meine Katze heißt Mimi.  ('hilfe' zeigt die festen Formen)")
        k = dict(a)
        sf = self._satzform_aus(satz, k)
        if sf is None:
            return (f"Daraus kann ich keine Satzform lernen: „{', '.join(k['werte'])}“ steht nicht genau so in "
                    f"deinem Satz „{satz}“ – oder der Satz ist zu allgemein. Ich rate nicht.")
        k["satzform_neu"] = sf
        self.letzter_unverstanden = None
        self._schritt("Vorgangsart", f"Satzform lernen aus „{satz}“")
        return self._weiter(k)

    def _zeige_satzformen(self):
        formen = self.s.aktuelle(nur=SATZFORM_TYP)
        if not formen:
            return ("Noch keine gelernten Satzformen. Verstehe ich einen Satz nicht, erklär ihn mir:\n"
                    "  Das heißt: Meine Katze heißt Mimi.")
        zeilen = ["Gelernte Satzformen:"]
        for nr, e in enumerate(formen, 1):
            sf = json.loads(e["inhalt"])
            zeilen.append(f"  {nr}) „{sf.get('anzeige')}“  – gelernt aus: „{sf.get('beispiel')}“")
        zeilen.append("Vergessen: vergiss satzform <Nummer>")
        return "\n".join(zeilen)

    def _satzform_vergessen(self, nr):
        formen = self.s.aktuelle(nur=SATZFORM_TYP)
        if not 1 <= nr <= len(formen):
            return f"Eine Satzform {nr} gibt es nicht. ('zeige satzformen' zeigt alle)"
        e = formen[nr - 1]
        sf = json.loads(e["inhalt"])

        def speichern():
            self.s.neue_fassung(e, e["bezeichnung"], sf, VERALTET, QUELLE_INHABER)
            return [(e["id"], MACHT_VERALTET)], "Vergessen – sie bleibt im Verlauf, wird aber nicht mehr benutzt."
        return self._bestaetigen(f"Satzform „{sf.get('anzeige')}“ vergessen?", speichern, frage="Einverstanden?")

    # ---------------------- Fotos (ab 1.16) ----------------------
    def _bilder_ordner(self):
        ordner = os.path.join(os.path.dirname(self._vl().ordner), ORDNER_BILDER)
        os.makedirs(ordner, exist_ok=True)
        return ordner

    def foto_aufnehmen(self, quelle):
        """Kopie ins Ordner 'bilder' legen und fragen, was darauf ist (Wegweiser, Grundregel 3)."""
        ordner = self._bilder_ordner()
        name = os.path.basename(quelle)
        stamm, endung = os.path.splitext(name)
        nr = 2
        while os.path.exists(os.path.join(ordner, name)):
            name = f"{stamm} ({nr}){endung}"
            nr += 1
        shutil.copy2(quelle, os.path.join(ordner, name))
        self._neuer_vorgang(f"Foto {name}")
        self.beleg_text = [f"Foto {name} (aus {os.path.basename(quelle)})"]
        self.wartet = {"art": "foto", "datei": name}
        return (f"Das Foto liegt jetzt als „{name}“ im Ordner '{ORDNER_BILDER}'.\n"
                "Was ist auf dem Foto? (z. B.: die Voliere im Kinderzimmer · 'abbrechen' = ohne Beschreibung)")

    def _antwort_foto(self, w, text, antwort):
        if self._andere_absicht(text, aussagen=False):
            return self._verlassen(text, "(Foto ohne Beschreibung – die Datei liegt trotzdem im Ordner.)")
        inhalt = re.sub(r"^(?:das\s+(?:ist|sind)|darauf\s+(?:ist|sind)|da\s+(?:ist|sind)|zu\s+sehen\s+(?:ist|sind)"
                        r"|man\s+sieht)\s+", "", text.strip().rstrip(".!"), flags=re.I)
        inhalt = re.sub(r"^(?:der|die|das|ein|eine|einen|meine?n?)\s+(?=\S)", "", inhalt, flags=re.I).strip()
        if not inhalt:
            return "Eine leere Eingabe beschreibt nichts. Was ist auf dem Foto? ('abbrechen' = ohne Beschreibung)"
        self.wartet = None
        datei = w["datei"]
        gleich = [e for e in self.s.aktuelle(ohne=(WORT_TYP, AUFTRAG_TYP, ZIEL_TYP, FOTO_TYP))
                  if e["bezeichnung"].lower() == inhalt.lower() and e["typ"] != INHABER_TYP]
        ziel = gleich[0] if len(gleich) == 1 else None
        zeilen = [f"[Foto {datei}] – zeigt: {inhalt}"]
        if ziel is None:
            zeilen.append(f"Neu im Speicher: Foto {datei}, {inhalt}.")
        zeilen.append("Das Foto selbst liegt im Ordner 'bilder' – gespeichert wird nur, wo es liegt und was es zeigt.")

        def speichern():
            foto = self.s.neu(f"Foto {datei}", FOTO_TYP, {"datei": datei}, BESTAETIGT, QUELLE_INHABER)
            wirkungen = [(foto, ERGAENZT)]
            if self.s.wort(ZEIGT) is None:
                wirkungen.append((self._wortknoten(ZEIGT), ERGAENZT))
            nach = ziel["id"] if ziel is not None else self.s.neu(inhalt, UNBESTIMMT, {}, BESTAETIGT, QUELLE_INHABER)
            return [(self.s.neue_beziehung(foto, ZEIGT, nach, BESTAETIGT, QUELLE_INHABER), ERGAENZT)] + wirkungen
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _fotos(self):
        ergebnis = []
        for e in self.s.aktuelle(nur=FOTO_TYP):
            zeigt = [self.f.punkt_name(b["nach"]) for b in self.s.beziehungen(von=e["id"], typen=[ZEIGT])]
            ergebnis.append((e, json.loads(e["inhalt"]).get("datei", ""), zeigt))
        return ergebnis

    def _zeige_fotos(self):
        fotos = self._fotos()
        if not fotos:
            return "Noch keine Fotos. Gib mir eins mit dem Knopf „Foto“ (oder: ich möchte ein Foto geben)."
        zeilen = ["Deine Fotos:"] + [f"  {nr}) {datei}" + (f" – zeigt: {', '.join(zeigt)}" if zeigt else "")
                                    for nr, (e, datei, zeigt) in enumerate(fotos, 1)]
        zeilen.append("Wiedersehen: zeige foto <Nummer oder Stichwort>")
        return "\n".join(zeilen)

    def _foto_zeigen(self, was):
        fotos = self._fotos()
        if not fotos:
            return self._zeige_fotos()
        was = re.sub(r"^(?:der|die|das|dem|den|meiner?|meinem)\s+", "", (was or "").strip(), flags=re.I)
        if not was:
            passend = fotos[-1:] if len(fotos) == 1 else []
            if not passend:
                return "Welches Foto?\n" + self._zeige_fotos()
        elif was.isdigit():
            passend = fotos[int(was) - 1:int(was)] if 0 < int(was) <= len(fotos) else []
        else:
            passend = [f for f in fotos if was.lower() in (f[1] + " " + " ".join(f[2])).lower()]
        if not passend:
            return f"Ein Foto zu „{was}“ finde ich nicht.\n" + self._zeige_fotos()
        if len(passend) > 1:
            return f"Dazu passen {len(passend)} Fotos – welches?\n" + self._zeige_fotos()
        e, datei, zeigt = passend[0]
        pfad = os.path.join(self._bilder_ordner(), datei)
        if not os.path.exists(pfad):
            return f"„{datei}“ steht im Speicher, liegt aber nicht mehr im Ordner '{ORDNER_BILDER}'."
        try:
            self._oeffnen(pfad)
        except Exception as fehler:
            return f"Das Foto konnte ich nicht öffnen ({fehler})."
        self.letzte_fakten, self.letzte_art = [e["id"]], "fakten"
        return f"„{datei}“ ist geöffnet" + (f" – es zeigt: {', '.join(zeigt)}." if zeigt else ".")

    # ---------------------- Eingang für andere KIs (ab 1.16, Plan H) ----------------------
    def _einstellungen(self):
        """[TE] laden/speichern der Einstellungen (in Tests ersetzbar)."""
        return getattr(self, "_einst", None) or (einstellungen_laden, einstellungen_speichern)

    def _eingang_ordner(self):
        ordner = os.path.join(os.path.dirname(self._vl().ordner), ORDNER_EINGANG)
        os.makedirs(ordner, exist_ok=True)
        return ordner

    @staticmethod
    def _ki_name(datei):
        stamm = re.sub(r"^von[-_ ]?", "", os.path.splitext(datei)[0], flags=re.I).strip() or "andere KI"
        erstes = re.split(r"[-_ ]", stamm)[0].lower()   # [TE] ab 1.28: von-claude-1-regeln -> Claude
        if erstes in KI_NAMEN:
            return KI_NAMEN[erstes]
        return KI_NAMEN.get(stamm.lower(), stamm[:1].upper() + stamm[1:])

    @staticmethod
    def _eingang_schluessel(datei, satz):
        return hashlib.sha1(f"{datei}|{satz}".encode("utf-8")).hexdigest()[:16]

    @staticmethod
    def _eingang_datei_ok(datei):
        """[TE] ab 1.28: Im Eingang zählen nur Vorschläge anderer KIs - Dateien „von-….txt“
        (Lizenzen, Tor, Firefox und Ähnliches im selben Ordner nicht)."""
        return datei.lower().endswith(".txt") and re.match(r"von[-_]", datei, re.I) is not None

    def _eingang_offen_keys(self, daten=None):
        """[TE] ab 1.28: Eingang-Zeilen, die gerade in der Prüfliste auf deine Entscheidung warten."""
        daten = daten if daten is not None else self._einstellungen()[0]()
        lernen = daten.get("lernen") if isinstance(daten, dict) else None
        pruef = lernen.get("pruef") if isinstance(lernen, dict) else None
        return {p.get("key") for p in (pruef if isinstance(pruef, list) else [])
                if isinstance(p, dict) and p.get("eingang")}

    def eingang_neu(self, mit_unklar=False):
        """Neue Zeilen im Eingang: [(datei, nr, satz)]. [TE] ab 1.28: nur „von-….txt“; was schon in der
        Prüfliste steht oder entschieden ist, zählt nicht; Zeilen ohne feste Satzform nur mit mit_unklar=True."""
        daten = self._einstellungen()[0]()
        daten = daten if isinstance(daten, dict) else {}
        weg = set(daten.get("eingang_erledigt", [])) | self._eingang_offen_keys(daten)
        if not mit_unklar:
            weg |= set(daten.get("eingang_unklar", []))
        neu, gesehen = [], set()
        ordner = self._eingang_ordner()
        for datei in sorted(f for f in os.listdir(ordner) if self._eingang_datei_ok(f)):
            for nr, zeile in enumerate(self._vl().lesen(os.path.join(ordner, datei)).splitlines(), 1):
                satz = zeile.strip()
                if not satz or satz.startswith("#"):
                    continue
                key = self._eingang_schluessel(datei, satz)
                if key not in weg and key not in gesehen:
                    gesehen.add(key)
                    neu.append((datei, nr, satz))
        return neu

    def _eingang_pruefen(self, datei=None):
        """[TE] ab 1.28: Vorschläge anderer KIs kommen in die PRÜFLISTE (wie bei „lerne aus“): alle nummeriert
        sehen, dann „alle gut“, „alle gut außer 3“, „1 bis 20 gut“ oder „einzeln“. Gespeichert wird erst nach
        deinem „gut“ - und im Eingang abgehakt erst nach deiner Entscheidung (abbrechen = bleibt offen)."""
        if datei is None:
            neu = self.eingang_neu()
            if not neu:
                offen = [p for p in self.pruefliste() if p.get("eingang")]
                if offen:
                    return self._eingang_liste(offen, f"Im Eingang liegt nichts Neues. In der Prüfliste warten noch "
                                                      f"{len(offen)} Vorschläge anderer KIs:")
                return (f"Im Eingang liegt nichts Neues. Andere KIs legen Vorschläge als .txt in den Ordner "
                        f"'{ORDNER_EINGANG}' (ein Satz pro Zeile, Name „von-…“, z. B. von-chatgpt.txt).")
            if len(neu) > EINGANG_GRENZE:       # [TE] ab 1.23: Schutz - erst die Übersicht
                return self._eingang_uebersicht(neu)
            dateien = sorted({d for d, nr, s in neu})
        else:
            namen = sorted(f for f in os.listdir(self._eingang_ordner()) if self._eingang_datei_ok(f))
            w = re.sub(r"\.txt$", "", datei.strip().strip("„“\"'"), flags=re.I).lower()
            treffer = ([d for d in namen if d[:-4].lower() in (w, "von-" + w)]
                       or [d for d in namen if d[:-4].lower().startswith((w, "von-" + w))])
            if not treffer:
                return (f"Im Eingang finde ich keine Datei „{datei.strip()}“. ('prüfe eingang' zeigt alle; "
                        "es zählen nur Dateien „von-….txt“)")
            if len(treffer) > 1:
                return ("Das passt zu mehreren Dateien: " + ", ".join(d[:-4] for d in treffer[:8])
                        + ".\nBitte genauer angeben.")
            dateien = treffer[:1]
        self._neuer_vorgang(f"prüfe eingang {datei.strip() if datei else ''}".strip())
        self._schritt("Vorgangsart", "Eingang prüfen (feste Satzform) – Vorschläge in die Prüfliste, ohne Sprachzentrum")
        lernen = self._lern_laden()
        zeilen, nummern = [], []
        for d in dateien:
            try:
                z = self._eingang_scan(d, lernen)
            except OSError as fehler:
                zeilen.append(f"„{d[:-4]}“ kann ich nicht lesen ({fehler}).")
                continue
            zeilen += self._eingang_bericht(d, z)
            nummern += [p["nr"] for p in lernen["pruef"] if p.get("eingang") and p["datei"] == d]
        self._lern_sichern(lernen)
        self.letzte_fakten, self.letzte_art = [], "lernen"
        self._schritt("Vorlage", "Prüfliste – gespeichert wird erst nach deinem „gut“")
        offen = [p for p in self._lern_laden()["pruef"] if p["nr"] in set(nummern)]
        if not offen:
            zeilen.append("Nichts zu entscheiden." + (f" In der Prüfliste sind noch {len(lernen['pruef'])} offen "
                                                     "(zeige prüfliste)." if lernen["pruef"] else ""))
            return "\n".join(zeilen)
        ki = offen[0].get("ki") or self._ki_name(offen[0]["datei"])
        kopf = (f"Prüfliste – Vorschläge von {ki} aus „{text_anzeige(dateien[0])}“ ({len(offen)} offen):"
                if len(dateien) == 1 else f"Prüfliste – Vorschläge aus dem Eingang ({len(offen)} offen):")
        return "\n".join(zeilen + [self._eingang_liste(offen, kopf)])

    def _eingang_scan(self, datei, lernen):
        """[TE] ab 1.28: eine Eingang-Datei lesen (nichts speichern): Vorschläge in die Prüfliste. Was wortgleich
        schon im Speicher steht, Fragen und was ich aus dem Eingang nie annehme, wird nur gezählt und abgehakt;
        Zeilen ohne feste Satzform bleiben im Eingang (zählen aber nicht mehr als „neu“)."""
        laden, speichern = self._einstellungen()
        daten = laden()
        daten = daten if isinstance(daten, dict) else {}
        erledigt = set(daten.get("eingang_erledigt", []))
        unklar_alt = set(daten.get("eingang_unklar", []))
        offen = {p["key"] for p in lernen["pruef"] if p.get("eingang")}
        ki = self._ki_name(datei)
        z = {"zeilen": 0, "neu": [], "offen": 0, "bekannt": [], "abgelehnt": [], "unklar": [], "anderes": [],
             "rest": 0, "erledigt": 0}
        neu_erledigt, unklar, lesbar = [], set(), set()
        gesehen, gelesen = set(), 0
        for nr, zeile in enumerate(self._vl().lesen(os.path.join(self._eingang_ordner(), datei)).splitlines(), 1):
            satz = zeile.strip()
            if not satz or satz.startswith("#"):
                continue
            key = self._eingang_schluessel(datei, satz)
            if key in gesehen:
                continue
            gesehen.add(key)
            z["zeilen"] += 1
            if key in erledigt:
                z["erledigt"] += 1
                continue
            if key in offen:
                z["offen"] += 1
                continue
            if gelesen >= EINGANG_MAX_ZEILEN:
                z["rest"] += 1
                continue
            gelesen += 1
            art = self._eingang_art(satz)
            if art == "unklar":
                z["unklar"].append((nr, satz))
                unklar.add(key)
                continue
            lesbar.add(key)
            if art in ("abgelehnt", "anderes", "bekannt"):
                z[art].append((nr, satz))
                neu_erledigt.append(key)
                continue
            p = {"nr": lernen["pruef_nr"], "key": key, "datei": datei, "zeile": nr, "satz": satz, "text": satz,
                 "anzeige": satz, "inhalt": f"eingang|{key}", "seit": jetzt(), "eingang": True, "ki": ki}
            lernen["pruef"].append(p)
            lernen["pruef_nr"] += 1
            z["neu"].append(p["nr"])
            offen.add(key)
        neu_unklar = (unklar_alt - lesbar) | unklar
        if neu_erledigt or neu_unklar != unklar_alt:
            daten = laden()
            daten = daten if isinstance(daten, dict) else {}
            daten["eingang_erledigt"] = list(daten.get("eingang_erledigt", [])) + neu_erledigt
            daten["eingang_unklar"] = sorted(neu_unklar)
            speichern(daten)
        self._schritt("Gelesen", f"{datei}: {z['zeilen']} Zeilen · {len(z['neu'])} neu in der Prüfliste · "
                                 f"{len(z['bekannt'])} schon bekannt · {len(z['unklar'])} ohne feste Satzform")
        return z

    def _eingang_art(self, satz):
        """[TE] ab 1.28: Was ist eine Eingang-Zeile? „lesbar“ (kommt in die Prüfliste) · „bekannt“ (steht wortgleich
        schon im Speicher) · „abgelehnt“ (entscheidest nur du direkt) · „anderes“ (Frage, Befehl) · „unklar“
        (keine feste Satzform). Nur lesen - ohne Sprachzentrum, ohne Rückfrage, ohne etwas zu verändern."""
        st = satz.strip()
        if any(r.match(st) for r in (BRAUCHE_SATZ, NICHT_MEHR_SATZ, GIB_WEITER_SATZ, REGEL_WEG, AUSGANG_OEFFNEN,
                                     DARF_SATZ, EINGANG_DATEI, EINGANG_PRUEFEN)) \
                or self._ist_lernen_satz(st, entscheidung=True) or self._ist_zurueck_satz(st) \
                or self._ist_knoten_satz(st):     # [TE] ab 1.29: Knotenpunkte, Bereich, Protokoll nur du
            return "abgelehnt"
        if st.endswith("?"):
            return "anderes"
        if any(r.match(st) for r in (ZIEL_SATZ, ZIEL_PRUEFEN, WEITERGEBEN_SATZ, GLEICH_SATZ, KETTE_SATZ, VORRANG_SATZ,
                                     REGEL_SATZ, REGEL_BUENDEL)) or self._ist_regelbox_satz(st):
            return "lesbar"
        rest, bedingung, laut, mess = st, None, None, None
        m = MESS_SATZ.search(rest)
        if m:
            mess, rest = m.group("m").strip(), (rest[:m.start()] + rest[m.end():]).strip()
        for _ in range(2):                      # wie beim normalen Satz: Quelle und Bedingung abtrennen
            m = QUELLE_SATZ.search(rest) if laut is None else None
            if m:
                laut, rest = m.group("q").strip(), (rest[:m.start()] + m.group("ende")).strip()
                continue
            m = BEDINGUNG_SATZ.search(rest) if bedingung is None else None
            if m:
                bedingung, rest = bedingung_norm(m.group("b")), (rest[:m.start()] + m.group("ende")).strip()
                continue
            break
        a = self.v.verstehe(rest) if (laut or bedingung or mess) else None
        a = a or self.v.verstehe(st)
        if a is None:
            return "lesbar" if self._ueber_beziehung_satz(st) is not None else "unklar"
        if a.get("art") not in ("aussage", "verneint", "benennen"):
            return "anderes"
        if a.get("art") == "aussage" and not bedingung and not mess and not a.get("bedingung"):
            try:
                if self._lern_stand(a)[0] == "bekannt":
                    return "bekannt"
            except Exception:
                pass
        return "lesbar"

    def _eingang_bericht(self, datei, z):
        teile = [f"neu in der Prüfliste: {len(z['neu'])}"]
        teile += [f"{text}: {n}" for text, n in (
            ("wartet schon in der Prüfliste", z["offen"]), ("schon bekannt", len(z["bekannt"])),
            ("ohne feste Satzform", len(z["unklar"])), ("nicht angenommen", len(z["abgelehnt"])),
            ("Fragen u. Ä. übersprungen", len(z["anderes"])), ("früher entschieden", z["erledigt"])) if n]
        zeilen = [f"„{text_anzeige(datei)}“ ({self._ki_name(datei)}) gelesen: {z['zeilen']} Zeilen.",
                  "  " + " · ".join(teile)]
        if z["unklar"]:
            zeilen.append("  Ohne feste Satzform (bleiben im Eingang, nicht in der Prüfliste): Zeile "
                          + ", ".join(str(nr) for nr, s in z["unklar"][:12]) + (" …" if len(z["unklar"]) > 12 else ""))
        if z["abgelehnt"]:
            zeilen.append("  Nicht angenommen – Weitergeben, Regeln zurücknehmen und Lernen entscheidest nur du direkt: "
                          "Zeile " + ", ".join(str(nr) for nr, s in z["abgelehnt"][:12]))
        if z["rest"]:
            zeilen.append(f"  Noch {z['rest']} weitere Zeilen – danach wieder: prüfe eingang {datei[:-4]}")
        return zeilen

    def _eingang_liste(self, liste, kopf):
        """[TE] ab 1.28: Eingang-Vorschläge nummeriert, höchstens 30 auf einmal. Mehr: „noch N übrig – weiter?“ -
        das „ja“ danach zeigt die nächsten (es geht nicht ans Sprachzentrum)."""
        seite, rest = liste[:EINGANG_GRENZE], liste[EINGANG_GRENZE:]
        zeilen, datei = [kopf], None
        for p in seite:
            if len({x["datei"] for x in liste}) > 1 and p["datei"] != datei:
                datei = p["datei"]
                zeilen.append(f" {p.get('ki') or self._ki_name(datei)} – {text_anzeige(datei)}:")
            zeilen.append(f"  {p['nr']}) {p['satz']}   (Zeile {p['zeile']})")
        if rest:
            self.wartet = {"art": "eingang_weiter", "rest": [p["nr"] for p in rest]}
            zeilen.append(f"Noch {len(rest)} übrig – weiter? (ja = die nächsten {min(len(rest), EINGANG_GRENZE)} zeigen"
                          " · oder gleich entscheiden: alle gut · alle gut außer 3 · 1 bis 20 gut)")
        else:
            zeilen.append("Sag je Nummer gut oder nicht gut: alle gut · alle gut außer 3 · 1 bis 20 gut · 4 nicht gut\n"
                          "Oder „einzeln“: ich lege dir einen nach dem anderen vor (speichern · nicht speichern · später).\n"
                          "Gespeichert wird erst nach deinem „gut“ – mit Quelle „laut …“ der KI.")
        return "\n".join(zeilen)

    def _antwort_eingang_weiter(self, w, text, antwort):
        """[TE] ab 1.28: „noch N übrig – weiter?“ - ja zeigt die nächsten, eine Entscheidung gilt sofort."""
        jn = self._ja_nein(antwort)
        if jn is True or antwort in ("weiter", "mehr", "nächste", "naechste", "die nächsten", "weiter zeigen", "zeig weiter"):
            self.wartet = None
            rest = set(w.get("rest", []))
            liste = [p for p in self.pruefliste() if p["nr"] in rest]
            if not liste:
                return "Die übrigen Vorschläge sind schon entschieden."
            return self._eingang_liste(liste, f"Weiter – noch {len(liste)} Vorschläge:")
        if jn is False:
            self.wartet = None
            return "In Ordnung – die Vorschläge bleiben in der Prüfliste (zeige prüfliste)."
        if pruef_entscheidung(text) is not None or self._andere_absicht(text):
            self.wartet = None
            self.schlange = self._fuerwoerter(self.v.saetze(text))
            self.mehrere = len(self.schlange) > 1
            self.beleg_text = [text]
            return ""
        return "Bitte: ja (die nächsten zeigen) – oder gleich entscheiden, z. B. alle gut · 1 bis 20 gut."

    def _eingang_gut(self, p):
        """[TE] ab 1.28: ein Eingang-Vorschlag, den du gut fandest - dein „gut“ ist das „ja“ (kein zweites Mal
        fragen). Rückfragen nur bei echten Zweifeln (dasselbe? ersetzen oder dazu?); bis zu deiner Antwort gilt
        die Freigabe weiter, „abbrechen“ lässt den Vorschlag offen."""
        if self._pruef_bilanz is not None:
            self._pruef_bilanz.setdefault("dateien", []).append(p["datei"])
        self._freigabe = {"key": p["key"], "nr": p["nr"], "datei": p["datei"], "p": dict(p)}
        antwort = self._eingang_satz(p["datei"], p["zeile"], p["satz"], kopf=False)
        if self.wartet is not None:             # echte Rückfrage - Freigabe bleibt bis zu deiner Antwort
            kopf = f"Nr. {p['nr']} – Vorschlag von {p.get('ki') or self._ki_name(p['datei'])}: „{p['satz']}“\n"
            return (antwort[0], kopf + antwort[1]) if isinstance(antwort, tuple) else kopf + (antwort or "")
        f, self._freigabe = self._freigabe, None
        if f is None:                           # über _bestaetigen gespeichert
            return antwort
        text = antwort[1] if isinstance(antwort, tuple) else (antwort or "")
        if "steht schon im Speicher" in text:
            self._pruef_erledigen(p["key"], "bekannt")
            return f"Nr. {p['nr']}) stand schon im Speicher: {p['satz']}"
        return f"Nr. {p['nr']}) {text}\n  (Nr. {p['nr']} bleibt in der Prüfliste.)"

    def _eingang_satz(self, datei, nr, satz, kopf=True):
        """[TE] ab 1.16 (Plan H): einen Vorschlag wie deinen eigenen Satz bearbeiten - mit „laut <KI>“.
        Ab 1.28 hakt das den Eingang NICHT mehr ab (erst deine Entscheidung tut das)."""
        ki = self._ki_name(datei)
        sonder = (ZIEL_SATZ, ZIEL_PRUEFEN, WEITERGEBEN_SATZ, GLEICH_SATZ, KETTE_SATZ, VORRANG_SATZ,
                  REGEL_SATZ, REGEL_BUENDEL)    # [TE] ab 1.23: Regeln ohne „laut …“
        mit = satz
        if not satz.endswith("?") and not QUELLE_SATZ.search(satz) and not any(r.match(satz) for r in sonder):
            mit = satz.rstrip(" .!") + f", laut {ki}."
        self.beleg_text = [f"{mit}  (Vorschlag aus {ORDNER_EINGANG}\\{datei}, Zeile {nr})"]
        kopf = f"Vorschlag von {ki} ({datei}, Zeile {nr}): „{satz}“\n" if kopf else ""
        if any(r.match(satz.strip()) for r in (BRAUCHE_SATZ, NICHT_MEHR_SATZ, GIB_WEITER_SATZ, REGEL_WEG,
                                                AUSGANG_OEFFNEN, DARF_SATZ)):   # [TE] ab 1.23
            return kopf + ("Das nehme ich aus dem Eingang nicht an: Weitergeben und Regeln zurücknehmen "
                           "entscheidest nur du – direkt, nicht über eine andere KI.")
        if self._ist_lernen_satz(satz.strip(), entscheidung=True) or self._ist_zurueck_satz(satz.strip()) \
                or self._ist_knoten_satz(satz.strip()):    # [TE] ab 1.29
            return kopf + ("Das nehme ich aus dem Eingang nicht an: Was gelernt, gespeichert oder zurückgenommen "
                           "wird, entscheidest nur du – direkt.")
        zentrum, self.z = self.z, None          # [TE] ab 1.23: Eingang nur in festen Satzformen (LIESMICH) -
        try:                                    # sonst bis zu 2x Sprachzentrum je Zeile (Luna stand stundenlang)
            antwort = self._verarbeite(mit)
        finally:
            self.z = zentrum
        if isinstance(antwort, str) and NICHT_ERKANNT in antwort:
            return (f"{ki}, {datei} Zeile {nr}: übersprungen – keine feste Satzform: „{satz[:70]}"
                    + ("…" if len(satz) > 70 else "") + "“")
        if isinstance(antwort, tuple):
            return antwort[0], kopf + antwort[1]
        return kopf + (antwort or "")

    # ---------------------- Entscheidungen merken und zurücknehmen (ab 1.28) ----------------------
    def _freigabe_speichern(self, f, satz, speichern, quelle):
        """[TE] ab 1.28: Eingang über die Prüfliste - dein „gut“ ist die Freigabe, kein zweites „ja“."""
        self._schritt("Bewertung", "du: gut (Prüfliste, Eingang) – ohne zweite Rückfrage")
        self._entscheidung_p = f["p"]
        ok, meldung = self._ausfuehren(speichern, quelle)
        if not ok:
            return f"Nr. {f['nr']}) {meldung}\n  (Nr. {f['nr']} bleibt in der Prüfliste.)"
        self._pruef_erledigen(f["key"], "gut")
        erste = [z for z in satz.split("\n") if z.strip() and not z.startswith(("Quelle:", "Neu im Speicher",
                                                                                  "Neues Beziehungswort"))]
        extra = [z for z in meldung.split("\n")[1:] if z.strip()]
        return (f"✓ Nr. {f['nr']} gespeichert: {erste[0] if erste else satz.split(chr(10))[0]}"
                + ("\n" + "\n".join(extra) if extra else ""))

    def _eingang_abhaken(self, keys):
        """[TE] ab 1.28: im Eingang abhaken - erst NACH deiner Entscheidung."""
        if not keys:
            return
        laden, speichern = self._einstellungen()
        daten = laden()
        daten = daten if isinstance(daten, dict) else {}
        alt = list(daten.get("eingang_erledigt", []))
        daten["eingang_erledigt"] = alt + [k for k in keys if k not in set(alt)]
        speichern(daten)

    def _eingang_freigeben(self, keys):
        """[TE] ab 1.28: Abhaken zurücknehmen (der Vorschlag steht wieder in der Prüfliste)."""
        laden, speichern = self._einstellungen()
        daten = laden()
        daten = daten if isinstance(daten, dict) else {}
        daten["eingang_erledigt"] = [k for k in daten.get("eingang_erledigt", []) if k not in set(keys)]
        speichern(daten)

    def _eingang_bereich_merken(self, dateien, bereiche):
        laden, speichern = self._einstellungen()
        daten = laden()
        daten = daten if isinstance(daten, dict) else {}
        gemerkt = daten.get("eingang_bereich") if isinstance(daten.get("eingang_bereich"), dict) else {}
        for d in dateien:
            gemerkt[d] = list(bereiche)
        daten["eingang_bereich"] = gemerkt
        speichern(daten)

    def _bereich_nach_lauf(self, neu, bilanz):
        """[TE] ab 1.28 (A6): Bereich EINMAL pro Eingang-Datei. Schon einmal gesagt -> gilt wieder, ohne Frage."""
        if not neu or self.wartet is not None:
            return []
        dateien = sorted(set(bilanz.get("dateien", [])))
        nur_eingang = bool(dateien) and not bilanz.get("andere")
        daten = self._einstellungen()[0]()
        gemerkt = daten.get("eingang_bereich") if isinstance(daten, dict) else None
        gemerkt = gemerkt if isinstance(gemerkt, dict) else {}
        if nur_eingang and len(dateien) == 1 and gemerkt.get(dateien[0]):
            bereiche = [b for b in BEREICHE if b in gemerkt[dateien[0]]]
            self.beleg_text = [f"Bereich wie für {dateien[0]} festgelegt: {', '.join(bereiche)}"]

            def speichern():
                self._kein_protokoll = True
                wirkungen = []
                for eid in neu:
                    wirkungen += self._bereiche_schreiben(eid, bereiche)
                return wirkungen, ""
            ok, meldung = self._ausfuehren(speichern)
            if ok:
                return [f"Bereich wie bisher für „{text_anzeige(dateien[0])}“: {', '.join(bereiche)} "
                        f"({len(neu)} neue Einträge · ändern: Eintrag anklicken)"]
            return [meldung]
        self.wartet = {"art": "bereich", "ids": neu, "dateien": dateien if nur_eingang else []}
        namen = ", ".join(self.s.aktuell(i)["bezeichnung"] for i in neu[:5]) + (" …" if len(neu) > 5 else "")
        fuer = (f" – gilt für alle Sätze aus „{', '.join(text_anzeige(d) for d in dateien)}“" if nur_eingang else "")
        return [f"Bereich für {namen}{fuer}? privat · Arbeit · öffentlich (auch mehrere, z. B. privat öffentlich)"
                " · überspringen"]

    def _entscheidungen(self):
        daten = self._einstellungen()[0]()
        liste = daten.get("entscheidungen") if isinstance(daten, dict) else None
        return [r for r in liste if isinstance(r, dict)] if isinstance(liste, list) else []

    def _entscheidung_dazu(self, r):
        try:
            laden, speichern = self._einstellungen()
            daten = laden()
            daten = daten if isinstance(daten, dict) else {}
            liste = [x for x in daten.get("entscheidungen", []) if isinstance(x, dict)] + [r]
            daten["entscheidungen"] = liste[-ENTSCHEIDUNGEN_MAX:]
            speichern(daten)
        except Exception:
            pass                                # Merken darf das Speichern nie stören

    def _entscheidung_weg(self, r):
        laden, speichern = self._einstellungen()
        daten = laden()
        daten = daten if isinstance(daten, dict) else {}
        liste = [x for x in daten.get("entscheidungen", []) if isinstance(x, dict)]
        if liste and liste[-1] == r:
            liste.pop()
        else:
            liste = [x for x in liste if x != r]
        daten["entscheidungen"] = liste
        speichern(daten)

    def _entscheidung_merken(self, beleg, bis, bis_b, wirkungen):
        """[TE] ab 1.28 (A2): jede gespeicherte Entscheidung merken, damit „letzte Entscheidung zurücknehmen“
        weiß, was dabei entstanden ist (rowid-Bereich) - nur Kennungen, keine Inhalte."""
        p, self._entscheidung_p = getattr(self, "_entscheidung_p", None), None
        aus, self._kein_protokoll = getattr(self, "_kein_protokoll", False), False
        if aus or not wirkungen or beleg is None:
            return
        eins = lambda sql: self.s.db.execute(sql).fetchone()[0]  # noqa: E731
        r = {"t": jetzt(), "art": "gespeichert", "text": self._original()[:300], "beleg": beleg,
             "bis_e": bis, "bis_b": bis_b, "bis_e2": eins("SELECT COALESCE(MAX(rowid), 0) FROM eintrag"),
             "bis_b2": eins("SELECT COALESCE(MAX(rowid), 0) FROM beziehung")}
        if p:
            r["p"] = p
        self._entscheidung_dazu(r)

    def _nicht_gut_merken(self, liste):
        """[TE] ab 1.28: „nicht gut“ ist auch eine Entscheidung - abhaken (Eingang) und zum Zurücknehmen merken."""
        liste = [dict(p) for p in liste if p]
        if not liste:
            return
        self._eingang_abhaken([p["key"] for p in liste if p.get("eingang")])
        self._entscheidung_dazu({"t": jetzt(), "art": "nicht gut", "p": liste,
                                 "text": "nicht gut: Nr. " + self._nr_text([p["nr"] for p in liste])})

    def _pruef_zurueck(self, liste):
        """[TE] ab 1.28: Vorschläge wieder in die Prüfliste (neue Nummern), Abhaken zurücknehmen."""
        lernen = self._lern_laden()
        da = {p["key"] for p in lernen["pruef"]}
        neu = []
        for p in liste:
            if not p or p["key"] in da:
                continue
            q = dict(p, nr=lernen["pruef_nr"], seit=jetzt())
            lernen["pruef_nr"] += 1
            lernen["pruef"].append(q)
            lernen["erledigt"].pop(p["key"], None)
            neu.append(q)
        self._lern_sichern(lernen)
        self._eingang_freigeben([p["key"] for p in neu if p.get("eingang")])
        return neu

    def _protokoll_zurueck(self, grund, text, anzahl):
        try:
            laden, speichern = self._einstellungen()
            daten = laden()
            daten = daten if isinstance(daten, dict) else {}
            liste = [x for x in daten.get("zurueckgenommen", []) if isinstance(x, dict)]
            liste.append({"t": jetzt(), "grund": grund, "text": text[:300], "anzahl": anzahl})
            daten["zurueckgenommen"] = liste[-200:]
            speichern(daten)
        except Exception:
            pass

    def _fassung_veralten(self, e):
        self.s.db.execute("UPDATE eintrag SET vorher = status, status = ? WHERE fassung = ?", (VERALTET, e["fassung"]))

    def _wieder_gueltig(self, ziel):
        """[TE] ab 1.28: was eine zurückgenommene Entscheidung „veraltet“ gemacht hatte, gilt wieder - als neuer
        Zustand (nichts überschreiben, Box-B1). Liefert die Wirkungen."""
        s = self.s
        b = s.beziehung(ziel)
        if b is not None:
            neuester = s.beziehung_aktuell(kennung_von(b))
            if b["status"] == VERALTET and (neuester is None or neuester["status"] in GILT_NICHT):
                status = b["vorher"] if b["vorher"] in (BESTAETIGT, VERMUTET) else BESTAETIGT
                return [(s.neue_beziehung(b["von"], b["typ"], b["nach"], status, b["quelle"], [b["id"]],
                                          bedingung_von(b), kennung=kennung_von(b)), ERGAENZT)]
            return []
        fassungen = s.fassungen(ziel)
        if fassungen and s.aktuell(ziel) is None:
            f = fassungen[-1]
            status = f["vorher"] if f["vorher"] in STATUS_WERTE and f["vorher"] != VERALTET else BESTAETIGT
            s.neu(f["bezeichnung"], f["typ"], json.loads(f["inhalt"]), status, f["quelle"],
                  entstanden_aus=[f["fassung"]], eid=ziel)
            return [(ziel, ERGAENZT)]
        return []

    def _gespeichert_zuruecknehmen(self, r, grund):
        """[TE] ab 1.28 (A2): was bei dieser Entscheidung entstanden ist, wird „veraltet“ (bleibt sichtbar); was sie
        veraltet gemacht hatte, gilt wieder. Ein Beleg hält Grund und Zeitpunkt fest. Liefert (ok, meldung)."""
        s = self.s
        zaehler = {"b": 0, "e": 0, "wieder": 0}

        def speichern():
            self._kein_protokoll = True
            self.beleg_text = [f"{grund}: {r.get('text', '')}"]
            wirkungen = []
            alt = s.db.execute("SELECT ziel, art FROM wirkung WHERE beleg = ?", (r["beleg"],)).fetchall()
            for b in s.db.execute("SELECT * FROM beziehung WHERE rowid > ? AND rowid <= ? ORDER BY rowid",
                                  (r["bis_b"], r["bis_b2"])).fetchall():
                if b["status"] not in GILT_NICHT:
                    s.veralten(b)
                    wirkungen.append((b["id"], MACHT_VERALTET))
                    zaehler["b"] += 1
            for e in s.db.execute("SELECT * FROM eintrag WHERE rowid > ? AND rowid <= ? ORDER BY rowid",
                                  (r["bis_e"], r["bis_e2"])).fetchall():
                if e["status"] == VERALTET:
                    continue
                self._fassung_veralten(e)
                wirkungen.append((e["id"], MACHT_VERALTET))
                vorher = [s.db.execute("SELECT * FROM eintrag WHERE fassung = ?", (f,)).fetchone()
                          for f in json.loads(e["entstanden_aus"] or "[]")]
                vorher = [v for v in vorher if v is not None and v["id"] == e["id"]]
                if vorher and s.aktuell(e["id"]) is None:      # neue Fassung zurück: die alte gilt wieder
                    v = vorher[0]
                    status = v["vorher"] if v["vorher"] in STATUS_WERTE and v["vorher"] != VERALTET else BESTAETIGT
                    s.neu(v["bezeichnung"], v["typ"], json.loads(v["inhalt"]), status, v["quelle"],
                          entstanden_aus=[e["fassung"]], eid=e["id"])
                    wirkungen.append((e["id"], ERGAENZT))
                    zaehler["wieder"] += 1
                else:
                    zaehler["e"] += 1
                    for b in s.beziehungen(von=e["id"], typen=[BEREICH]):   # sein Bereich gilt mit ihm nicht mehr
                        s.veralten(b)
                        wirkungen.append((b["id"], MACHT_VERALTET))
            for z in alt:
                if z["art"] == MACHT_VERALTET:
                    neu = self._wieder_gueltig(z["ziel"])
                    zaehler["wieder"] += len(neu)
                    wirkungen += neu
            s.db.execute("UPDATE beleg SET status = ? WHERE id = ?", (BELEG_VERWORFEN, r["beleg"]))
            return wirkungen, ""
        ok, meldung = self._ausfuehren(speichern)
        if not ok:
            return False, meldung
        teile = [f"{zaehler['b']} Beziehung{'en' if zaehler['b'] != 1 else ''}"] if zaehler["b"] else []
        teile += [f"{zaehler['e']} Eintr{'äge' if zaehler['e'] != 1 else 'ag'}"] if zaehler["e"] else []
        teile += [f"{zaehler['wieder']} wieder gültig"] if zaehler["wieder"] else []
        self._protokoll_zurueck(grund, r.get("text", ""), zaehler["b"] + zaehler["e"])
        return True, (f"Zurückgenommen: {r.get('text', '')}\n  " + (" · ".join(teile) or "nichts mehr gültig")
                      + " – als „veraltet“ markiert, nichts gelöscht (Grund und Zeitpunkt: zeige zurückgenommen).")

    def _ist_zurueck_satz(self, st):
        return any(r.match(st) for r in (LETZTE_ZURUECK, ALLES_ZURUECK, ZEIGE_ZURUECK))

    def _zurueck_satz(self, teil, st):
        """[TE] ab 1.28: feste Satzformen zum Zurücknehmen. Liefert die Antwort oder None (normal weiter)."""
        if LETZTE_ZURUECK.match(st):
            return self._letzte_zuruecknehmen(teil)
        m = ALLES_ZURUECK.match(st)
        if m:
            return self._alles_aus_zuruecknehmen(teil, m.group("datei"))
        if ZEIGE_ZURUECK.match(st):
            return self._zeige_zurueckgenommen()
        return None

    def _letzte_zuruecknehmen(self, teil):
        """[TE] ab 1.28 (A2): die letzte Entscheidung zurücknehmen - Gespeichertes wird „veraltet“, ein „nicht gut“
        wird aufgehoben; der Vorschlag steht wieder in der Prüfliste."""
        liste = self._entscheidungen()
        if not liste:
            return f"Es gibt keine Entscheidung, die ich zurücknehmen könnte. (Ich merke mir die letzten {ENTSCHEIDUNGEN_MAX}.)"
        r = liste[-1]
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "letzte Entscheidung zurücknehmen (feste Satzform)")
        if r.get("art") == "nicht gut":
            zurueck = self._pruef_zurueck(r.get("p", []))
            self._entscheidung_weg(r)
            self._protokoll_zurueck("„nicht gut“ zurückgenommen", r.get("text", ""), len(zurueck))
            if not zurueck:
                return "Zurückgenommen: " + r.get("text", "„nicht gut“") + " – die Vorschläge stehen schon wieder in der Prüfliste."
            return ("Zurückgenommen: " + r.get("text", "„nicht gut“") + "\nWieder in der Prüfliste: Nr. "
                    + self._nr_text([p["nr"] for p in zurueck]) + "  (zeige prüfliste)")
        ok, meldung = self._gespeichert_zuruecknehmen(r, "zurückgenommen (letzte Entscheidung)")
        if not ok:
            return meldung
        self._entscheidung_weg(r)
        zurueck = self._pruef_zurueck([r["p"]]) if r.get("p") else []
        return meldung + (f"\nDer Vorschlag steht wieder in der Prüfliste: Nr. {zurueck[0]['nr']}" if zurueck else "")

    def _alles_aus_zuruecknehmen(self, teil, datei):
        """[TE] ab 1.28 (A4): alles, was aus einer Datei (Eingang oder Text) gespeichert wurde, wird „veraltet“ -
        nichts gelöscht, Grund und Zeitpunkt bleiben (Box-B1). Vorher einmal fragen."""
        stamm = re.sub(r"\.txt$", "", datei.strip().strip("„“\"'"), flags=re.I)
        s = self.s
        marken = [f"{ORDNER_EINGANG}\\{stamm}.txt, Zeile ", f"{ORDNER_EINGANG}\\von-{stamm}.txt, Zeile ",
                  f"(aus Text „{stamm}“, Zeile "]
        belege = s.db.execute("SELECT * FROM beleg WHERE status = ? AND (instr(original, ?) > 0 OR instr(original, ?) > 0"
                              " OR instr(original, ?) > 0) ORDER BY rowid", [BELEG_GUELTIG] + marken).fetchall()
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "alles aus einer Datei zurücknehmen (feste Satzform)")
        gelten = set()
        for x in belege:
            for z in s.db.execute("SELECT ziel, art FROM wirkung WHERE beleg = ?", (x["id"],)).fetchall():
                b = s.beziehung(z["ziel"])
                if b is not None and z["art"] == ERGAENZT and b["status"] not in GILT_NICHT:
                    gelten.add(b["id"])
        if not gelten:
            return f"Aus „{stamm}“ gilt nichts (mehr) im Speicher – da gibt es nichts zurückzunehmen."
        quellen = {x["quelle"] for x in belege}
        zaehler = {"b": 0, "e": 0}

        def speichern():
            self.beleg_text = [f"zurückgenommen: alles aus {stamm}"]
            wirkungen, betroffen = [], set()
            for x in belege:
                for z in s.db.execute("SELECT ziel, art FROM wirkung WHERE beleg = ?", (x["id"],)).fetchall():
                    b = s.beziehung(z["ziel"])
                    if b is None:
                        continue
                    if z["art"] == ERGAENZT and b["status"] not in GILT_NICHT:
                        s.veralten(b)
                        wirkungen.append((b["id"], MACHT_VERALTET))
                        betroffen |= {b["von"], b["nach"]}
                        zaehler["b"] += 1
                    elif z["art"] == MACHT_VERALTET:
                        wirkungen += self._wieder_gueltig(b["id"])
                s.db.execute("UPDATE beleg SET status = ? WHERE id = ?", (BELEG_VERWORFEN, x["id"]))
            for eid in sorted(betroffen):       # Einträge dieser Quelle, an denen nichts mehr Gültiges hängt
                e = s.aktuell(eid)
                if e is None or e["typ"] in (INHABER_TYP, WORT_TYP, BEREICH_TYP, QUELLE_TYP) or e["quelle"] not in quellen:
                    continue
                if any(b["typ"] not in META for b in s.beziehungen(von=eid) + s.beziehungen(nach=eid)):
                    continue
                for b in s.beziehungen(von=eid, typen=[BEREICH]):
                    s.veralten(b)
                    wirkungen.append((b["id"], MACHT_VERALTET))
                self._fassung_veralten(e)
                wirkungen.append((eid, MACHT_VERALTET))
                zaehler["e"] += 1
            return wirkungen, (f"Zurückgenommen: alles aus „{stamm}“ – {zaehler['b']} Beziehungen, {zaehler['e']} "
                               "Einträge als „veraltet“ markiert, nichts gelöscht.")
        text = (f"Aus „{stamm}“ gelten {len(gelten)} Beziehung{'en' if len(gelten) != 1 else ''} "
                f"({len(belege)} Speicherung{'en' if len(belege) != 1 else ''}).\n"
                "Alles als „veraltet“ markieren? Nichts wird gelöscht – Grund und Zeitpunkt bleiben sichtbar "
                "(zeige zurückgenommen).")
        return self._bestaetigen(text, self._alles_mit_protokoll(speichern, stamm, zaehler), frage="Zurücknehmen?")

    def _alles_mit_protokoll(self, speichern, stamm, zaehler):
        def ausfuehren():
            ergebnis = speichern()
            self._protokoll_zurueck(f"alles aus {stamm} zurückgenommen", f"alles aus {stamm}",
                                    zaehler["b"] + zaehler["e"])
            return ergebnis
        return ausfuehren

    def _zeige_zurueckgenommen(self):
        daten = self._einstellungen()[0]()
        liste = [x for x in (daten.get("zurueckgenommen", []) if isinstance(daten, dict) else []) if isinstance(x, dict)]
        if not liste:
            return "Zurückgenommen wurde noch nichts."
        zeilen = ["Zurückgenommen (neueste zuerst) – nichts davon ist gelöscht, es steht als „veraltet“ im Speicher:"]
        for x in reversed(liste[-30:]):
            zeilen.append(f"  {kurzzeit(x.get('t', ''))}  {x.get('grund', '')}: {x.get('text', '')}"
                          + (f"  ({x['anzahl']})" if x.get("anzahl") else ""))
        return "\n".join(zeilen)

    def _eingang_gleicher_name(self, z, k):
        """[TE] ab 1.28 (A7): exakt gleicher Name UND aus derselben Eingang-Datei -> derselbe Eintrag, ohne Frage."""
        f = getattr(self, "_freigabe", None)
        e = z.get("e")
        if f is None or e is None or e["bezeichnung"] not in k.get("werte", []):
            return False
        marke = f"{ORDNER_EINGANG}\\{f['datei']}, Zeile "
        ids = [b["id"] for b in self.s.beziehungen(von=e["id"]) + self.s.beziehungen(nach=e["id"])]
        return any(marke in (x["original"] or "") for x in self.s.belege(ids))

    # ---------------------- Entscheidungs-Tresen (ab 1.28) ----------------------
    def _lauf_setzen(self, p):
        if any(isinstance(s, tuple) and s and s[0] == "pruef_weiter" for s in self.schlange):
            return                              # einzeln: die Stelle steht schon in der Rückfrage
        liste = (self._pruef_bilanz or {}).get("liste") or []
        self._lauf = (liste.index(p["nr"]) + 1, len(liste), p["datei"]) if p["nr"] in liste else None

    def _lauf_stelle(self):
        w = self.wartet
        if w is not None and w.get("art") == "pruef_einzeln":
            return w.get("pos"), w.get("gesamt"), w.get("datei")
        lauf = getattr(self, "_lauf", None)
        return lauf if lauf and self._im_pruef_lauf() else None

    def tresen(self):
        """[TE] ab 1.28: Inhalt des Entscheidungs-Tresens im Fenster - offene Frage, Knöpfe, „Satz x von y“."""
        if self.wartet is None:
            return None
        kopf = "ENTSCHEIDUNG"
        stelle = self._lauf_stelle()
        if stelle and stelle[0] and stelle[1]:
            kopf += f" · Satz {stelle[0]} von {stelle[1]}" + (f" · {text_anzeige(stelle[2])}" if stelle[2] else "")
        frage = [z for z in (getattr(self, "_letzte_frage", "") or "").split("\n") if z.strip()][-5:]
        knoepfe = [k for k in self.antwortknoepfe() if k.lower() not in ("abbrechen", "stopp")]
        hinweis = self._tresen_hinweis()       # [TE] ab 1.29: woher der Bereich kommt, warum ein Vorschlag passt
        anteil = (stelle[0] / stelle[1]) if stelle and stelle[0] and stelle[1] else None
        return {"kopf": kopf, "frage": "\n".join(frage), "knoepfe": knoepfe, "hinweis": hinweis, "anteil": anteil}

    def _tresen_hinweis(self):
        """[TE] ab 1.29: Zeile im Tresen - bei einem Eingang-Vorschlag, von welchem Knotenpunkt der Bereich kommt;
        bei einem Vorschlag zu einem Knotenpunkt, warum er passt."""
        try:
            w = self.wartet or {}
            key = w.get("key") if w.get("art") == "pruef_einzeln" else (getattr(self, "_freigabe", None) or {}).get("key")
            if not key:
                return None
            p = next((x for x in self._lern_laden()["pruef"] if x["key"] == key), None)
            if p is None:
                return None
            if p.get("knoten"):
                return f"Vorschlag von {KI_NAME} · hängt dann an ◉ {p['knoten']} · warum: {p.get('warum', '')}"
            wer = (f"Vorschlag von {p.get('ki') or self._ki_name(p['datei'])}" if p.get("eingang")
                   else f"aus Text „{text_anzeige(p['datei'])}“")
            return wer + self._bereich_hinweis(p["satz"])
        except Exception:
            return None

    def _bereich_hinweis(self, satz):
        m = QUELLE_SATZ.search(satz)
        rest = (satz[:m.start()] + m.group("ende")).strip() if m else satz
        a = self.v.verstehe(rest)
        if not a or a.get("art") != "aussage":
            return ""
        karte = self.bereich_karte()
        if a.get("wort") in BAUM_WOERTER:
            for wert in a.get("werte", []):
                treffer = self._knoten_kandidaten(wert)
                info = karte.get(treffer[0]["id"]) if len(treffer) == 1 else None
                if info and info.get("bereiche"):
                    u = self.f.punkt_name(info["ursprung"]) if info.get("ursprung") else wert
                    return f" · hängt an ◉ {u} → Bereich {', '.join(info['bereiche'])} (vom Knotenpunkt)"
        treffer = self._knoten_kandidaten(a.get("von", ""))
        info = karte.get(treffer[0]["id"]) if len(treffer) == 1 else None
        if info and info.get("bereiche"):
            u = self.f.punkt_name(info["ursprung"]) if info.get("ursprung") else a["von"]
            return f" · hängt an ◉ {u} → Bereich {', '.join(info['bereiche'])}" + (
                "" if info.get("woher") == "eigener Bereich" else " (vom Knotenpunkt)")
        return ""

    def zuruecknehmen_moeglich(self):
        try:
            return bool(self._entscheidungen())
        except Exception:
            return False

    # ---------------------- Knotenpunkte, Bereich am Knotenpunkt, Zusammenziehen (ab 1.29, Bauauftrag Teil B) ----------------------
    def _baum_kinder(self, eid):
        """[TE] ab 1.29: was direkt an eid hängt (Box in Box: „gehört zu“, „ist ein“) - [(kind_id, beziehung)]."""
        return [(b["von"], b) for b in self.s.beziehungen(nach=eid, typen=BAUM_WOERTER) if b["von"] != eid]

    def _baum_eltern(self, eid):
        return [(b["nach"], b) for b in self.s.beziehungen(von=eid, typen=BAUM_WOERTER) if b["nach"] != eid]

    def _haengt_daran(self, eid):
        """[TE] ab 1.29 (B1.6): alles, was an eid hängt - auch über Umwege (Box in Box). Kreise: dort STOPP.
        Liefert {id: tiefe} (ohne eid selbst)."""
        tiefe, offen = {eid: 0}, [eid]
        while offen:
            k = offen.pop(0)
            for kind, b in self._baum_kinder(k):
                if kind not in tiefe:
                    tiefe[kind] = tiefe[k] + 1
                    offen.append(kind)
        tiefe.pop(eid, None)
        return tiefe

    def _kreis_neu(self, k):
        """[TE] ab 1.29 (B1.5): Würde „A gehört zu B“ / „A ist ein B“ einen Kreis schließen (B steckt schon in A)?
        Dann zeigen und STOPP - nichts speichern (Grundregel 9). Liefert die Meldung oder None."""
        if k.get("kanon") not in BAUM_WOERTER or k.get("von_e") is None:
            return None
        von = k["von_e"]["id"]
        kanten = {}
        for b in self.s.beziehungen(typen=BAUM_WOERTER):
            kanten.setdefault(b["von"], []).append(b["nach"])
        for z in k.get("ziele", []):
            if z.get("e") is None:
                continue
            weg = self._kreis_weg(kanten, z["e"]["id"], von)
            if not weg:
                continue
            schritte = [f"{self.f.punkt_name(x)} {EINGEBAUT.get(self._baum_wort(x, y), 'gehört zu')} {self.f.punkt_name(y)}"
                        for x, y in zip(weg, weg[1:])]
            neu = f"{self._von_name(k)} {EINGEBAUT[k['kanon']]} {self.f.name(z['e'])}"
            self._schritt("Prüfung", "Kreis (Box in sich selbst) – STOPP, nichts gespeichert")
            return ("STOPP – das wäre ein Kreis (Box in sich selbst):\n  "
                    + " · ".join(schritte + [f"und neu: {neu}"])
                    + "\nDas speichere ich nicht (Grundregel 9: Ziel erreicht – STOPP). Du entscheidest, welche "
                      "Verbindung nicht stimmt.")
        return None

    def _baum_wort(self, von, nach):
        for b in self.s.beziehungen(von=von, nach=nach, typen=BAUM_WOERTER):
            return b["typ"]
        return GEHOERT_ZU

    # ---- Knotenpunkte links: nur eine Anzeige-Auswahl (in den Einstellungen), im Netz ändert sich nichts ----
    def _knoten_liste(self):
        daten = self._einstellungen()[0]()
        liste = daten.get("knotenpunkte") if isinstance(daten, dict) else None
        return [dict(k) for k in liste if isinstance(k, dict) and k.get("name")] if isinstance(liste, list) else []

    def _knoten_sichern(self, liste):
        laden, speichern = self._einstellungen()
        daten = laden()
        daten = daten if isinstance(daten, dict) else {}
        daten["knotenpunkte"] = liste
        speichern(daten)

    def _knoten_kandidaten(self, name):
        """Einträge mit genau diesem Namen - Quellen-Einträge nur, wenn es sonst keinen gibt."""
        n = re.sub(r"\s+", " ", (name or "").strip().strip("„“\"'")).lower()
        treffer = [e for e in self.s.aktuelle(ohne=self.NICHT_IM_NETZ) if e["bezeichnung"].lower() == n
                   and not (e["typ"] == INHABER_TYP and e["bezeichnung"] == INHABER_PLATZHALTER)]
        ohne_quelle = [e for e in treffer if e["typ"] != QUELLE_TYP]
        return ohne_quelle or treffer

    def _knoten_eintrag(self, k):
        """Eintrag eines Knotenpunkts: über die gemerkte id, sonst über den Namen (genau einer)."""
        if k.get("id"):
            e = self.s.aktuell(k["id"])
            if e is not None:
                return e
        treffer = self._knoten_kandidaten(k["name"])
        return treffer[0] if len(treffer) == 1 else None

    def _knoten_finden(self, name):
        """Für „zeige X links“ und Co.: (eintrag oder None, meldung oder None) - nicht raten."""
        treffer = self._knoten_kandidaten(name)
        if not treffer:
            treffer = [e for e in self.a.finde(name) if e is not None and e["typ"] not in self.NICHT_IM_NETZ]
        if len(treffer) > 1:
            return None, self._mehrdeutig(name, treffer)
        return (treffer[0] if treffer else None), None

    def knotenpunkte(self):
        """[TE] ab 1.29 (B1): deine Knotenpunkte links, in deiner Reihenfolge. Liefert je Punkt ein dict
        (siehe _knoten_punkt) - auch für Knotenpunkte, die im Netz noch nicht stehen (id None)."""
        karte = self.bereich_karte()
        vorschlaege = self._knoten_vorschlag_zahlen()
        ergebnis = []
        for k in self._knoten_liste():
            e = self._knoten_eintrag(k)
            if e is None:
                ergebnis.append({"id": None, "name": k["name"], "bereiche": [], "woher": "noch nicht im Netz",
                                 "widerspruch": None, "anzahl": 0, "hat_kinder": False, "auch": [],
                                 "vorschlaege": vorschlaege.get(k["name"].lower(), 0)})
                continue
            punkt = self._knoten_punkt(e["id"], None, karte)
            punkt["vorschlaege"] = vorschlaege.get(e["bezeichnung"].lower(), 0) + (
                vorschlaege.get(k["name"].lower(), 0) if k["name"].lower() != e["bezeichnung"].lower() else 0)
            ergebnis.append(punkt)
        return ergebnis

    def knoten_kinder(self, eid, pfad=()):
        """[TE] ab 1.29 (B1.3): was an eid hängt - für das Aufklappen links. Zuerst Box in Box („gehört zu“,
        „ist ein“ - aufklappbar), danach alles, was sonst direkt damit verbunden ist (beide Richtungen, jedes
        Beziehungswort, z. B. „Herr Müller – Arbeitgeber“; nicht weiter aufklappbar, sonst hinge das ganze Netz
        daran). pfad = Ids darüber (Kreise: ein Punkt, der schon darüber steht, wird nicht noch einmal aufgeklappt)."""
        karte = self.bereich_karte()
        kinder = []
        for kind, b in self._baum_kinder(eid):
            if self.s.aktuell(kind) is None or any(x["id"] == kind for x in kinder):
                continue
            p = self._knoten_punkt(kind, eid, karte)
            if kind in pfad:
                p["hat_kinder"], p["kreis"] = False, True
            kinder.append(p)
        kinder.sort(key=lambda p: p["name"].lower())
        daran, direkt, werte = self._knoten_umfeld(eid)
        verbunden = []
        for aid, n in direkt.items():
            if aid in pfad:
                continue
            e = self.s.aktuell(aid)
            info = karte.get(aid) or {}
            verbunden.append({"id": aid if e is not None else None, "name": self.f.name(e) if e is not None
                              else self.f.punkt_name(aid), "bereiche": list(info.get("bereiche", [])),
                              "woher": info.get("woher"), "widerspruch": None, "anzahl": 0, "hat_kinder": False,
                              "auch": [], "typ": e["typ"] if e is not None else None,
                              "verbunden": self.f.wort(n["wort"]) + (" →" if n["richtung"] == "vor" else " ←")})
        return kinder + sorted(verbunden, key=lambda p: p["name"].lower())

    def _knoten_umfeld(self, eid):
        """[TE] ab 1.29: alles um einen Knotenpunkt - (daran {id: tiefe} Box in Box durch alle Ebenen,
        direkt {id: nachbar} = sonst direkt verbunden in beide Richtungen mit jedem Beziehungswort (ohne die Box
        darüber), werte {ids} = Werte der Einträge darin)."""
        daran = self._haengt_daran(eid)
        direkt = {}
        for n in self.a.nachbarn(eid):
            if n["wort"] in BAUM_WOERTER and n["richtung"] == "vor":
                continue                        # „GroTeck gehört zu Dennis“: Dennis ist die Box darüber
            aid = n["anderer"]
            if aid == eid or aid in daran or aid in direkt:
                continue
            partner = self.s.aktuell(aid)
            if partner is not None and partner["typ"] in self.NICHT_IM_NETZ:
                continue
            direkt[aid] = n
        werte = set()
        for i in daran:
            for b in self.s.beziehungen(von=i):
                if b["typ"] not in META and b["typ"] not in BAUM_WOERTER:
                    werte.add(b["nach"])
        return daran, direkt, werte - set(daran) - set(direkt) - {eid}

    def _knoten_punkt(self, eid, eltern, karte):
        e = self.s.aktuell(eid)
        info = karte.get(eid) or {}
        auch = [self.f.punkt_name(p) for p, b in self._baum_eltern(eid) if p != eltern]
        daran, direkt, werte = self._knoten_umfeld(eid)
        return {"id": eid, "name": self.f.name(e) if e is not None else self.f.punkt_name(eid),
                "bereiche": list(info.get("bereiche", [])), "woher": info.get("woher"),
                "widerspruch": info.get("widerspruch"), "anzahl": len(daran) + len(direkt),
                "hat_kinder": bool(daran or direkt), "auch": auch if eltern is not None else [],
                "typ": e["typ"] if e is not None else None}

    def knoten_reihenfolge(self, namen):
        """[TE] ab 1.29: Reihenfolge / Auswahl aus dem Fenster „✎ ändern“ (nur Anzeige)."""
        alt = {k["name"].lower(): k for k in self._knoten_liste()}
        neu = []
        for n in namen:
            k = alt.get(n.lower())
            if k is None:
                e, meldung = self._knoten_finden(n)
                k = {"name": e["bezeichnung"] if e else n.strip(), "id": e["id"] if e else None}
            if k["name"].lower() not in {x["name"].lower() for x in neu}:
                neu.append(k)
        self._knoten_sichern(neu)
        return neu

    def _knoten_vorschlag_zahlen(self):
        zahlen = {}
        for p in self.pruefliste():
            if p.get("knoten"):
                zahlen[p["knoten"].lower()] = zahlen.get(p["knoten"].lower(), 0) + 1
        return zahlen

    # ---- Bereich am Knotenpunkt (B3): Vererbung nach unten, nie lockerer, Widerspruch zeigen ----
    @staticmethod
    def _offenheit(bereiche):
        return max((OFFENHEIT.get(b, 0) for b in bereiche), default=-1)

    def bereich_karte(self):
        """[TE] ab 1.29 (B3): wirksamer Bereich jedes Eintrags - eigener Bereich, sonst vom Knotenpunkt darüber
        geerbt (Box in Box, durch alle Ebenen), sonst als Wert eines Eintrags mit Bereich. Ein Unterknoten darf
        strenger sein als der Knoten darüber, nie lockerer; verschiedene Bereiche = Widerspruch, bis zu deiner
        Entscheidung gilt der strengere. Nur lesen (nichts wird kopiert - nur Bezüge).
        Liefert {id: {"bereiche", "woher", "ursprung", "widerspruch", "eigen"}}."""
        s = self.s
        stand = tuple(s.db.execute("SELECT COALESCE(MAX(rowid), 0), COUNT(*) FROM beziehung WHERE status NOT IN (?, ?)",
                                   GILT_NICHT).fetchone()) + tuple(
            s.db.execute("SELECT COALESCE(MAX(rowid), 0), COUNT(*) FROM eintrag WHERE status != ?", (VERALTET,)).fetchone())
        links = {k.get("id") for k in self._knoten_liste() if k.get("id")}
        stand += tuple(sorted(links))
        alt = getattr(self, "_bereich_karte_stand", None)
        if alt is not None and alt[0] == stand:
            return alt[1]
        namen = {e["id"]: e["bezeichnung"] for e in s.aktuelle(nur=BEREICH_TYP)}
        eintraege = {e["id"]: e for e in s.aktuelle(ohne=self.NICHT_IM_NETZ)}
        eigen, eltern, werte_von = {}, {}, {}
        for b in s.beziehungen():
            if b["typ"] == BEREICH:
                if b["nach"] in namen:
                    eigen.setdefault(b["von"], set()).add(namen[b["nach"]])
            elif b["typ"] in BAUM_WOERTER:
                if b["von"] != b["nach"]:
                    eltern.setdefault(b["von"], []).append(b["nach"])
            elif b["typ"] not in META:
                werte_von.setdefault(b["nach"], []).append(b["von"])
        name = lambda i: eintraege[i]["bezeichnung"] if i in eintraege else self.f.punkt_name(i)  # noqa: E731
        zeige = lambda menge: ", ".join(menge)  # noqa: E731
        karte = {}

        def baum(x, unterwegs):
            if x in karte:
                return karte[x]
            if x in unterwegs:                  # Kreis: hier STOPP (Grundregel 9)
                return None
            unterwegs.add(x)
            geerbt = []
            for p in dict.fromkeys(eltern.get(x, [])):
                info = baum(p, unterwegs)
                if info and info["bereiche"]:
                    geerbt.append((p, info))
            unterwegs.discard(x)
            own = [b for b in BEREICHE if b in eigen.get(x, set())]
            info = {"bereiche": [], "woher": None, "ursprung": None, "widerspruch": None, "eigen": own}
            strengst = min(geerbt, key=lambda g: (self._offenheit(g[1]["bereiche"]), len(g[1]["bereiche"]))) if geerbt else None
            if own:
                info.update(bereiche=own, woher="eigener Bereich", ursprung=x)
                if strengst and self._offenheit(own) > self._offenheit(strengst[1]["bereiche"]):
                    info.update(bereiche=list(strengst[1]["bereiche"]), ursprung=strengst[1]["ursprung"],
                                woher=f"strenger von {name(strengst[0])} (eigener: {zeige(own)})",
                                widerspruch=(f"{name(x)} ist {zeige(own)} – steckt aber in {name(strengst[0])} "
                                             f"({zeige(strengst[1]['bereiche'])}): lockerer als die Box darüber. "
                                             f"Bis du entscheidest, gilt {zeige(strengst[1]['bereiche'])}."))
            elif strengst:
                u = strengst[1]["ursprung"]
                info.update(bereiche=list(strengst[1]["bereiche"]), ursprung=u,
                            woher=f"vom Knotenpunkt {name(u)}" + (f" (über {name(strengst[0])})" if strengst[0] != u else ""))
                verschieden = {tuple(g[1]["bereiche"]) for g in geerbt}
                if len(verschieden) > 1:
                    info["widerspruch"] = (f"{name(x)} hängt an " + " und ".join(
                        f"{name(p)} ({zeige(i['bereiche'])})" for p, i in geerbt)
                        + f" – verschiedene Bereiche. Bis du entscheidest, gilt {zeige(strengst[1]['bereiche'])}.")
            karte[x] = info
            return info
        for x in eintraege:
            baum(x, set())
        hat_kinder = {p for kinder in eltern.values() for p in kinder}
        raus = {b for kinder in werte_von.values() for b in kinder}

        def box(q):                             # Wert-Bereich nur von einer Box: Knotenpunkt oder etwas darin
            w = karte[q]["woher"] or ""
            return w.startswith("vom Knotenpunkt") or q in hat_kinder or q in links
        for x, info in karte.items():           # reine Werte ohne eigenen Bereich: wie ihr Eintrag in der Box
            if info["bereiche"] or eintraege[x]["typ"] in self.OHNE_BEREICH or x in raus or x in eltern:
                continue
            quellen = [(q, karte[q]) for q in werte_von.get(x, []) if q in karte and karte[q]["bereiche"]
                       and karte[q]["woher"] and not karte[q]["woher"].startswith("als Wert") and box(q)]
            if quellen:
                q, qi = min(quellen, key=lambda g: (self._offenheit(g[1]["bereiche"]), len(g[1]["bereiche"])))
                info.update(bereiche=list(qi["bereiche"]), ursprung=qi["ursprung"], woher=f"als Wert von {name(q)}")
        self._bereich_karte_stand = (stand, karte)
        return karte

    def bereich_wirksam(self, eid):
        """[TE] ab 1.29: der Bereich, der für eid gilt (eigener oder geerbt) - [] = keiner (gilt nicht als öffentlich)."""
        try:
            return list((self.bereich_karte().get(eid) or {}).get("bereiche", []))
        except Exception:
            return self.bereiche_von(eid)

    def widersprueche(self):
        """[TE] ab 1.29 (B3.4 + B1.5): Bereichs-Widersprüche und Kreise - zeigen, nicht entscheiden."""
        karte = self.bereich_karte()
        alt = getattr(self, "_widerspruch_stand", None)
        if alt is not None and alt[0] == self._bereich_karte_stand[0]:
            return list(alt[1])
        liste = [(i, info["widerspruch"]) for i, info in karte.items() if info.get("widerspruch")]
        zeilen = [text for i, text in sorted(liste, key=lambda x: x[1].lower())]
        kanten = {}
        for b in self.s.beziehungen(typen=BAUM_WOERTER):
            kanten.setdefault(b["von"], []).append(b["nach"])
        gesehen = set()
        for a, ziele in kanten.items():
            for z in ziele:
                weg = self._kreis_weg(kanten, z, a)
                if weg and frozenset(weg) not in gesehen:
                    gesehen.add(frozenset(weg))
                    weg = weg + [weg[0]]
                    zeilen.append("Kreis: " + " · ".join(f"{self.f.punkt_name(x)} {EINGEBAUT.get(self._baum_wort(x, y))} "
                                                         f"{self.f.punkt_name(y)}" for x, y in zip(weg, weg[1:]))
                                  + " – ich erkenne ihn und höre dort auf (STOPP).")
        self._widerspruch_stand = (self._bereich_karte_stand[0], list(zeilen))
        return zeilen

    def _geerbt_zeile(self, ids):
        """[TE] ab 1.29: „12 neue Einträge haben den Bereich vom Knotenpunkt: Box-1 → Arbeit“ - keine Frage nötig."""
        karte = self.bereich_karte()
        gruppen = {}
        for i in ids:
            info = karte.get(i) or {}
            if info.get("bereiche") and info.get("woher") != "eigener Bereich":
                schluessel = (self.f.punkt_name(info["ursprung"]) if info.get("ursprung") else "?",
                              ", ".join(info["bereiche"]))
                gruppen[schluessel] = gruppen.get(schluessel, 0) + 1
        if not gruppen:
            return []
        teile = [f"{u} → {b} ({n})" for (u, b), n in sorted(gruppen.items())]
        n = sum(gruppen.values())
        return [f"Bereich vom Knotenpunkt – ohne Frage: {' · '.join(teile)}"
                + (f"  ({n} neue Einträge)" if n > 1 else "")]

    def _bereich_setzen_satz(self, teil, name, wort):
        """„Bereich von Box-1: Arbeit“ - wie der Haken im Fenster (deine Entscheidung, sofort)."""
        rest = re.sub(r"\b(?:privat|arbeit|(?:ö|oe)ffentlich|und|alle|drei|keiner|kein|nichts)\b|[,+/&.!]", " ",
                      wort.lower()).strip()
        if rest:
            return None
        gewaehlt = [] if re.search(r"\b(?:keiner|kein|nichts)\b", wort.lower()) else self._bereiche_aus(wort)
        e, meldung = self._knoten_finden(name)
        if meldung:
            return meldung
        if e is None:
            return f"„{name.strip()}“ steht nicht im Speicher."
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Bereich festlegen (feste Satzform)")
        antwort = self.bereiche_setzen(e["id"], gewaehlt)
        info = self.bereich_karte().get(e["id"]) or {}
        unten = len(self._haengt_daran(e["id"]))
        zeilen = [antwort]
        if unten:
            zeilen.append(f"  Das gilt auch für alles darunter ({unten}), solange dort nichts Strengeres steht.")
        if info.get("widerspruch"):
            zeilen.append("  ⚠ " + info["widerspruch"])
        return "\n".join(zeilen)

    # ---- Befehle zu Knotenpunkten (alles, was ein Knopf kann, geht auch als Satz - B6) ----
    def _ist_knoten_satz(self, st):
        if any(r.match(st) for r in (KNOTEN_WEG, KNOTEN_NEU, KNOTEN_LINKS, KNOTEN_SCHIEBEN, KNOTEN_DARAN, KNOTEN_SUCHEN,
                                     WIDERSPRUECHE_ZEIGEN, PROTOKOLL_ZEIGEN, PROTOKOLL_ZURUECK, VERBINDE_SATZ,
                                     DOPPELT_SATZ)):
            return True
        m = BEREICH_SETZEN.match(st)
        return bool(m) and not re.sub(r"\b(?:privat|arbeit|(?:ö|oe)ffentlich|und|alle|drei|keiner|kein|nichts)\b|[,+/&.!]",
                                      " ", m.group("b").lower()).strip()

    def _knoten_satz(self, teil, st):
        """[TE] ab 1.29: feste Satzformen für Knotenpunkte, Bereich, Widersprüche und Protokoll.
        Liefert die Antwort oder None (normal weiter)."""
        m = KNOTEN_WEG.match(st)
        if m:
            return self._knoten_weg(m.group("name") or m.group("name2"))
        m = KNOTEN_SCHIEBEN.match(st)
        if m:
            return self._knoten_schieben(m.group("name"), m.group("wohin").lower())
        m = KNOTEN_NEU.match(st) or KNOTEN_LINKS.match(st)
        if m:
            return self._knoten_dazu(teil, m.group("name"))
        m = KNOTEN_DARAN.match(st)
        if m:
            return self._knoten_daran(teil, m.group("name"))
        m = VERBINDE_SATZ.match(st)
        if m:
            return self._verbinde_satz(teil, m.group("was"), m.group("ziel"))
        if DOPPELT_SATZ.match(st):
            return self._doppelt_start(teil)
        m = KNOTEN_SUCHEN.match(st)
        if m:
            return self._knoten_suchen(teil, m.group("name") or m.group("name2"))
        if WIDERSPRUECHE_ZEIGEN.match(st):
            zeilen = self.widersprueche()
            if not zeilen:
                return "Keine Widersprüche – Bereiche und Box in Box passen zusammen."
            return ("⚠ Widersprüche (ich zeige, du entscheidest – z. B. „Bereich von … : privat“):\n"
                    + "\n".join(f"  - {z}" for z in zeilen))
        m = PROTOKOLL_ZURUECK.match(st)
        if m:
            return self._protokoll_zurueck_nr(teil, int(m.group("nr")))
        m = PROTOKOLL_ZEIGEN.match(st)
        if m:
            return self._zeige_protokoll(m.group("filter"))
        m = BEREICH_SETZEN.match(st)
        if m:
            return self._bereich_setzen_satz(teil, m.group("name"), m.group("b"))
        return None

    def _knoten_dazu(self, teil, name):
        name = re.sub(r"\s+", " ", (name or "").strip().strip("„“\"'"))
        name = re.sub(r"^(?:den|die|das|dem|der)\s+", "", name, flags=re.I)
        if not name:
            return "Welcher Knotenpunkt? Sag z. B.: zeige Box-1 links  ·  neuer Knotenpunkt Buch"
        e, meldung = self._knoten_finden(name)
        if meldung:
            return meldung
        liste = self._knoten_liste()
        anzeige = e["bezeichnung"] if e is not None else name
        if any(k["name"].lower() == anzeige.lower() or (e is not None and k.get("id") == e["id"]) for k in liste):
            return f"„{anzeige}“ steht schon links bei deinen Knotenpunkten."
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Knotenpunkt links anzeigen (feste Satzform) – nur Anzeige, im Netz ändert sich nichts")
        liste.append({"name": anzeige, "id": e["id"] if e is not None else None})
        self._knoten_sichern(liste)
        if e is not None:
            info = self.bereich_karte().get(e["id"]) or {}
            unten = len(self._haengt_daran(e["id"]))
            zeilen = [f"◉ „{anzeige}“ steht jetzt links bei deinen Knotenpunkten (nur Anzeige – im Netz ändert sich nichts)."
                      + (f" Daran hängen {unten}." if unten else ""),
                      f"  Bereich: {', '.join(info['bereiche'])} ({info.get('woher')})" if info.get("bereiche")
                      else "  Bereich: keiner – festlegen mit: Bereich von " + anzeige + ": Arbeit  (gilt dann für alles darunter)"]
        else:
            zeilen = [f"◉ „{anzeige}“ steht jetzt links als neuer Knotenpunkt.",
                      "  Im Netz entsteht er, sobald etwas dazugehört (Ohne 2 keine 3) – mit deinem ersten „gut“ zu einem "
                      "Vorschlag oder einem Satz wie: Kapitel 1 gehört zu " + anzeige + "."]
        zeilen.append(self._knoten_vorschlagen(e, anzeige))
        return "\n".join(z for z in zeilen if z)

    def _knoten_weg(self, name):
        name = re.sub(r"\s+", " ", (name or "").strip().strip("„“\"'"))
        liste = self._knoten_liste()
        e, meldung = self._knoten_finden(name)
        rest = [k for k in liste if k["name"].lower() != name.lower() and not (e is not None and k.get("id") == e["id"])]
        if len(rest) == len(liste):
            return f"„{name}“ steht nicht links bei deinen Knotenpunkten."
        self._knoten_sichern(rest)
        if getattr(self, "markiert", None) and (self.markiert.get("name", "").lower() == name.lower()
                                                 or (e is not None and self.markiert.get("id") == e["id"])):
            self.markiert = None
        return f"„{name}“ steht nicht mehr links – im Netz ändert sich nichts (alle Verbindungen bleiben)."

    def _knoten_schieben(self, name, wohin):
        liste = self._knoten_liste()
        e, meldung = self._knoten_finden(name)
        nr = next((i for i, k in enumerate(liste) if k["name"].lower() == name.strip().lower()
                   or (e is not None and k.get("id") == e["id"])), None)
        if nr is None:
            return f"„{name.strip()}“ steht nicht links bei deinen Knotenpunkten."
        k = liste.pop(nr)
        liste.insert(0 if wohin == "oben" else len(liste), k)
        self._knoten_sichern(liste)
        return f"„{k['name']}“ steht jetzt links ganz {wohin}."

    def _knoten_daran(self, teil, name):
        """[TE] ab 1.29 (B1.6): alles, was an einem Knotenpunkt hängt (auch über Umwege) - und im Universum markieren."""
        e, meldung = self._knoten_finden(name)
        if meldung:
            return meldung
        if e is None:
            k = next((k for k in self._knoten_liste() if k["name"].lower() == name.strip().strip("„“\"'").lower()), None)
            if k is not None:
                n = self._knoten_vorschlag_zahlen().get(k["name"].lower(), 0)
                return (f"An „{k['name']}“ hängt noch nichts – er steht erst links."
                        + (f" In der Prüfliste warten {n} Vorschläge dazu (zeige prüfliste)." if n else
                           f" Vorschläge suchen: suche passendes zu {k['name']}"))
            return f"„{name.strip()}“ steht nicht im Speicher."
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "Was hängt an … (feste Satzform) – nur lesen: Box in Box und alles direkt Verbundene")
        daran, direkt, werte = self._knoten_umfeld(e["id"])
        karte = self.bereich_karte()
        self.markiert = {"id": e["id"], "name": e["bezeichnung"], "ids": set(daran) | set(direkt) | werte | {e["id"]}}
        info = karte.get(e["id"]) or {}
        kopf = (f"◉ {self.f.name(e)}" + (f"  ({', '.join(info['bereiche'])} – {info.get('woher')})" if info.get("bereiche")
                                          else "  (ohne Bereich)"))
        teile = ([f"daran hängen {len(daran)}"] if daran else []) + ([f"direkt verbunden {len(direkt)}"] if direkt else []) \
            + ([f"dazu {len(werte)} Werte"] if werte else [])
        if not teile:
            return kopf + "\nDamit ist noch nichts verbunden. Verbinden: ⊕ links oder z. B. verbinde Kapitel 1 mit " \
                + e["bezeichnung"]
        zeilen = [kopf + " – " + ", ".join(teile) + ":"]
        gezeigt = set()

        def zweig(eid, tiefe, pfad):
            for kind, b in sorted(self._baum_kinder(eid), key=lambda x: self.f.punkt_name(x[0]).lower()):
                if len(zeilen) > KNOTEN_ZEILEN_MAX:
                    return
                if kind in pfad:
                    continue
                ki = karte.get(kind) or {}
                bereich = f"  [{', '.join(ki['bereiche'])}]" if ki.get("bereiche") and ki.get("woher") == "eigener Bereich" else ""
                warnung = "  ⚠" if ki.get("widerspruch") else ""
                schon = "  (siehe oben)" if kind in gezeigt else ""
                zeilen.append("  " + "  " * tiefe + f"{self.f.punkt_name(kind)}{bereich}{warnung}{schon}")
                if kind not in gezeigt:
                    gezeigt.add(kind)
                    zweig(kind, tiefe + 1, pfad | {kind})
        zweig(e["id"], 0, {e["id"]})
        if direkt:
            zeilen.append(f"  Direkt verbunden ({len(direkt)}):")
            for aid, n in sorted(direkt.items(), key=lambda x: self.f.punkt_name(x[0]).lower()):
                if len(zeilen) > KNOTEN_ZEILEN_MAX:
                    break
                zeilen.append(f"    {self.f.satz(n['b'], False)}")
        if len(zeilen) > KNOTEN_ZEILEN_MAX:
            zeilen.append(f"  … (mehr im Universum: anklicken)")
        zeilen.append("(Im Universum rechts leuchtet das jetzt orange: markiert " + e["bezeichnung"] + ")")
        return "\n".join(zeilen)

    # ---- von Hand verbinden (Dennis 04.10.2026: „ich klicke den Knotenpunkt an und verbinde, wie ich will“) ----
    def verbinden_kandidaten(self, eid):
        """[TE] ab 1.29: was sich mit einem Knotenpunkt verbinden lässt - alle Einträge im Netz außer ihm selbst, dem,
        was schon darin steckt, und dem, worin er selbst steckt (sonst Kreis). Liefert [(id, anzeige)]."""
        drin = ({eid} | set(self._haengt_daran(eid))) if eid else set()
        darueber, offen = set(), [eid] if eid else []
        while offen:
            k = offen.pop()
            for p, b in self._baum_eltern(k):
                if p not in darueber:
                    darueber.add(p)
                    offen.append(p)
        ohne = (BEREICH_TYP, WORT_TYP, SATZFORM_TYP, QUELLE_TYP, ZIEL_TYP, AUFTRAG_TYP, ZUSAMMEN_TYP, REGELBUENDEL_TYP)
        liste = [(e["id"], self.f.name(e)) for e in self.s.aktuelle(ohne=ohne)
                 if e["id"] not in drin and e["id"] not in darueber
                 and not (e["typ"] == INHABER_TYP and e["bezeichnung"] == INHABER_PLATZHALTER)]
        return sorted(liste, key=lambda x: x[1].lower())

    def _verbinde_satz(self, teil, was, ziel):
        """„verbinde Kapitel 1, Kapitel 2 und Kapitel 3 mit Buch“ - wie ⊕ verbinden im Fenster."""
        was = was.strip().strip("„“\"'")
        ganz = self._knoten_kandidaten(was)
        teile = [was] if ganz else [t.strip().strip("„“\"'") for t in re.split(r"\s*,\s*|\s+und\s+", was) if t.strip()]
        return self.knoten_verbinden_vorlegen(teile, ziel, GEHOERT_ZU, original=teil)

    def knoten_verbinden_vorlegen(self, teile, ziel_name, wort=GEHOERT_ZU, original=None):
        """[TE] ab 1.29: von Hand mit einem Knotenpunkt verbinden - teile = Eintrag-Ids oder Namen (neue Namen werden
        neue Einträge). Alles in EINER Vorlage, gespeichert nach EINEM „ja“. Kreise speichere ich nicht (STOPP)."""
        s = self.s
        ziel_name = re.sub(r"\s+", " ", (ziel_name or "").strip().strip("„“\"'"))
        ziel_e, meldung = self._knoten_finden(ziel_name)
        if meldung:
            return meldung
        if not ziel_name and ziel_e is None:
            return "Womit verbinden? Sag z. B.: verbinde Kapitel 1 mit Buch"
        ziel_anzeige = ziel_e["bezeichnung"] if ziel_e is not None else ziel_name
        self._neuer_vorgang(original or f"verbinden mit {ziel_anzeige}")
        self._schritt("Vorgangsart", f"von Hand verbinden ({EINGEBAUT[wort]} {ziel_anzeige}) – eine Vorlage, ein „ja“")
        if original:
            self.beleg_text = [original]
        kanten = {}
        for b in s.beziehungen(typen=BAUM_WOERTER):
            kanten.setdefault(b["von"], []).append(b["nach"])
        neu, schon, kreise, unklar, gesehen = [], [], [], [], set()
        for t in teile:
            e = s.aktuell(t) if isinstance(t, str) and re.fullmatch(r"[0-9a-f]{12}", t) else None
            name = e["bezeichnung"] if e is not None else re.sub(r"\s+", " ", str(t).strip())
            if e is None:
                treffer = self._knoten_kandidaten(name)
                if len(treffer) > 1:
                    unklar.append(name)
                    continue
                e = treffer[0] if treffer else None
            if not name or name.lower() in gesehen:
                continue
            gesehen.add(name.lower())
            if ziel_e is not None and e is not None:
                if e["id"] == ziel_e["id"]:
                    continue
                if s.beziehungen(von=e["id"], nach=ziel_e["id"], typen=[wort]):
                    schon.append(name)
                    continue
                if self._kreis_weg(kanten, ziel_e["id"], e["id"]):
                    kreise.append(name)
                    continue
            neu.append((e, name))
        zeilen = []
        if unklar:
            zeilen.append("Mehrdeutig – bitte im Fenster anklicken: " + ", ".join(unklar))
        if schon:
            zeilen.append("Schon verbunden: " + ", ".join(schon))
        if kreise:
            zeilen.append("Nicht verbunden – das wäre ein Kreis (Box in sich selbst, STOPP): " + ", ".join(kreise))
        if not neu:
            return "\n".join(zeilen) or "Nichts zu verbinden."
        kopf = [f"Mit ◉ {ziel_anzeige} verbinden ({EINGEBAUT[wort]}):"] + [f"  - {self.f.satz_aus(n, wort, ziel_anzeige)}"
                                                                         for e, n in neu]
        neue_namen = [n for e, n in neu if e is None] + ([ziel_anzeige] if ziel_e is None else [])
        if neue_namen:
            kopf.append("Neu im Speicher: " + ", ".join(neue_namen) + ".")
        if ziel_e is not None and self.bereich_wirksam(ziel_e["id"]):
            kopf.append(f"Bereich {', '.join(self.bereich_wirksam(ziel_e['id']))} vom Knotenpunkt gilt dann auch dafür "
                        "(wo nichts Strengeres steht).")

        def speichern():
            q = QUELLE_INHABER
            zid = ziel_e["id"] if ziel_e is not None else None
            if zid is None:
                da = self._knoten_kandidaten(ziel_anzeige)
                zid = da[0]["id"] if len(da) == 1 else s.neu(
                    ziel_anzeige, KATEGORIE if wort == IST_EIN else UNBESTIMMT,
                    {"artikel": "ein"} if wort == IST_EIN else {}, BESTAETIGT, q)
            wirkungen = []
            for e, n in neu:
                vid = e["id"] if e is not None else s.neu(n, UNBESTIMMT, {}, BESTAETIGT, q)
                wirkungen.append((s.neue_beziehung(vid, wort, zid, BESTAETIGT, q), ERGAENZT))
            return wirkungen, f"Verbunden mit {ziel_anzeige}: {len(neu)}."
        return self._bestaetigen("\n".join(kopf + zeilen), speichern)

    def _knoten_suchen(self, teil, name):
        e, meldung = self._knoten_finden(name)
        if meldung:
            return meldung
        anzeige = e["bezeichnung"] if e is not None else re.sub(r"\s+", " ", name.strip().strip("„“\"'"))
        self._neuer_vorgang(teil)
        return self._knoten_vorschlagen(e, anzeige)

    # ---- Zusammenziehen (B2): Luna schlägt vor, du entscheidest ----
    WORT_FUELL = {"der", "die", "das", "und", "von", "vom", "zu", "zum", "zur", "für", "fuer", "mit", "ein", "eine",
                  "ist", "im", "in", "am", "an", "auf", "aus", "bei", "nach"}

    @classmethod
    def _wortteile(cls, name):
        return {w.lower() for w in re.split(r"[^\wäöüÄÖÜß]+", name or "")
                if len(w) >= 3 and not w.isdigit() and w.lower() not in cls.WORT_FUELL}

    def _herkunft_karte(self):
        """Woher stammt was? {eintrag_id: {Quelle oder Datei}} - aus den Belegen (Text, Eingang-Datei) und den
        Quellen der Beziehungen („laut Blaupause“). Allgemeines („du“, System) zählt nicht."""
        allgemein = {QUELLE_INHABER, QUELLE_SYSTEM, QUELLE_UNBEKANNT, QUELLE_SPRACHZENTRUM, QUELLE_ERFAHRUNG,
                     *KI_NAMEN.values()}
        karte = {}

        def dazu(b, marke):
            for i in (b["von"], b["nach"]):
                karte.setdefault(i, set()).add(marke)
        for b in self.s.beziehungen():
            if b["typ"] in META:
                continue
            if b["quelle"] and b["quelle"] not in allgemein:
                dazu(b, b["quelle"])
        zeilen = self.s.db.execute("SELECT beleg.original AS original, wirkung.ziel AS ziel FROM wirkung JOIN beleg"
                                   " ON beleg.id = wirkung.beleg WHERE beleg.status = ?", (BELEG_GUELTIG,)).fetchall()
        for z in zeilen:
            o = z["original"] or ""
            m = re.search(r"\(aus Text „(?P<d>[^“]+)“", o) or re.search(r"\(Vorschlag aus " + re.escape(ORDNER_EINGANG)
                                                                        + r"\\(?P<d>[^,]+?)(?:\.txt)?, Zeile", o)
            if not m:
                continue
            marke = text_anzeige(m.group("d") + ".txt")
            b = self.s.beziehung(z["ziel"])
            if b is not None:
                dazu(b, marke)
            else:
                karte.setdefault(z["ziel"], set()).add(marke)
        return karte

    def _knoten_vorschlagen(self, e, name):
        """[TE] ab 1.29 (B2): passende Einträge zu einem Knotenpunkt suchen (gleiche Wörter, gleiche Quelle, gleiche
        Nachbarn) - als VORSCHLAG „… gehört zu <Knotenpunkt>.“ in die Prüfliste, nie automatisch (Box-B3).
        „nicht gut“ merke ich mir je Knotenpunkt und schlage es nicht wieder vor."""
        s = self.s
        gruppe = ({e["id"]} | set(self._haengt_daran(e["id"]))) if e is not None else set()
        darueber = set()
        if e is not None:                       # was über dem Knotenpunkt steht, darf nicht hinein (Kreis)
            offen = [e["id"]]
            while offen:
                k = offen.pop()
                for p, b in self._baum_eltern(k):
                    if p not in darueber:
                        darueber.add(p)
                        offen.append(p)
        ohne = (INHABER_TYP, QUELLE_TYP, BEREICH_TYP, WORT_TYP, SATZFORM_TYP, ZIEL_TYP, AUFTRAG_TYP, ZUSAMMEN_TYP,
                NAME_TYP, REGELBUENDEL_TYP)
        for m in list(gruppe):                  # Arten, zu denen etwas im Knotenpunkt gehört (Regelwerk bei
            for p, b in self._baum_eltern(m):   # „Box-1-Verfassung ist ein Regelwerk“) kommen nicht hinein
                if p not in gruppe:
                    darueber.add(p)
        eintraege = {x["id"]: x for x in s.aktuelle(ohne=self.NICHT_IM_NETZ)}
        nachbarn, raus = {}, {}
        for b in s.beziehungen():
            if b["typ"] in META:
                continue
            nachbarn.setdefault(b["von"], {})[b["nach"]] = b["typ"]
            nachbarn.setdefault(b["nach"], {})[b["von"]] = b["typ"]
            raus[b["von"]] = raus.get(b["von"], 0) + 1
        herkunft = self._herkunft_karte()
        k_woerter = self._wortteile(name)
        g_herkunft = set().union(*(herkunft.get(i, set()) for i in gruppe)) if gruppe else set()
        inhaber = s.inhaber()["id"]
        g_nachbarn = {}
        for i in gruppe:
            for n, wort in nachbarn.get(i, {}).items():
                if n not in gruppe and n != inhaber and len(nachbarn.get(n, {})) <= NACHBAR_GRENZE:
                    g_nachbarn.setdefault(n, (i, wort))
        lernen = self._lern_laden()
        offen_keys = {p["key"] for p in lernen["pruef"]}
        datei = f"Knotenpunkt {name}"
        ziele_moeglich = ([e["id"]] if e is not None else []) + sorted(gruppe - ({e["id"]} if e is not None else set()))
        vorschlaege = {}                        # (von, wort, ziel) -> [gründe]

        def gruende_fuer(cid, c):
            gruende = []
            c_woerter = self._wortteile(c["bezeichnung"])
            gleich = sorted(w for w in k_woerter if any(w == x or (len(w) >= 4 and w in x) for x in c_woerter))
            if gleich:
                gruende.append(f"gleiches Wort: „{gleich[0]}“")
            q = sorted(herkunft.get(cid, set()) & g_herkunft)
            if q:
                gruende.append(f"gleiche Quelle: {q[0]}")
            direkt = [(n, wort) for n, wort in nachbarn.get(cid, {}).items() if n in gruppe and wort not in BAUM_WOERTER]
            if direkt:
                n, wort = direkt[0]
                gruende.append(f"verbunden mit {self.f.punkt_name(n)} ({self.f.wort(wort)})")
            else:
                gemeinsam = [n for n in nachbarn.get(cid, {}) if n in g_nachbarn]
                if gemeinsam:
                    n = gemeinsam[0]
                    gruende.append(f"gleicher Nachbar: {self.f.punkt_name(n)} (wie {self.f.punkt_name(g_nachbarn[n][0])})")
            return gruende

        def passt(x):
            return x in eintraege and x not in gruppe and bool(gruende_fuer(x, eintraege[x]))
        for cid, c in eintraege.items():
            if cid in gruppe or cid in darueber or c["typ"] in ohne:
                continue
            if not raus.get(cid) and cid in nachbarn:      # nur ein Wert von etwas - hängt schon über seinen Eintrag
                continue
            gruende = gruende_fuer(cid, c)
            if not gruende:
                continue
            von, wort, ziel = self._knoten_anschluss(cid, c, gruppe, darueber, ziele_moeglich, e, eintraege, passt)
            if von is None:
                continue
            if wort == "geschwister":
                wort, ziel, geschwister = ziel
                gruende.insert(0, f"wie {', '.join(geschwister[:3])} ({EINGEBAUT[wort]} {self.f.punkt_name(ziel)})")
            elif von != cid:
                gruende.insert(0, f"darin: {c['bezeichnung']}")
            eintrag = vorschlaege.setdefault((von, wort, ziel), [])
            for g in gruende:
                if g.startswith("darin: ") and any(x.startswith("darin: ") for x in eintrag):
                    alt = next(x for x in eintrag if x.startswith("darin: "))
                    eintrag[eintrag.index(alt)] = alt + ", " + g[7:] if alt.count(",") < 3 else alt.rstrip(" …") + " …"
                elif g not in eintrag:
                    eintrag.append(g)
        funde = []
        for (von, wort, ziel), gruende in vorschlaege.items():
            von_name = self.f.punkt_name(von)
            ziel_name = self.f.punkt_name(ziel) if ziel else name
            artikel = self._knoten_artikel(ziel) if wort == IST_EIN else None
            satz = self.f.satz_aus(von_name, wort, ziel_name, artikel) + "."
            key = self._lern_schluessel(datei, satz)
            if key in lernen["erledigt"] or key in offen_keys:
                continue
            gewicht = len([g for g in gruende if not g.startswith(("darin", "wie "))]) + (2 if gruende[0].startswith("wie ") else 0)
            funde.append((-gewicht, von_name.lower(), von, wort, ziel, ziel_name, artikel, satz, key, gruende))
        funde.sort(key=lambda f: f[:2])
        neu = []
        for minus, sortname, von, wort, ziel, ziel_name, artikel, satz, key, gruende in funde[:KNOTEN_VORSCHLAEGE_MAX]:
            p = {"nr": lernen["pruef_nr"], "key": key, "datei": datei, "zeile": 0, "satz": satz, "text": satz,
                 "anzeige": satz, "inhalt": f"knoten|{name.lower()}|{von}|{wort}|{ziel}", "seit": jetzt(), "knoten": name,
                 "eid": von, "wort": wort, "ziel_id": ziel, "ziel": ziel_name, "artikel": artikel,
                 "warum": " · ".join(gruende[:4])}
            lernen["pruef"].append(p)
            lernen["pruef_nr"] += 1
            neu.append(p)
        if neu:
            self._lern_sichern(lernen)
        self._schritt("Zusammenziehen", f"{name}: {len(neu)} Vorschläge (gleiche Wörter, Quelle, Nachbarn) – nur Vorschlag")
        if not neu:
            return (f"Zu „{name}“ finde ich gerade nichts Passendes (gleiche Wörter, gleiche Quelle, gleiche Nachbarn) – "
                    "nichts vorgeschlagen.")
        zeilen = [f"Zu „{name}“ habe ich {len(neu)} {'Vorschläge' if len(neu) != 1 else 'Vorschlag'} in die Prüfliste gelegt "
                  "(nur Vorschlag – verknüpft wird erst nach deinem „gut“):"]
        for p in neu[:LERN_ANZEIGE]:
            zeilen.append(f"  {p['nr']}) {p['satz']}   (warum: {p['warum']})")
        if len(funde) > len(neu):
            zeilen.append(f"  (es gäbe noch {len(funde) - len(neu)} weitere – erst diese entscheiden, dann noch einmal: "
                          f"suche passendes zu {name})")
        zeilen.append(f"Sag z. B.: {neu[0]['nr']} gut · alle gut · {neu[-1]['nr']} nicht gut  "
                      f"(„nicht gut“ schlage ich für {name} nicht wieder vor)")
        return "\n".join(zeilen)

    def _knoten_anschluss(self, cid, c, gruppe, darueber, ziele_moeglich, e, eintraege, passt=lambda x: True):
        """[TE] ab 1.29 (B2): WO soll ein passender Eintrag anschließen? 1) Hat er „Geschwister“ im Knotenpunkt
        (ähnlicher Name, z. B. Box-B3 wie Box-B2, Box-B4), dann dort, wo die stehen (Box-B3 ist eine Bauregel).
        2) Steckt er schon in einer eigenen Box, die selbst passt, wird die oberste passende Box angeschlossen
           (Verfassungsregel statt Box-V1 - aber nicht „Projekt“ statt „Buchprojekt“).
        3) Sonst an den Punkt im Knotenpunkt mit den meisten gleichen Wörtern, sonst an den Knotenpunkt selbst.
        Liefert (von, wort, ziel) oder (von, "geschwister", (wort, ziel, [namen])) - oder (None, …) wenn nichts passt."""
        name_c = c["bezeichnung"]
        eltern_zaehler, geschwister = {}, {}
        for m in gruppe:
            if e is not None and m == e["id"]:
                continue
            nm = self.f.punkt_name(m)
            gemeinsam = len(os.path.commonprefix([name_c.lower(), nm.lower()]))
            if gemeinsam < 5 or gemeinsam < 0.6 * min(len(name_c), len(nm)):
                continue
            for p, b in self._baum_eltern(m):
                if p in gruppe:
                    eltern_zaehler[(b["typ"], p)] = eltern_zaehler.get((b["typ"], p), 0) + 1
                    geschwister.setdefault((b["typ"], p), []).append(nm)
        if eltern_zaehler:
            (wort, ziel), n = max(eltern_zaehler.items(), key=lambda x: (x[1], x[0][0] == IST_EIN))
            return cid, "geschwister", (wort, ziel, sorted(geschwister[(wort, ziel)]))
        von, gesehen = cid, {cid}
        while True:                             # oberste eigene Box (Kreise: STOPP)
            alle = [p for p, b in self._baum_eltern(von) if p not in gesehen]
            if any(p in gruppe for p in alle):  # hängt schon im Knotenpunkt - nichts vorzuschlagen
                return None, None, None
            eltern = [p for p in alle if passt(p)]
            if not eltern:
                break
            von = eltern[0]
            gesehen.add(von)
        if von in darueber or (von in eintraege and eintraege[von]["typ"] in (INHABER_TYP, QUELLE_TYP, BEREICH_TYP)):
            return None, None, None
        woerter_von = self._wortteile(self.f.punkt_name(von))
        bestes, punkte = (e["id"] if e is not None else None), 0
        for m in ziele_moeglich:
            mw = self._wortteile(self.f.punkt_name(m))
            n = sum(1 for w in mw for x in woerter_von if len(w) >= 4 and (w == x or w in x or x in w))
            if n > punkte:
                bestes, punkte = m, n
        return von, GEHOERT_ZU, bestes

    def _knoten_artikel(self, ziel):
        """„ist ein“ oder „ist eine“? Wie bei den Geschwistern (aus deinen Belegen), sonst wie gespeichert."""
        if not ziel:
            return None
        e = self.s.aktuell(ziel)
        if e is not None:
            try:
                artikel = json.loads(e["inhalt"]).get("artikel")
            except (TypeError, ValueError):
                artikel = None
            if artikel:
                return artikel
        name = re.escape(self.f.punkt_name(ziel))
        for b in self.s.beziehungen(nach=ziel, typen=[IST_EIN]):
            for x in self.s.belege([b["id"]]):
                m = re.search(rf"\bist\s+(ein|eine|einer|einen)\s+{name}\b", x["original"] or "", re.I)
                if m:
                    return m.group(1).lower()
        return None

    def _knoten_gut(self, p, key):
        """[TE] ab 1.29 (B2): ein Vorschlag „X gehört zu <Knotenpunkt>“, den du gut fandest - dein „gut“ ist das „ja“."""
        e = self.s.aktuell(p.get("eid") or "")
        if e is None:
            return f"Nr. {p['nr']}: „{p['satz']}“ – den Eintrag gibt es so nicht mehr. Bleibt offen."
        if self._pruef_bilanz is not None:
            self._pruef_bilanz["andere"] = True
        self._neuer_vorgang(p["satz"])
        self._schritt("Quelle", f"Vorschlag von {KI_NAME} zum Knotenpunkt {p['knoten']} ({p.get('warum', '')}) – von dir gut genannt")
        ziel = self.s.aktuell(p["ziel_id"]) if p.get("ziel_id") else self._knoten_eintrag({"name": p["knoten"]})
        wort = p.get("wort") or GEHOERT_ZU
        k = Verstehen.aussage(e["bezeichnung"], wort, [ziel["bezeichnung"] if ziel is not None else p["knoten"]],
                              artikel=p.get("artikel"))
        k["von_e"], k["pruefliste"] = e, key
        if ziel is not None:
            k["ziele"] = [{"e": ziel}]
        self.beleg_text = [f"{p['satz']}  (Vorschlag zum Knotenpunkt {p['knoten']}: {p.get('warum', '')} – Prüfliste: gut)"]
        self._schritt("Vorgangsart", "Zusammenziehen: Vorschlag aus der Prüfliste")
        antwort = self._weiter(k)
        if isinstance(antwort, tuple) or not antwort or antwort.startswith("✓"):
            return antwort
        return f"Nr. {p['nr']}) {antwort}"

    # ---------------------- Protokoll „Heute“ (ab 1.29, B5) ----------------------
    def _beleg_quelle(self, x):
        o = x["original"] or ""
        m = re.search(r"\(Vorschlag aus " + re.escape(ORDNER_EINGANG) + r"\\(?P<d>[^,]+?), Zeile", o)
        if m:
            return self._ki_name(m.group("d"))
        if x["quelle"] and x["quelle"] not in (QUELLE_INHABER, QUELLE_SYSTEM):
            return x["quelle"]
        if "(Vorschlag zum Knotenpunkt " in o:
            return "du (Vorschlag Luna)"
        if "(aus Text „" in o:
            return "du (aus Text)"
        return "du"

    def protokoll(self, quelle=None, knoten=None, seit=None):
        """[TE] ab 1.29 (B5): was heute gespeichert, geändert oder zurückgenommen wurde - mit Zeitpunkt und Quelle.
        quelle: „Claude“, „du“ … · knoten: Name eines Knotenpunkts (was daran hängt). Nr = Stelle im Protokoll
        des Tages. Liefert [{nr, t, quelle, art, text, gilt, beleg}]."""
        seit = seit or datetime.now().date().isoformat()
        belege = self.s.db.execute("SELECT * FROM beleg WHERE zeitpunkt >= ? ORDER BY rowid", (seit,)).fetchall()
        gruppe = None
        if knoten:
            e = self._knoten_eintrag({"name": knoten})
            gruppe = ({e["id"]} | set(self._haengt_daran(e["id"]))) if e is not None else set()
        liste = []
        for nr, x in enumerate(belege, 1):
            wirkungen = self.s.db.execute("SELECT ziel, art FROM wirkung WHERE beleg = ?", (x["id"],)).fetchall()
            o = x["original"] or ""
            if o.startswith(("zurückgenommen", "„nicht gut“ zurückgenommen")):
                art = "zurückgenommen"
            elif any(w["art"] == ERGAENZT for w in wirkungen) and not o.startswith("Bereich"):
                art = "neu"
            else:
                art = "geändert"
            eintrag = {"nr": nr, "t": x["zeitpunkt"], "quelle": self._beleg_quelle(x), "art": art,
                       "text": re.sub(r"\s+", " ", o)[:160], "gilt": x["status"] == BELEG_GUELTIG, "beleg": x["id"]}
            if quelle and quelle.lower() not in eintrag["quelle"].lower():
                continue
            if gruppe is not None:
                ziele = set()
                for w in wirkungen:
                    b = self.s.beziehung(w["ziel"])
                    ziele |= {b["von"], b["nach"]} if b is not None else {w["ziel"]}
                if not ziele & gruppe:
                    continue
            liste.append(eintrag)
        return liste

    def heute_zahlen(self):
        liste = self.protokoll()
        return {a: sum(1 for x in liste if x["art"] == a and (x["gilt"] or a == "zurückgenommen"))
                for a in ("neu", "geändert", "zurückgenommen")}

    def protokoll_quellen(self):
        return sorted({x["quelle"] for x in self.protokoll()}, key=str.lower)

    def _zeige_protokoll(self, filter_text=None):
        f = re.sub(r"\s+", " ", (filter_text or "").strip().strip(".!?"))
        quelle = knoten = None
        m = re.fullmatch(r"(?:von\s+heute|heute)?\s*(?:laut|von|quelle)\s+(?P<q>.+)", f, re.I)
        if m:
            quelle = m.group("q").strip()
            quelle = "du" if quelle.lower() in ICH_WOERTER | {"dir", "dennis", "du"} else quelle
        else:
            m = re.fullmatch(r"(?:von\s+heute|heute)?\s*(?:zu|für|fuer|an|bei)\s+(?P<k>.+)", f, re.I)
            if m:
                knoten = m.group("k").strip()
            elif f and f.lower() not in ("heute", "von heute"):
                return ("So geht der Filter: zeige protokoll laut Claude  ·  zeige protokoll von dir  ·  "
                        "zeige protokoll zu Box-1")
        liste = self.protokoll(quelle=quelle, knoten=knoten)
        wofuer = (f" laut {quelle}" if quelle else "") + (f" zu {knoten}" if knoten else "")
        if not liste:
            return f"Im Protokoll von heute{wofuer} steht nichts."
        z = {a: sum(1 for x in liste if x["art"] == a) for a in ("neu", "geändert", "zurückgenommen")}
        zeilen = [f"Protokoll von heute{wofuer}: {z['neu']} neu · {z['geändert']} geändert · {z['zurückgenommen']} zurückgenommen"]
        for x in liste[-40:]:
            zeilen.append(f"  {x['nr']}) {x['t'][11:16]}  {x['quelle']}  ·  {x['art']}{'' if x['gilt'] else ' (gilt nicht mehr)'}"
                          f"  ·  {x['text'][:90]}")
        if len(liste) > 40:
            zeilen.insert(1, f"  (nur die letzten 40 von {len(liste)})")
        zeilen.append("Zurücknehmen: Protokoll <Nr> zurücknehmen  (wird „veraltet“, nichts gelöscht)")
        return "\n".join(zeilen)

    def _protokoll_zurueck_nr(self, teil, nr):
        """[TE] ab 1.29 (B5): eine Zeile des heutigen Protokolls zurücknehmen - wie „nimm alles aus … zurück“, nur
        für diese eine Speicherung (nichts gelöscht, Grund und Zeitpunkt bleiben)."""
        x = next((p for p in self.protokoll() if p["nr"] == nr), None)
        if x is None:
            return f"Im Protokoll von heute gibt es keine Nr. {nr}. (zeige protokoll)"
        if x["art"] == "zurückgenommen":
            return f"Nr. {nr} ist selbst ein Zurücknehmen – das nimmst du mit „letzte Entscheidung zurücknehmen“ zurück."
        if not x["gilt"]:
            return f"Nr. {nr} gilt schon nicht mehr (zurückgenommen)."
        s = self.s
        beleg = s.db.execute("SELECT * FROM beleg WHERE id = ?", (x["beleg"],)).fetchone()
        gelten = [s.beziehung(w["ziel"]) for w in s.db.execute("SELECT ziel, art FROM wirkung WHERE beleg = ? AND art = ?",
                                                                (beleg["id"], ERGAENZT)).fetchall()]
        gelten = [b for b in gelten if b is not None and b["status"] not in GILT_NICHT]
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "eine Zeile des Protokolls zurücknehmen (feste Satzform)")
        zaehler = {"b": 0, "e": 0}
        titel = f"Protokoll Nr. {nr} ({x['t'][11:16]}, {x['quelle']})"

        def speichern():
            self._kein_protokoll = True
            self.beleg_text = [f"zurückgenommen: {titel}: {x['text'][:200]}"]
            wirkungen, betroffen = [], set()
            for w in s.db.execute("SELECT ziel, art FROM wirkung WHERE beleg = ?", (beleg["id"],)).fetchall():
                b = s.beziehung(w["ziel"])
                if b is None:
                    e = s.aktuell(w["ziel"])
                    if w["art"] == ERGAENZT and e is not None and e["typ"] not in (INHABER_TYP, BEREICH_TYP):
                        betroffen.add(e["id"])
                    continue
                if w["art"] == ERGAENZT and b["status"] not in GILT_NICHT:
                    s.veralten(b)
                    wirkungen.append((b["id"], MACHT_VERALTET))
                    betroffen |= {b["von"], b["nach"]}
                    zaehler["b"] += 1
                elif w["art"] == MACHT_VERALTET:
                    wirkungen += self._wieder_gueltig(b["id"])
            s.db.execute("UPDATE beleg SET status = ? WHERE id = ?", (BELEG_VERWORFEN, beleg["id"]))
            for eid in sorted(betroffen):       # Einträge, an denen danach nichts Gültiges mehr hängt
                e = s.aktuell(eid)
                if e is None or e["typ"] in (INHABER_TYP, WORT_TYP, BEREICH_TYP, QUELLE_TYP):
                    continue
                if any(b["typ"] not in META for b in s.beziehungen(von=eid) + s.beziehungen(nach=eid)):
                    continue
                erste = s.fassungen(eid)[0]
                if erste["zeitpunkt"] < beleg["zeitpunkt"][:19]:
                    continue                    # war schon vorher da - bleibt
                for b in s.beziehungen(von=eid, typen=[BEREICH]):
                    s.veralten(b)
                    wirkungen.append((b["id"], MACHT_VERALTET))
                self._fassung_veralten(e)
                wirkungen.append((eid, MACHT_VERALTET))
                zaehler["e"] += 1
            self._protokoll_zurueck(f"zurückgenommen: {titel}", x["text"], zaehler["b"] + zaehler["e"])
            return wirkungen, (f"Zurückgenommen: {titel} – {zaehler['b']} Beziehungen, {zaehler['e']} Einträge als "
                               "„veraltet“ markiert, nichts gelöscht.")
        text = (f"{titel}:\n  {x['text'][:200]}\n"
                + (f"Davon gelten noch {len(gelten)} Beziehung{'en' if len(gelten) != 1 else ''}.\n" if gelten else "")
                + "Als „veraltet“ markieren? Nichts wird gelöscht – Grund und Zeitpunkt bleiben sichtbar.")
        return self._bestaetigen(text, speichern, frage="Zurücknehmen?")

    # ---------------------- Zahlen für das Fenster (ab 1.29, B4) ----------------------
    def lage(self):
        """[TE] ab 1.29 (B4): Zahlen fürs Fenster - links „wartet auf dich“, rechts der Bestand. Nur lesen."""
        s = self.s
        z = s.zaehle()
        karte = self.bereich_karte()
        bereiche = {b: 0 for b in BEREICHE}
        for i, info in karte.items():
            for b in info.get("bereiche", []):
                bereiche[b] += 1
        try:
            neu = self.eingang_neu()
        except Exception:
            neu = []
        ziele = 0
        for e in s.aktuelle(nur=ZIEL_TYP):
            try:
                ziele += json.loads(e["inhalt"]).get("zustand", "offen") != "erreicht"
            except (TypeError, ValueError):
                ziele += 1
        try:
            ausgang = len([f for f in self._freigaben() if f["aktiv"]])
        except Exception:
            ausgang = 0
        return {"pruef": self.pruef_anzahl(), "eingang": len(neu), "eingang_dateien": len({d for d, n, t in neu}),
                "vermutungen": z["vermutungen"], "luecken": ziele, "widerspruch": len(self.widersprueche()),
                "knoten": z["bezugspunkte"], "beziehungen": z["beziehungen"], "bereiche": bereiche,
                "doppelt": len(self._doppelt_sicher()),
                "heute": self.heute_zahlen(), "ausgang": ausgang,
                "markiert": dict(self.markiert, ids=None) if getattr(self, "markiert", None) else None}

    # ---------------------- Doppelt? (ab 1.29, nach Dennis' Test: „Müller“ und „Herr Müller“) ----------------------
    DOPPELT_OHNE = (WORT_TYP, SATZFORM_TYP, BEREICH_TYP, INHABER_TYP, TEXT_TYP, FOTO_TYP, ZIEL_TYP, ZUSAMMEN_TYP,
                    QUELLE_TYP, KATEGORIE, AUFTRAG_TYP, REGELBUENDEL_TYP)

    @staticmethod
    def _doppelt_name(name):
        n = re.sub(r"\s+", " ", (name or "").strip().strip("„“\"'").lower())
        m = DOPPELT_TITEL.match(n)
        while m and len(n) > m.end():
            n = n[m.end():]
            m = DOPPELT_TITEL.match(n)
        return n.strip(" .")

    def doppelte(self):
        """[TE] ab 1.29: Paare [(a, b)], die vielleicht derselbe Eintrag sind - gleicher Name ohne Anrede (Herr, Frau,
        Dr. …). Was du schon beantwortet hast (Zusammenführung bestätigt, vermutet oder widerlegt), kommt nicht
        wieder. Ich frage nur - verbunden wird erst nach deinem „derselbe“. Nur lesen."""
        gruppen = {}
        for e in self.s.aktuelle(ohne=self.DOPPELT_OHNE):
            n = self._doppelt_name(e["bezeichnung"])
            if len(n) >= 2:
                gruppen.setdefault(n, {})[e["id"]] = e
        paare = []
        for liste in gruppen.values():
            liste = list(liste.values())
            for i in range(len(liste)):
                schon = None
                for j in range(i + 1, len(liste)):
                    a, b = liste[i], liste[j]
                    if schon is None:
                        schon = {p["id"] for zf, partner in self.a.zusammenfuehrungen(a["id"]) for p in partner}
                    if b["id"] not in schon:
                        paare.append((a["id"], b["id"]))
        return paare[:50]

    def _doppelt_sicher(self):
        try:
            return self.doppelte()
        except Exception:                       # die Anzeige darf Luna nie stören
            return []

    def _doppelt_frage(self, paare, nr, gesamt):
        a, b = self.s.aktuell(paare[0][0]), self.s.aktuell(paare[0][1])
        self.wartet = {"art": "doppelt", "paare": paare, "nr": nr, "gesamt": gesamt}
        self._schritt("Lücke", f"„{self.f.name(a)}“ / „{self.f.name(b)}“ – derselbe? -> Rückfrage")
        return (f"Doppelt? ({nr} von {gesamt})\n"
                f"  „{self.f.name(a)}“ – {self._kennzeichen(a)}\n"
                f"  „{self.f.name(b)}“ – {self._kennzeichen(b)}\n"
                "Ist das derselbe?  (derselbe · verschieden · später · abbrechen)")

    def _doppelt_start(self, teil):
        self._neuer_vorgang(teil)
        self._schritt("Vorgangsart", "doppelte Einträge prüfen (feste Satzform)")
        paare = self.doppelte()
        if not paare:
            return "Keine doppelten Einträge – kein Name kommt zweimal vor (auch nicht ohne Herr, Frau, Dr. …)."
        return self._doppelt_frage(paare, 1, len(paare))

    def _antwort_doppelt(self, w, text, antwort):
        ja = antwort in ("derselbe", "dasselbe", "dieselbe", "ja", "gleich", "gleicher eintrag", "derselbe eintrag")
        nein = antwort in ("verschieden", "nein", "anders", "neuer eintrag", "anderer eintrag", "nicht dasselbe")
        spaeter = antwort in ("später", "spaeter", "weiter", "überspringen", "ueberspringen")
        if not (ja or nein or spaeter):
            if self._andere_absicht(text):
                return self._verlassen(text)
            return "Bitte: derselbe · verschieden · später · abbrechen"
        self.wartet = None
        (a_id, b_id), rest = w["paare"][0], w["paare"][1:]
        ea, eb = self.s.aktuell(a_id), self.s.aktuell(b_id)
        if spaeter:
            meldung = "Übersprungen – das frage ich beim nächsten „prüfe doppelte“ wieder."
        elif ea is None or eb is None:
            meldung = "Einer der beiden steht nicht mehr im Speicher – übersprungen."
        else:
            art = BESTAETIGT if ja else WIDERLEGT
            grund = "gleicher Name – du hast gesagt: " + ("derselbe" if ja else "verschieden")

            def speichern():
                self._ohne_bereichsfrage = True
                bez = f"Zusammenführung {self.s.anzahl_typ(ZUSAMMEN_TYP) + 1}"
                zid = self.s.neu(bez, ZUSAMMEN_TYP, {"grund": grund}, art, QUELLE_INHABER,
                                 entstanden_aus=[ea["fassung"], eb["fassung"]])
                for e in (ea, eb):
                    self.s.neue_beziehung(zid, UMFASST, e["id"], BESTAETIGT, QUELLE_INHABER)
                return [(zid, ERGAENZT)], ""
            ok, fehler = self._ausfuehren(speichern)
            if not ok:
                return fehler
            if ja:
                meldung = (f"Gemerkt: „{self.f.name(ea)}“ und „{self.f.name(eb)}“ sind derselbe – im Universum jetzt "
                           "verbunden („dasselbe“). Beide Einträge bleiben, wie sie sind (Regel 2).\n"
                           f"Zurücknehmen: {self.f.name(ea)} ist nicht dasselbe wie {self.f.name(eb)}.")
            else:
                meldung = f"Gemerkt: „{self.f.name(ea)}“ und „{self.f.name(eb)}“ sind verschieden – ich frage nicht wieder."
        rest = [p for p in rest if self.s.aktuell(p[0]) is not None and self.s.aktuell(p[1]) is not None]
        if rest:
            return meldung + "\n\n" + self._doppelt_frage(rest, w["nr"] + 1, w["gesamt"])
        return meldung + "\nDurch – keine weiteren Doppelten in dieser Runde."

    def _texte_ordner(self):
        os.makedirs(self._vl().ordner, exist_ok=True)
        return self._vl().ordner

    def _zeige_texte(self):
        vl = self._vl()
        self._texte_ordner()
        namen = vl.dateien()
        if not namen:
            return (f"Im Ordner '{ORDNER_TEXTE}' liegt noch keine Textdatei.\n"
                    f"Lege dort eine .txt-Datei ab ({vl.ordner})\n"
                    "oder diktiere eine:  Diktat: Einkaufsliste")
        zeilen = [f"Texte im Ordner '{ORDNER_TEXTE}':"]
        for nr, f in enumerate(namen, 1):         # [TE] ab 1.25: nummeriert, Titel ohne Datum-Kram
            stelle, hinweis = vl.lesezeichen(f), ""
            if stelle:
                anzahl = len(vl.zerlegen(vl.lesen(os.path.join(vl.ordner, f))))
                hinweis = "  (zu Ende gelesen)" if stelle >= anzahl else f"  (Lesezeichen: Stück {stelle + 1} von {anzahl})"
            zeilen.append(f"  {nr}) {vl.anzeige(f)}{hinweis}")
        zeilen.append("Vorlesen: lies vor <Titel oder Nummer>  ·  anhalten: stopp  ·  weiter: lies weiter"
                      "\nÖffnen: öffne <Titel oder Nummer>  ·  Lernen: lerne aus <Titel oder Nummer>"
                      "  ·  Ordner: Knopf „Texte-Ordner“")
        return "\n".join(zeilen)

    def _vorlesen(self, titel, von_vorne=False):
        vl = self._vl()
        self._texte_ordner()
        titel = (titel or "").strip()
        if titel:
            treffer = vl.finde(titel)
            vorschlag = self._text_aehnlich(titel) if not treffer and (titel or '').strip() else None   # [TE] 1.25
            if vorschlag:                           # genau nichts - ähnlich klingende zur Auswahl
                return vorschlag
            if not treffer:
                return f"„{titel}“ finde ich im Ordner '{ORDNER_TEXTE}' nicht. ('zeige texte' zeigt alle)"
            if len(treffer) > 1:
                return self._textwahl(titel, treffer)  # [TE] ab 1.25: nummeriert zur Auswahl
            datei = treffer[0]
        else:
            datei = vl.zuletzt()
            if not datei or datei not in vl.dateien():
                return "Ich habe dir noch nichts vorgelesen. Was soll ich lesen?\n" + self._zeige_texte()
        stuecke = vl.zerlegen(vl.lesen(os.path.join(vl.ordner, datei)))
        if not stuecke:
            return f"„{datei[:-4]}“ ist leer – da gibt es nichts vorzulesen."
        ab = 0 if von_vorne else vl.lesezeichen(datei)
        if ab >= len(stuecke):
            return f"„{datei[:-4]}“ ist zu Ende gelesen. Neu beginnen mit: lies von vorne"
        vl.starten(datei, ab)
        self.letzte_fakten, self.letzte_art = [], "vorlesen"
        wo = "von vorne" if ab == 0 else f"ab Stück {ab + 1} von {len(stuecke)}"
        return (f"Ich lese „{vl.anzeige(datei)}“ vor ({wo}).\n"
                "Anhalten: stopp  ·  später weiter: lies weiter  ·  Stelle: wo war ich?")

    def _vorlesen_stopp(self):
        vl = self.vorleser
        if vl is None or not vl.anhalten():
            return "Ich lese gerade nicht vor."
        return (f"Angehalten bei Stück {vl.stelle + 1} von {len(vl.stuecke)} („{vl.titel[:-4]}“).\n"
                "Weiter mit: lies weiter")

    def _wo_war_ich(self):
        vl = self._vl()
        datei = vl.titel if vl.laeuft else vl.zuletzt()
        if not datei or datei not in vl.dateien():
            return "Ich habe dir noch nichts vorgelesen."
        stuecke = vl.stuecke if vl.laeuft else vl.zerlegen(vl.lesen(os.path.join(vl.ordner, datei)))
        stelle = vl.stelle if vl.laeuft else vl.lesezeichen(datei)
        if stelle >= len(stuecke):
            return f"„{datei[:-4]}“ ist zu Ende gelesen. Neu beginnen mit: lies von vorne"
        anfang = stuecke[stelle][:90] + ("…" if len(stuecke[stelle]) > 90 else "")
        return (f"„{datei[:-4]}“, Stück {stelle + 1} von {len(stuecke)}" + (" (lese gerade)" if vl.laeuft else "")
                + f":\n  „{anfang}“")

    @staticmethod
    def _dateiname(titel):
        name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", titel).strip().strip(".")
        return (name[:60].strip() or "Diktat") + ".txt"

    def _diktat_start(self, titel):
        datei = self._dateiname(titel)
        pfad = os.path.join(self._texte_ordner(), datei)
        da = os.path.exists(pfad)
        self.diktat = {"datei": datei, "pfad": pfad, "zeilen": 0}
        self.letzte_fakten, self.letzte_art = [], "diktat"
        return (f"Diktat „{datei[:-4]}“ " + ("geht weiter – ich hänge hinten an, das Bisherige bleibt." if da
                                             else "beginnt.")
                + "\nAlles, was du jetzt schreibst oder mit Win+H sprichst, kommt als Text in die Datei."
                + "\nNichts davon kommt in meinen Speicher. Beenden mit: Diktat Ende")

    def _diktat_zeile(self, text):
        d = self.diktat
        if DIKTAT_ENDE.match(text.strip()):
            self.diktat = None
            return (f"Diktat „{d['datei'][:-4]}“ beendet ({d['zeilen']} neue Zeile(n)).\n"
                    f"Vorlesen mit: lies vor {d['datei'][:-4]}  ·  öffnen: öffne {d['datei'][:-4]}")
        if not text.strip():
            return "(leer – nichts angehängt)"
        with open(d["pfad"], "a", encoding="utf-8") as f:
            f.write(text.strip() + "\n")
        d["zeilen"] += 1
        return f"✓ Zeile {d['zeilen']} in „{d['datei'][:-4]}“  (fertig: Diktat Ende)"

    # ---------------- Beziehung als Bezugspunkt (ab 1.11, Plan E) ----------------
    def _letzte_beziehungen(self):
        """Beziehungen der letzten Antwort (ohne Hilfsbeziehungen) - je feste Kennung einmal."""
        ergebnis, gesehen = [], set()
        for x in self.letzte_fakten:
            b = self.s.beziehung(x)
            if b is None or (b["typ"] in META and b["typ"] not in REGEL_WOERTER):   # [TE] 1.23: Regeln ja
                continue
            k = kennung_von(b)
            if k not in gesehen:
                gesehen.add(k)
                ergebnis.append(self.s.beziehung_aktuell(k) or b)
        return ergebnis

    def _ueber_beziehung_satz(self, teil):
        """"Das gilt seit 2015." / "Das steht in der Heiratsurkunde." / "Dazu: Anlass ist
        Hochzeit." (auch mit ", laut X"). Liefert {"wort", "wert", "laut"} oder None."""
        text, laut = teil.strip(), None
        m = QUELLE_SATZ.search(text)
        if m:
            laut, text = m.group("q").strip(), (text[:m.start()] + m.group("ende")).strip()
        for muster, wort in UEBER_BEZIEHUNG:
            m = muster.match(text)
            if not m:
                continue
            w = (wort or m.group("wort")).strip().lower()
            wert = re.sub(r"\s+", " ", m.group("wert")).strip().strip("\"'„“”")
            if not w or not wert or wert.lower() in PRONOMEN:
                return None                     # ohne 2 keine 3: Bezug und Wert müssen da sein
            if laut is not None and laut.lower() in ("unbekannt", "unbekannter quelle", "irgendwem", "irgendwo"):
                laut = QUELLE_UNBEKANNT
            elif laut is not None and ERFAHRUNG_LAUT.fullmatch(laut):
                laut = QUELLE_ERFAHRUNG
            elif laut is not None and laut.lower() in ICH_WOERTER:
                laut = None
            return {"wort": w, "wert": wert, "laut": laut}
        return None

    def _antwort_welche_beziehung(self, w, text, antwort):
        wahl = self._wahl(antwort, len(w["fakten"]), ja_erlaubt=False)
        if wahl is None:
            if self._andere_absicht(text):
                return self._verlassen(text)
            return self._wahl_hinweis(len(w["fakten"]))
        self.wartet = None
        if wahl < 0:
            return "In Ordnung, nichts gespeichert."
        return self._an_beziehung(w["auftrag"], kennung_von(self.s.beziehung(w["fakten"][wahl])))
    def _an_beziehung(self, auftrag, kennung=None):
        """Plan E: eine Beziehung wird selbst Bezugspunkt - [Beziehung] --Bezug--> [Wert].
        Ohne 2 keine 3: Beziehung, Bezug und Wert müssen da sein. Gespeichert nach "ja"."""
        if kennung is None:
            liste = self._letzte_beziehungen()
            if not liste:
                return ("Worauf beziehst du dich? Frag mich zuerst nach einer Beziehung "
                        "(z. B. „Wer ist meine Frau?“) – dann: „Das gilt seit …“.")
            if len(liste) > 1:
                self.wartet = {"art": "welche_beziehung", "fakten": [b["id"] for b in liste], "auftrag": auftrag}
                return ("Zu welcher Beziehung gehört das?\n" + self._nummern(self.f.satz(b, False) for b in liste)
                        + "\n(Nummer oder abbrechen)")
            kennung = kennung_von(liste[0])
        b = self.s.beziehung_aktuell(kennung)
        if b is None:
            return "Diese Beziehung finde ich nicht mehr im Speicher."
        wert, laut = auftrag["wert"], auftrag.get("laut")
        kanon = self.a.kanonisch(auftrag["wort"])
        self._schritt("Bezugspunkt", f"die Beziehung „{self.f.satz(b, False)}“ (feste Kennung {kennung})")
        gleich = [e for e in self.s.aktuelle(ohne=(WORT_TYP, AUFTRAG_TYP, ZIEL_TYP))
                  if e["bezeichnung"].lower() == wert.lower() and e["typ"] != INHABER_TYP]
        if len(gleich) > 1:
            return self._mehrdeutig(wert, gleich)
        ziel = gleich[0] if gleich else None
        if ziel is not None and any(x["typ"] == kanon and x["nach"] == ziel["id"]
                                    for x in self.s.beziehungen(von=kennung)):
            return "Das steht schon im Speicher."
        self._schritt("Verbindung", f"{self.f.wort(kanon)} -> {wert}")
        zeilen = [f"[{self.f.satz(b, False)}] – {self.f.wort(kanon)}: {wert}",
                  "Die Beziehung selbst wird dabei zum Bezugspunkt (Tüte in Tüte)."]
        if ziel is None:
            zeilen.append(f"Neu im Speicher: {wert}.")
        if not self.a.bekannt(kanon):
            zeilen.append(f"Neues Beziehungswort: {self.f.wort(kanon)}.")
        if laut:
            zeilen.append(f"Quelle: {laut}")
        quelle = laut or QUELLE_INHABER

        def speichern():
            wirkungen = []
            if laut and laut != QUELLE_UNBEKANNT and self.a.quelle(laut) is None:
                wirkungen.append((self._quellknoten(laut), ERGAENZT))
            if self.s.wort(kanon) is None:
                wirkungen.append((self._wortknoten(kanon), ERGAENZT))
            nach = ziel["id"] if ziel is not None else self.s.neu(wert, UNBESTIMMT, {}, BESTAETIGT, quelle)
            if nach == kennung:
                raise Schutzregel("Eine Beziehung über sich selbst speichere ich nicht.")
            bid = self.s.neue_beziehung(kennung, kanon, nach, BESTAETIGT, quelle)
            return [(bid, ERGAENZT)] + wirkungen, "Gespeichert."
        if b["typ"] in REGEL_WOERTER:           # [TE] ab 1.23: Zeit an einer Regel (Grundregel 8)
            if kanon == "bis":
                zeilen.append("Bei einer Regel heißt das: danach ist sie abgelaufen (sie bleibt sichtbar).")
            elif kanon in ("ab", "seit"):
                zeilen.append("Bei einer Regel heißt das: vorher gilt sie noch nicht.")
            if kanon in ("bis", "ab", "seit") and datum_lesen(wert, ende=kanon == "bis") is None:
                zeilen.append(f"Achtung: „{wert}“ kann ich nicht als Datum lesen – dann prüfe ich die Zeit nicht.")
            innen = speichern

            def speichern():
                self._ohne_bereichsfrage = True
                return innen()
        return self._bestaetigen("\n".join(zeilen), speichern, quelle=quelle)

    def _darueber(self):
        """Was hängt an der zuletzt gezeigten Beziehung? (Strahl als Kugel)"""
        liste = self._letzte_beziehungen()
        if not liste:
            return "Worauf beziehst du dich? Frag mich zuerst nach einer Beziehung – dann: „Was weißt du darüber?“"
        zeilen = []

        def dran(b, einzug, tiefe):
            for x in self.s.beziehungen(von=kennung_von(b)):
                if x["typ"] in META:
                    continue
                zeilen.append(f"{einzug}- {self.f.wort(x['typ'])}: {self.f.punkt_name(x['nach'])}"
                              f"{self.f.status(x)}{self.f.herkunft(x)}")
                if tiefe < 3:
                    dran(x, einzug + "    ", tiefe + 1)
        for b in liste[:5]:
            zeilen.append(f"[{self.f.satz(b, False)}]")
            vorher = len(zeilen)
            dran(b, "  ", 1)
            if len(zeilen) == vorher:
                zeilen.append("  - daran hängt noch nichts (z. B.: Das gilt seit …)")
        return "\n".join(zeilen)
    def _zeige_uebergabe(self):
        """Die Übergabestelle (Dennis, 01.10.2026): in jeder Box gleich, ohne Speicherort."""
        bloecke = []
        for x in dict.fromkeys(self.letzte_fakten):
            e = self.s.aktuell(x)
            if e is not None and e["typ"] == WORT_TYP:
                continue                        # [TE] 1.11: Beziehungswörter nicht einzeln zeigen (Dennis: A)
            u = self.s.uebergabe(x)
            if u is None or (u["art"] == "Beziehung" and u["inhalt"]["bezug"] in META
                             and u["inhalt"]["bezug"] not in REGEL_WOERTER):   # [TE] 1.23: Regeln ja
                continue
            if all(u["kennung"] != v["kennung"] for v in bloecke):
                bloecke.append(u)
        if not bloecke:
            return "Worauf beziehst du dich? Frag mich zuerst etwas – dann zeige ich die Übergabestelle dazu."
        zeilen = ["Übergabestelle (in jeder Box gleich – ohne Speicherort):"]
        for u in bloecke[:5]:
            if u["art"] == "Beziehung":
                i = u["inhalt"]
                inhalt = (f"{self.f.punkt_name(i['von'])} – {self.f.wort(i['bezug'])} – "
                          f"{self.f.punkt_name(i['nach'])}   (U–B–U)")
                herkunft = ", ".join(self.f.quellen(self.s.beziehung_aktuell(u["kennung"]))) or u["herkunft"] or "–"
            else:
                inhalt = "; ".join(f"{schoen(k)}: {v}" for k, v in u["inhalt"].items())
                herkunft = u["herkunft"] or "–"
            stand = "" if u["stand"] == u["zeit"] else f" · letzte Änderung {kurzzeit(u['stand'])[:16]}"
            zeilen += [f"  Kennung:    {u['kennung']}",
                       f"  Art:        {u['art']}",
                       f"  Inhalt:     {inhalt}",
                       f"  Zustand:    {u['zustand']}",
                       f"  Herkunft:   {herkunft}",
                       f"  Zeit:       {kurzzeit(u['zeit'])[:16]} (Original){stand}",
                       f"  Bedingung:  {u['bedingung'] or '– (gilt immer)'}",
                       ""]
        return ("tabelle", "\n".join(zeilen).rstrip())

    # ---------------------- Rechte (ab 1.8, Blaupause Regel 8) ----------------------
    @staticmethod
    def _lesen_text(b):
        liest = b.get("liest")
        if liest is None:
            return ("  Lesen: alle Auftragsfelder (das Modul sagt nicht, welche es braucht) "
                    "und deine Sätze ohne feste Form")
        return ("  Lesen: aus Aufträgen nur " + (", ".join(liest) or "nichts")
                + " – dazu deine Sätze ohne feste Form")

    def _modul_fuer_recht(self, text):
        """Externes Modul (Eintrag der Modulverwaltung) oder Kernmodul -> (adresse, name)."""
        e = self.module.finde(text) if self.module is not None else None
        if e is not None and e["beschreibung"]:
            return e["beschreibung"]["adresse"], self.module.name(e)
        m = modul(text, self.module)
        return (m.adresse, m.name) if m is not None else (None, None)

    def _weitergeben(self, von, an, erlaubt):
        if self.module is None:
            return "Ohne Modulordner gibt es keine Module, die etwas weitergeben."
        (va, vn), (aa, an_name) = self._modul_fuer_recht(von), self._modul_fuer_recht(an)
        if va is None or aa is None:
            fehlt = von if va is None else an
            return f"Ein Modul „{fehlt.strip()}“ kenne ich nicht. ('zeige module' zeigt alle)"
        if va == aa:
            return "Ein Modul braucht kein Recht, an sich selbst weiterzugeben."
        if self.module.darf_weitergeben(va, aa) == erlaubt:
            return f"So ist es schon: {vn} darf {'' if erlaubt else 'nicht '}an {an_name} weitergeben."
        text = (f"Recht ändern: {vn} darf {'' if erlaubt else 'nicht mehr '}an {an_name} weitergeben."
                + ("\nDas Ergebnis wird dabei nicht gespeichert – es geht nur von Modul zu Modul." if erlaubt else ""))

        def speichern():
            self.module.weitergeben_setzen(va, aa, erlaubt)
            return [], "Gespeichert (in den Einstellungen)."
        return self._bestaetigen(text, speichern)

    def _zeige_rechte(self):
        zeilen = ["Rechte (Blaupause Regel 8) – ändern darf nur die TÜR nach deinem „ja“.",
                  "  Sprachzentrum (M7):",
                  "    lesen: nur der aktuelle Satz, dein Rufname und die letzten 2 Plaudersätze – nichts aus dem Speicher",
                  "    ändern: nur Vorschläge – gespeichert wird erst nach deinem „ja“",
                  "    weitergeben: nichts (läuft nur auf diesem PC, 127.0.0.1)"]
        externe = self.module.gefunden if self.module is not None else []
        if not externe:
            zeilen.append("  Keine Module im Ordner 'module'.")
        for e in externe:
            b = e["beschreibung"]
            if not b:
                zeilen.append(f"  {e['datei']}: nicht lesbar ({e.get('grund')})")
                continue
            ziele = self.module.laden().get("weitergeben", {}).get(b["adresse"], [])
            namen = [self._modul_fuer_recht(z)[1] or z for z in ziele]
            zeilen += [f"  {self.module.name(e)} ({self.module.zustand_text(e)}):",
                       "    " + self._lesen_text(b).strip().replace("Lesen:", "lesen:"),
                       "    ändern: nichts – das Ergebnis wird angezeigt, nicht gespeichert",
                       "    weitergeben: " + (", ".join(namen) if namen else "an niemanden")]
        zeilen.append("Grenze: ein eingeschaltetes Modul ist Python-Code mit vollen Rechten auf diesem PC –"
                      " die Rechte regeln, was Luna ihm gibt.")
        return "\n".join(zeilen)

    def _zeige_module(self):
        liste = alle_module(self.module)
        kinder = {}
        for m in liste:
            kinder.setdefault(m.gilt_unter, []).append(m)
        zeilen = ["LUNA  (Wichtigkeit 1-5 · 'zeige modul <Name>' zeigt Einzelheiten)"]

        def zweig(adresse, einzug):
            unter = kinder.get(adresse, [])
            for i, m in enumerate(unter):
                letzt = i == len(unter) - 1
                zusatz = ""
                if m.adresse == "LUNA/M7":
                    zusatz = f" · {self.z.text() if self.z else 'aus'}"
                if m.extern and self.module is not None:
                    zusatz = f" · extern, {self.module.zustand(m.adresse)}"
                zeilen.append(f"{einzug}{'└─ ' if letzt else '├─ '}{m.kurz}  {m.name} · {m.wichtigkeit}{zusatz}")
                zweig(m.adresse, einzug + ("   " if letzt else "│  "))
        zweig("LUNA", "")
        for e in (self.module.gefunden if self.module else []):
            if not e["beschreibung"]:
                zeilen.append(f"(module\\{e['datei']}: {e.get('grund')})")
        neue = self.module.neue() if self.module else []
        if neue:
            zeilen.append("Einschalten: " + " · ".join(f"modul einschalten {self.module.name(e)}" for e in neue))
        return ("tabelle", "\n".join(zeilen))

    def _zeige_modul(self, text):
        m = modul(text, self.module)
        if m is None:
            return f"Ein Modul „{text.strip()}“ gibt es nicht. ('zeige module' zeigt alle)"
        aus, eingeschraenkt = betroffen(m.adresse, self.module)

        def namen(liste):
            gefunden = [modul(a, self.module) for a in liste]
            return ", ".join(f"{x.kurz} {x.name}" for x in gefunden if x) or "keins"
        unter = [x for x in alle_module(self.module) if x.gilt_unter == m.adresse]
        schnitt = [f"{s} = {SCHNITTSTELLEN[s]}" for s in dict.fromkeys(m.ein + m.aus) if s in SCHNITTSTELLEN]
        zeilen = [f"{m.adresse}  {m.name}" + ("  (Modul aus dem Ordner 'module')" if m.extern else ""),
                  f"  gehört zu: {m.gilt_unter}" + (f" · Untermodule: {namen([x.adresse for x in unter])}"
                                                    if unter else ""),
                  f"  Zweck: {m.zweck}",
                  f"  Eingang: {m.eingang}  ->  Verarbeitung: {m.verarbeitung}  ->  Ausgang: {m.ausgang}",
                  f"  Wichtigkeit: {m.wichtigkeit}",
                  f"  Abhängigkeiten: braucht {namen(m.braucht)}"
                  + (f" · nutzt {namen(m.nutzt)}" if m.nutzt else "")
                  + f" · wird genutzt von {namen(genutzt_von(m.adresse, self.module))}",
                  f"  Ausfallrisiko: {m.ausfallrisiko}",
                  f"  Ersetzbarkeit: {m.ersetzbarkeit}"
                  + (f" · ersetzbar durch: {m.ersetzbar_durch}" if m.ersetzbar_durch else ""),
                  f"  Fällt es aus, fällt aus: {namen(aus)} · eingeschränkt: {namen(eingeschraenkt)}"]
        if schnitt:
            zeilen.append("  Schnittstellen: " + "; ".join(schnitt))
        if m.dateien:
            zeilen.append(f"  Dateien: {', '.join(m.dateien)}")
        if m.adresse == "LUNA/M7":
            zeilen.append(f"  Status: {self.z.text() if self.z else 'aus'}")
        if m.extern and self.module is not None:
            zeilen.append(f"  Status: {self.module.zustand(m.adresse)}")
        return "\n".join(zeilen)

    # ------------------------------ Anzeigen ------------------------------
    def _zeige_alles(self):
        eintraege = self.s.aktuelle(ohne=(WORT_TYP,))
        zeilen = [f"Im Speicher ({len(eintraege)} Einträge):"]
        for e in eintraege:
            info = [e["typ"]]
            kategorien = [self.f.name(x) for x, b in self.a.folge(e["id"], IST_EIN)]
            if kategorien:
                info.append("ist " + ", ".join(kategorien))
            if e["status"] != BESTAETIGT:
                info.append(e["status"])
            zeilen.append(f"  - {self.f.name(e)} ({' · '.join(info)})")
        beziehungen = [b for b in self.s.beziehungen() if b["typ"] not in META]
        zeilen.append(f"Beziehungen ({len(beziehungen)}):")
        zeilen += [f"  - {self.f.satz(b)}" for b in beziehungen]
        weg = [b for b in self.s.beziehungen(alle=True) if b["status"] in GILT_NICHT and b["typ"] not in META]
        if weg:
            zeilen.append(f"Dazu {len(weg)} veraltete oder widerlegte Beziehung(en), sichtbar mit: zeige <Name>")
        return "\n".join(zeilen)

    def _zeige_woerter(self):
        knoten = self.s.aktuelle(nur=WORT_TYP)
        zeilen = ["Gelernte Beziehungswörter:"] if knoten else ["Noch keine Beziehungswörter gelernt."]
        for k in knoten:
            w = k["bezeichnung"]
            grund = self.a.kanonisch(w)
            teile = []
            if grund != w:
                teile.append(f"gleich wie {self.f.wort(grund)}")
            else:
                rueck = self.a.rueckwoerter(w)
                if rueck:
                    teile.append("Gegenrichtung: " + ", ".join(self.f.wort(r) for r in sorted(rueck)))
                inhalt = json.loads(k["inhalt"])
                if inhalt.get("bei_neuem_wert"):
                    teile.append(f"bei neuem Wert: {inhalt['bei_neuem_wert']}")
                if inhalt.get("ohne_rueckfrage"):
                    teile.append("ohne Rückfrage")
                teile.append(f"{len(self.s.beziehungen(typen=[w]))}× benutzt")
            zeilen.append(f"  - {self.f.wort(w)}  ({' · '.join(teile)})")
        zeilen.append("Eingebaut: gehört zu · ist ein")
        return "\n".join(zeilen)

    def _zeige(self, text):
        e, meldung = self._eindeutig(text)
        if meldung:
            return meldung
        zeilen = [self.f.name(e),
                  f"  typ: {e['typ']} · status: {e['status']} · quelle: {e['quelle']}",
                  f"  zeitpunkt: {kurzzeit(e['zeitpunkt'])} · id: {e['id']}"]
        inhalt = json.loads(e["inhalt"])
        if e["typ"] == AUFTRAG_TYP:
            zeilen += self._auftrag_zeilen(inhalt)
        else:
            zeilen += [f"  {schoen(k)}: {v}" for k, v in inhalt.items()]
        if e["typ"] == ZUSAMMEN_TYP:            # [TE] ab 1.7 (Regel 2)
            originale = [self.s.aktuell(b["nach"]) for b in self.s.beziehungen(von=e["id"], typen=[UMFASST])]
            zeilen.append("  umfasst (Originale, unverändert): "
                          + "; ".join(f"{self.f.name(o)} ({self._kennzeichen(o)})" for o in originale if o))
        zeilen += [f"  {z}" for z in self.f.zusammen(e, mit_fakten=False)]
        beziehungen = self.s.beziehungen(von=e["id"], alle=True) + [
            b for b in self.s.beziehungen(nach=e["id"], alle=True) if b["von"] != e["id"]]
        beziehungen = [b for b in beziehungen if b["typ"] not in META]
        if beziehungen:
            zeilen.append("  Beziehungen:")
            gruppen = {}                        # je Beziehung der neueste Stand, frühere Zustände dahinter
            for b in beziehungen:
                gruppen.setdefault((b["von"], b["typ"], b["nach"], bedingung_von(b)), []).append(b)
            for liste in gruppen.values():
                frueher = [x["vorher"] for x in liste[:-1] if x["vorher"]]
                zeilen.append(f"    {self.f.satz(liste[-1])}{self.f.herkunft(liste[-1])}"
                              + (f"  (vorher: {', '.join(frueher)})" if frueher else ""))
        fassungen = self.s.fassungen(e["id"])
        if len(fassungen) > 1:
            zeilen.append("  Verlauf (neueste zuerst):")
            for f in reversed(fassungen):
                felder = "; ".join(f"{schoen(k)}={v}" for k, v in json.loads(f["inhalt"]).items())
                herkunft = json.loads(f["entstanden_aus"])
                zeilen.append(f"    Fassung {f['fassung'][:6]}  {kurzzeit(f['zeitpunkt'])}  {f['status']:<10}"
                              f" {f['bezeichnung']}" + (f"  [{felder}]" if felder else "")
                              + (f"  <- entstanden aus {herkunft[0][:6]}" if herkunft else ""))
        belege = self.s.belege([e["id"]] + [b["id"] for b in beziehungen])
        # [TE] ab 1.3: ein Satz mit gleicher Wirkung auf mehrere Beziehungen nur einmal zeigen
        belege = list({(x["id"], x["art"]): x for x in belege}.values())
        if belege:
            zeilen.append("  Belege (deine Originalsätze, neueste 6):")
            zeilen += self.f.belege(belege[-6:], einzug="    ")
        self.letzte_fakten, self.letzte_art = [e["id"]] + [b["id"] for b in beziehungen
                                                           if b["status"] not in GILT_NICHT], "fakten"
        return "\n".join(zeilen)

    # ------------------------- Aufträge (wie Version 1) -------------------------
    @staticmethod
    def _felder(text):
        """Liest "feld=wert"-Angaben. Liefert (felder, nicht zuordenbar, leere Felder)."""
        felder, unklar, leer = {}, [], []
        for teil in re.split(r"[;,\n]\s*(?=[\w ]+=)", text):
            teil = teil.strip().strip(";,").strip()
            if not teil:
                continue
            if "=" not in teil:
                unklar.append(teil)
                continue
            schluessel, wert = teil.split("=", 1)
            schluessel = re.sub(r"\s+", "_", schluessel.strip().lower())
            wert = wert.strip()
            if not schluessel:
                unklar.append(teil)
            elif not wert:
                leer.append(schluessel)
            else:
                felder[schluessel] = wert
        return felder, unklar, leer

    def _auftrag_zeilen(self, felder):
        """[TE] Box in der Box (Gesamtplan Punkt 6): Angaben zur Fahrt stehen
        unter FAHRT; eingeschaltete Module rechnen mit (z. B. Fahrtzeit)."""
        fahrt = ("entfernung", "verkehrsmittel", "beladung")
        zeilen = [f"  {schoen(k)}: {v}" for k, v in felder.items() if k not in fahrt]
        teile = [f"{schoen(k)}: {felder[k]}" for k in fahrt if k in felder]
        if teile:
            zeilen.append("  fahrt: " + " · ".join(teile))
        for name, text in (self.module.fuer_auftrag(felder) if self.module else []):
            zeilen.append(f"    {name} (Modul, nicht gespeichert): {text}")
        return zeilen

    def _auftrag_beginnen(self, rest):
        felder, unklar, leer = self._felder(rest)
        hinweis = ""
        if unklar:
            hinweis += f"Nicht zuordnen konnte ich: {'; '.join(unklar)}  (Form: feld=wert)\n"
        if leer:
            hinweis += f"Leer gelassen (zählt nicht als Wert): {', '.join(schoen(f) for f in leer)}\n"
        return hinweis + self._auftrag(felder)

    def _auftrag(self, felder, wahl=None):
        fehlt = [f for f in PFLICHTFELDER["auftrag"] if not felder.get(f)]
        if fehlt:                                   # nicht raten, nachfragen
            self.wartet = {"art": "pflicht", "felder": felder, "fehlt": fehlt}
            self._schritt("Lücke", "Pflichtangaben fehlen: " + ", ".join(schoen(f) for f in fehlt))
            return (f"Für einen Auftrag fehlt noch: {', '.join(schoen(f) for f in fehlt)}.\n"
                    + self._pflichtfrage(fehlt[0]))
        bezeichnung = f"Auftrag {self.s.anzahl_typ(AUFTRAG_TYP) + 1}"
        bezuege, frage = self._auftrag_bezuege(felder, wahl or {}, lambda w: self._auftrag(felder, w))
        if frage:
            return frage
        zeilen = self._auftrag_zeilen(felder) + self._bezug_zeilen(bezeichnung, bezuege)

        def speichern():
            aid = self.s.neu(bezeichnung, AUFTRAG_TYP, felder, BESTAETIGT, QUELLE_INHABER)
            return [(aid, ERGAENZT)] + self._bezuege_schreiben(aid, bezuege)
        return self._bestaetigen(f"{bezeichnung}\n" + "\n".join(zeilen), speichern)

    # ------------- Aufträge im Beziehungsnetz (ab 1.3, Gesamtplan Punkt 5 und 6) -------------
    def _auftrag_bezuege(self, felder, wahl, weiter):
        """Kunde, Leistung, Ort -> Bezugspunkte. Vorhanden ist ein Eintrag nur bei
        genau gleicher Bezeichnung; passen mehrere, wird nicht geraten, sondern
        gefragt (wahl: feld -> gewählte id, None = neuer Eintrag; weiter(wahl)
        macht nach der Antwort weiter). Liefert ([(feld, wert, eintrag oder None)], frage)."""
        bezuege = []
        for feld in AUFTRAG_BEZUEGE:
            wert = (felder.get(feld) or "").strip()
            if not wert:
                continue
            if feld in wahl:
                bezuege.append((feld, wert, self.s.aktuell(wahl[feld]) if wahl[feld] else None))
                continue
            tl = re.sub(r"\s+", " ", wert).lower()
            treffer, gesehen = [], set()
            for e in self.s.aktuelle(ohne=(WORT_TYP, AUFTRAG_TYP)):
                if e["bezeichnung"].lower() != tl or (e["typ"] == INHABER_TYP
                                                      and e["bezeichnung"] == INHABER_PLATZHALTER):
                    continue
                liste = [e]
                if e["typ"] == NAME_TYP:        # [TE] ein Name (z. B. Spitzname) zeigt auf den, der so heißt
                    liste = [x for x in (self.s.aktuell(b["von"]) for b in self.s.beziehungen(nach=e["id"])
                                         if self.a.ist_namenswort(b["typ"])) if x is not None] or [e]
                for x in liste:
                    if x["id"] not in gesehen:
                        gesehen.add(x["id"])
                        treffer.append(x)
            if len(treffer) > 1:
                self._schritt("Lücke", f"{schoen(feld)} „{wert}“ passt zu mehreren Einträgen -> Rückfrage")
                self.wartet = {"art": "bezug_wahl", "feld": feld, "wahl": dict(wahl),
                               "kandidaten": [e["id"] for e in treffer], "weiter": weiter}
                return [], (f"„{wert}“ ({schoen(feld)}) gibt es mehrmals im Speicher. Welcher ist gemeint?\n"
                            + self._nummern(f"{self.f.name(e)} ({self._kennzeichen(e)})" for e in treffer)
                            + "\n(Nummer · neu = ein weiterer Eintrag · abbrechen = nichts speichern)")
            bezuege.append((feld, wert, treffer[0] if treffer else None))
        return bezuege, None

    # ---------------------- Zusammenführung (ab 1.7, Blaupause Regel 2) ----------------------
    def _gleich(self, z):
        """z = {a, b, art, grund, ea, eb}. Erst beide Einträge eindeutig machen
        (bei gleichen Namen: Nummer wählen), dann den Grund (Pflichtangabe), dann vorlegen."""
        for seite in ("a", "b"):
            if "e" + seite in z:
                continue
            treffer = self.a.finde(z[seite])
            if not treffer:
                return f"„{z[seite]}“ steht nicht im Speicher."
            if len(treffer) > 1:
                self._schritt("Lücke", f"„{z[seite]}“ passt zu mehreren Einträgen -> Rückfrage")
                self.wartet = {"art": "eintrag_wahl", "kandidaten": [e["id"] for e in treffer],
                               "weiter": lambda eid, s=seite: self._gleich(dict(z, **{"e" + s: eid}))}
                return (f"„{z[seite]}“ ({'erster' if seite == 'a' else 'zweiter'} Eintrag) gibt es mehrmals"
                        " im Speicher. Welcher ist gemeint?\n"
                        + self._nummern(f"{self.f.name(e)} ({self._kennzeichen(e)})" for e in treffer)
                        + "\n(Nummer · abbrechen)")
            z["e" + seite] = treffer[0]["id"]
        if z["ea"] == z["eb"]:
            return "Das ist derselbe Eintrag – da gibt es nichts zusammenzuführen."
        if not z["grund"]:                      # Blaupause: Eingang = zwei Einträge + Grund
            self.wartet = {"art": "zf_grund", "z": z}
            self._schritt("Lücke", "Grund fehlt -> Rückfrage")
            frage = "Warum sind sie nicht dasselbe?" if z["art"] == WIDERLEGT else "Woran erkennst du das?"
            return f"{frage}  (ein kurzer Grund · 'abbrechen' = nichts speichern)"
        return self._gleich_vorlegen(z)

    def _antwort_zf_grund(self, w, text, antwort):
        if not text.strip():
            return "Eine leere Eingabe ist kein Grund.  ('abbrechen' = nichts speichern)"
        if self._andere_absicht(text, aussagen=False):
            return self._verlassen(text)
        self.wartet = None
        return self._gleich_vorlegen(dict(w["z"], grund=text.strip().rstrip(".")))

    def _antwort_eintrag_wahl(self, w, text, antwort):
        nr = self._wahl(antwort, len(w["kandidaten"]), ja_erlaubt=False)
        if nr is None:
            if self._andere_absicht(text):
                return self._verlassen(text)
            return f"Bitte eine Nummer (1 bis {len(w['kandidaten'])}) oder abbrechen eingeben."
        self.wartet = None
        if nr < 0:
            return "Nicht gespeichert."
        return w["weiter"](w["kandidaten"][nr])

    def _gleich_vorlegen(self, z):
        ea, eb, art, grund = self.s.aktuell(z["ea"]), self.s.aktuell(z["eb"]), z["art"], z["grund"]
        vorhanden = [zf for zf, partner in self.a.zusammenfuehrungen(ea["id"])
                     if [p["id"] for p in partner] == [eb["id"]]]
        zf = vorhanden[-1] if vorhanden else None
        wort = {VERMUTET: "vermutet", BESTAETIGT: "bestätigt", WIDERLEGT: "widerlegt"}[art]
        paar = (f"{self.f.name(ea)} ({self._kennzeichen(ea)}) und "
                f"{self.f.name(eb)} ({self._kennzeichen(eb)})")
        if zf is not None and zf["status"] == art:
            return f"Das steht schon im Speicher ({zf['bezeichnung']}, {wort})."
        if zf is not None and zf["status"] == BESTAETIGT and art == VERMUTET:
            return (f"{zf['bezeichnung']} ist schon bestätigt – eine Vermutung ersetzt nichts Bestätigtes.\n"
                    f"Zurücknehmen geht mit: {self.f.name(ea)} ist nicht dasselbe wie {self.f.name(eb)}.")
        if zf is None and art == WIDERLEGT:
            zeilen = [f"Festhalten: {paar} sind nicht dasselbe.", f"Grund: {grund}"]
        elif zf is None:
            zeilen = [f"Zusammenführung ({wort}): {paar}", f"Grund: {grund}",
                      "Beide Einträge bleiben unverändert – es entsteht ein eigener Eintrag.",
                      f"Rücknehmbar mit: {self.f.name(ea)} ist nicht dasselbe wie {self.f.name(eb)}."]
        else:
            zeilen = [f"{zf['bezeichnung']}: {paar}", f"bisher: {zf['status']} -> jetzt: {wort}",
                      f"Grund: {grund}", "Der alte Stand bleibt erhalten, der neue verweist darauf."]

        def speichern():
            if zf is not None:
                inhalt = dict(json.loads(zf["inhalt"]), grund=grund)
                self.s.neue_fassung(zf, zf["bezeichnung"], inhalt, art, QUELLE_INHABER)
                return [(zf["id"], WIDERSPRICHT if art == WIDERLEGT else BESTAETIGT_WIRKUNG)], "Gespeichert."
            bez = f"Zusammenführung {self.s.anzahl_typ(ZUSAMMEN_TYP) + 1}"
            zid = self.s.neu(bez, ZUSAMMEN_TYP, {"grund": grund}, art, QUELLE_INHABER,
                             entstanden_aus=[ea["fassung"], eb["fassung"]])
            for e in (ea, eb):
                self.s.neue_beziehung(zid, UMFASST, e["id"], BESTAETIGT, QUELLE_INHABER)
            return [(zid, ERGAENZT)], f"Gespeichert als {bez}."
        return self._bestaetigen("\n".join(zeilen), speichern)

    def _antwort_bezug_wahl(self, w, text, antwort):
        if antwort == "neu":
            gewaehlt = None
        else:
            nr = self._wahl(antwort, len(w["kandidaten"]), ja_erlaubt=False)
            if nr is None:
                if self._andere_absicht(text):
                    return self._verlassen(text)
                return f"Bitte eine Nummer (1 bis {len(w['kandidaten'])}), neu oder abbrechen eingeben."
            if nr < 0:
                self.wartet = None
                return "Nicht gespeichert."
            gewaehlt = w["kandidaten"][nr]
        self.wartet = None
        return w["weiter"](dict(w["wahl"], **{w["feld"]: gewaehlt}))

    def _bezug_zeilen(self, bezeichnung, bezuege):
        """Was beim Speichern ins Beziehungsnetz kommt - vorher sichtbar."""
        if not bezuege:
            return []
        zeilen = ["  Im Beziehungsnetz:"]
        for feld, wert, e in bezuege:
            woher = f"vorhanden: {self._kennzeichen(e)}" if e is not None else "neu"
            name = self.f.name(e) if e is not None else wert
            zeilen.append(f"    {self.f.wort(feld)} von {bezeichnung}: {name}  ({woher})")
        if any(e is not None for f, w, e in bezuege):
            zeilen.append("  Ist ein „vorhanden“ jemand anderes: nein, dann mit genauerem Namen eingeben.")
        return zeilen

    def _bezuege_schreiben(self, aid, bezuege, ersetzen=False):
        """Bezugspunkte anlegen (wenn neu) und mit dem Auftrag verbinden.
        ersetzen=True (ändern): die alte Beziehung bleibt erhalten ("veraltet")."""
        wirkungen, neu_angelegt = [], {}
        for feld, wert, e in bezuege:
            if self.s.wort(feld) is None:
                wirkungen.append((self._wortknoten(feld), ERGAENZT))
            if e is not None:
                ziel = e["id"]
            else:                               # [TE] gleicher neuer Name im selben Auftrag = ein Eintrag
                schluessel = re.sub(r"\s+", " ", wert).lower()
                if schluessel not in neu_angelegt:
                    neu_angelegt[schluessel] = self.s.neu(wert, UNBESTIMMT, {}, BESTAETIGT, QUELLE_INHABER)
                ziel = neu_angelegt[schluessel]
            alte = self.s.beziehungen(von=aid, typen=[feld]) if ersetzen else []
            if alte:
                ids = self.s.ersetze_beziehungen(alte, [(aid, feld, ziel)], BESTAETIGT, QUELLE_INHABER)
                wirkungen += [(b["id"], MACHT_VERALTET) for b in alte]
            else:
                ids = [self.s.neue_beziehung(aid, feld, ziel, BESTAETIGT, QUELLE_INHABER)]
            wirkungen += [(i, ERGAENZT) for i in ids]
        return wirkungen

    def _aendern(self, ziel_text, rest, wahl=None):
        ziel, meldung = self._eindeutig(ziel_text)
        if meldung:
            return meldung
        felder, unklar, leer = self._felder(rest)
        if unklar:
            return (f"Nicht zuordnen konnte ich: {'; '.join(unklar)}\n"
                    f"Form: ändern {ziel['bezeichnung']}: feld=wert")
        if leer:
            return (f"Eine leere Eingabe ist kein Wert ({', '.join(schoen(f) for f in leer)}). "
                    "Nichts geändert.")
        if not felder:
            return f"Was soll geändert werden? Form: ändern {ziel['bezeichnung']}: feld=wert"
        inhalt = json.loads(ziel["inhalt"])
        neue_bezeichnung = felder.pop("bezeichnung", ziel["bezeichnung"])
        neuer_inhalt = dict(inhalt, **felder)
        zeilen = []
        if neue_bezeichnung != ziel["bezeichnung"]:
            zeilen.append(f"  bezeichnung: {ziel['bezeichnung']} -> {neue_bezeichnung}")
        zeilen += [f"  {schoen(k)}: {inhalt.get(k, '(leer)')} -> {v}"
                   for k, v in felder.items() if inhalt.get(k) != v]
        if not zeilen:
            return "Da ändert sich nichts."
        bezuege = []
        if ziel["typ"] == AUFTRAG_TYP:              # [TE] ab 1.3: geänderte Bezüge im Netz mitändern
            geaendert = {k: v for k, v in felder.items() if k in AUFTRAG_BEZUEGE and inhalt.get(k) != v}
            bezuege, frage = self._auftrag_bezuege(geaendert, wahl or {},
                                                   lambda w: self._aendern(ziel_text, rest, w))
            if frage:
                return frage
            zeilen += self._bezug_zeilen(neue_bezeichnung, bezuege)

        def speichern():
            self.s.neue_fassung(ziel, neue_bezeichnung, neuer_inhalt, BESTAETIGT, QUELLE_INHABER)
            return [(ziel["id"], PRAEZISIERT)] + self._bezuege_schreiben(ziel["id"], bezuege, ersetzen=True)
        return self._bestaetigen(
            f"Änderung an {ziel['bezeichnung']}:\n" + "\n".join(zeilen)
            + "\nDer alte Stand bleibt erhalten, der neue verweist darauf.", speichern)


# =============================================================================
#  BEDIENOBERFLÄCHE  (Modul M1: Eingabe, Ansicht, Entscheidung)
# =============================================================================
def einstellungen_pfad():
    """[TE] ab 1.29: luna-einstellungen.json - in der Testfassung die Kopie im Ordner 'Test-1.29'."""
    if TESTFASSUNG:
        return os.path.join(programmordner(), TEST_ORDNER, EINSTELLUNGEN_DATEI)
    return os.path.join(programmordner(), EINSTELLUNGEN_DATEI)


def test_vorbereiten():
    """[TE] ab 1.29: Testfassung - bei jedem Start eine FRISCHE Kopie von Einstellungen und Speicher im Ordner
    'Test-1.29'. Dein echter Speicher und deine echten Einstellungen werden nur gelesen (SQLite-Sicherung, auch
    wenn die normale Luna gerade läuft). Liefert den Test-Ordner."""
    import pathlib
    ordner = os.path.join(programmordner(), TEST_ORDNER)
    os.makedirs(ordner, exist_ok=True)
    try:
        with open(os.path.join(programmordner(), EINSTELLUNGEN_DATEI), encoding="utf-8") as f:
            daten = json.load(f)
    except Exception:
        daten = {}
    daten = daten if isinstance(daten, dict) else {}
    ziel = os.path.join(ordner, SPEICHER_DATEI)
    for alt in (ziel, ziel + "-journal", ziel + "-wal", ziel + "-shm"):
        if os.path.exists(alt):
            try:
                os.remove(alt)
            except PermissionError:
                raise RuntimeError("Die Testfassung läuft schon in einem anderen Fenster – bitte das andere "
                                   "Test-Fenster zuerst schließen.") from None
    echt = os.path.join(daten.get("speicherort") or "", SPEICHER_DATEI)
    if daten.get("speicherort") and os.path.exists(echt) and os.path.getsize(echt) > 0:
        quelle = sqlite3.connect(pathlib.Path(echt).resolve().as_uri() + "?mode=ro", uri=True)
        kopie = sqlite3.connect(ziel)
        try:
            quelle.backup(kopie)
        finally:
            kopie.close()
            quelle.close()
    daten["speicherort"] = ordner
    einstellungen_speichern(daten)              # geht in der Testfassung in die Kopie
    return ordner


def einstellungen_laden():
    try:
        with open(einstellungen_pfad(), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def einstellungen_speichern(daten):
    pfad = einstellungen_pfad()                 # [TE] ab 1.29: Testfassung schreibt in ihre Kopie
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    neu = pfad + ".neu"                         # [TE] ab 1.24: erst ganz schreiben, dann austauschen - so liest
    try:                                        # niemand (Vorlesen, Übersicht) eine halb geschriebene Datei
        with open(neu, "w", encoding="utf-8") as f:
            json.dump(daten, f, ensure_ascii=False, indent=2)
        os.replace(neu, pfad)
    except OSError:
        with open(pfad, "w", encoding="utf-8") as f:
            json.dump(daten, f, ensure_ascii=False, indent=2)


def speicherort(root):
    """Gesamtplan Punkt 1: beim ersten Start den Speicherort wählen. Danach
    merkt Luna ihn sich in luna-einstellungen.json neben dem Programm."""
    from tkinter import filedialog, messagebox
    daten = einstellungen_laden()
    ordner = daten.get("speicherort")
    while True:
        if ordner and os.path.isdir(ordner):
            pfad = os.path.join(ordner, SPEICHER_DATEI)
            zustand = Speicher.pruefe_datei(pfad) if os.path.exists(pfad) else "neu"
            if zustand == "beschädigt" and neueste_schattenkopie(pfad) is None:
                zustand = "alt"                     # nichts zum Zurückholen: Datei unverändert lassen
            if zustand != "alt":
                if daten.get("speicherort") != ordner:
                    daten["speicherort"] = ordner
                    einstellungen_speichern(daten)
                return ordner
            messagebox.showwarning(KI_NAME, f"In diesem Ordner liegt eine Datei '{SPEICHER_DATEI}',\n"
                                            "die ich nicht als Luna-Speicher lesen kann. Ich lasse sie "
                                            "unverändert.\nBitte wähle einen anderen Ordner.")
        elif ordner:
            messagebox.showwarning(KI_NAME, f"Der Speicherort\n{ordner}\nist nicht erreichbar. "
                                            "Bitte wähle ihn neu.")
        vorschlag = os.path.join(programmordner(), "Luna-Speicher")
        messagebox.showinfo(f"{KI_NAME} – Speicherort",
                            "Willkommen! Wähle jetzt den Ordner, in dem ich mein Wissen speichere.\n"
                            "Er bleibt auf diesem PC.\n\n"
                            f"Abbrechen = mein Vorschlag:\n{vorschlag}")
        gewaehlt = filedialog.askdirectory(parent=root, title="Ordner für Lunas Wissen wählen",
                                           initialdir=programmordner(), mustexist=False)
        ordner = os.path.normpath(gewaehlt) if gewaehlt else vorschlag
        os.makedirs(ordner, exist_ok=True)


class Ansicht:
    """Modul M1.2: Bestand -> Aufbereitung -> Oberfläche -> Mensch. Liest nur -
    die Übersicht ist eine Ansicht, keine eigene Logik (Gesamtplan Punkt 11, 12)."""

    def __init__(self, tuer, schattenkopie=None):
        self.t, self.schattenkopie = tuer, schattenkopie

    def bloecke(self):
        t, s = self.t, self.t.s
        z = s.zaehle()
        mehr = lambda n, eins, viele: f"{n} {eins if n == 1 else viele}"  # noqa: E731
        bloecke = [("WISSEN", [mehr(z["bezugspunkte"], "Bezugspunkt", "Bezugspunkte") + " · "
                               + mehr(z["beziehungen"], "Beziehung", "Beziehungen"),
                               f"heute neu: {z['heute']}"])]
        if z["vermutungen"]:
            bloecke.append(("ZU PRÜFEN", [f"{z['vermutungen']} Vermutung" + ("en" if z["vermutungen"] > 1 else ""),
                                          "-> prüfe vermutungen"]))
        auftraege = s.aktuelle(nur=AUFTRAG_TYP)
        if auftraege:
            zeilen = [f"{len(auftraege)} gespeichert"]
            for e in auftraege[-3:]:
                felder = json.loads(e["inhalt"])
                zeilen.append(" · ".join(x for x in (e["bezeichnung"], felder.get("kunde"),
                                                     felder.get("leistung")) if x))
                for name, text in (t.module.fuer_auftrag(felder) if t.module else []):
                    zeilen.append("  Fahrt: " + text.split(" (Annahme")[0])
            bloecke.append(("AUFTRÄGE", zeilen))
        kern = len([m for m in MODULE if m.gilt_unter == "LUNA"])
        module = [f"{kern} Module ({len(MODULE)} mit Untermodulen)",
                  f"Sprachzentrum: {t.z.text() if t.z else 'aus'}"]
        for e in (t.module.gefunden if t.module else []):
            module.append(f"{t.module.name(e)}: {t.module.zustand_text(e)}")
        bloecke.append(("MODULE", module))
        vl = t.vorleser                         # [TE] ab 1.12: Vorlesen und Diktat (Plan J)
        if vl is not None and vl.zustand():
            bloecke.append(("VORLESEN", [vl.zustand(), "-> stopp" if vl.laeuft else "-> lies weiter"]))
        if t.spracheingabe is not None and t.spracheingabe.hoert:   # [TE] ab 1.13
            bloecke.append(("SPRACHEINGABE", ["hört zu …", "-> Pause machen oder Fertig"]))
        if t.diktat is not None:
            bloecke.append(("DIKTAT", [f"{t.diktat['datei'][:-4]} · {t.diktat['zeilen']} Zeile(n)", "-> Diktat Ende"]))
        try:                                    # [TE] ab 1.23: Regelbox und Ausgang
            regeln = t._regeln()
            if regeln:
                bloecke.append(("REGELN", [f"{len(regeln)} Regel" + ("n" if len(regeln) != 1 else ""),
                                           "-> zeige regeln · prüfe regeln"]))
            raus = t._freigaben()
            if raus:
                bloecke.append(("AUSGANG", [f"{len(raus)} freigegeben (Kopie im Ordner '{ORDNER_AUSGANG}')",
                                            "-> zeige ausgang"]))
        except Exception:
            pass
        try:                                    # [TE] ab 1.24: Lernen aus Texten
            lernen = t._lern_laden()
            if lernen["pruef"] or lernen["erklaer"]:
                bloecke.append(("AUS TEXTEN", [f"Prüfliste: {len(lernen['pruef'])} offen", "-> zeige prüfliste",
                                               f"Erklär-Liste: {len(lernen['erklaer'])} Sätze",
                                               "-> zeige erklärliste"]))
        except Exception:
            pass
        if self.schattenkopie:
            bloecke.append(("SICHERUNG", [f"Schattenkopie: {kurzzeit(self.schattenkopie)[:16]}"]))
        return bloecke


class TkEingabe:
    """Einfaches Eingabefeld (Tk). Gilt auf anderen Systemen und als Ersatz, wenn
    das Windows-Feld nicht angelegt werden kann. Die Windows-Spracheingabe (Win+H)
    kann hier nichts einfügen."""
    art = "einfach"

    def __init__(self, eltern, schrift, beim_senden):
        import tkinter as tk
        self.feld = tk.Entry(eltern, font=schrift)
        self.feld.pack(side="left", fill="x", expand=True, ipady=5)
        self.feld.bind("<Return>", lambda ereignis: beim_senden())

    def text(self):
        return self.feld.get()

    def leeren(self):
        self.feld.delete(0, "end")

    def sperren(self, gesperrt):
        self.feld.configure(state="disabled" if gesperrt else "normal")

    def fokus(self):
        self.feld.focus_set()

    def setzen(self, t):                    # [TE] ab 1.13: Text aus der Spracheingabe
        self.feld.delete(0, "end")
        self.feld.insert(0, t)


class _Win32:
    """Die wenigen Windows-Funktionen für das Eingabefeld (nur Standardbibliothek)."""

    def __init__(self):
        import ctypes
        from ctypes import wintypes as w
        self._ct = ctypes
        user32 = ctypes.WinDLL("user32", use_last_error=True)
        gdi32 = ctypes.WinDLL("gdi32")
        kernel32 = ctypes.WinDLL("kernel32")
        ole32 = ctypes.WinDLL("ole32")
        i = ctypes.c_int

        def fn(dll, name, ergebnis, *argumente):
            f = getattr(dll, name)
            f.restype, f.argtypes = ergebnis, argumente
            return f
        self.CreateWindowExW = fn(user32, "CreateWindowExW", w.HWND, w.DWORD, w.LPCWSTR, w.LPCWSTR,
                                  w.DWORD, i, i, i, i, w.HWND, w.HMENU, w.HINSTANCE, w.LPVOID)
        self.SendMessageW = fn(user32, "SendMessageW", w.LPARAM, w.HWND, w.UINT, w.WPARAM, w.LPARAM)
        self.MoveWindow = fn(user32, "MoveWindow", w.BOOL, w.HWND, i, i, i, i, w.BOOL)
        self.SetFocus = fn(user32, "SetFocus", w.HWND, w.HWND)
        self.GetFocus = fn(user32, "GetFocus", w.HWND)
        self.EnableWindow = fn(user32, "EnableWindow", w.BOOL, w.HWND, w.BOOL)
        self.IsWindow = fn(user32, "IsWindow", w.BOOL, w.HWND)
        self.DestroyWindow = fn(user32, "DestroyWindow", w.BOOL, w.HWND)
        self.GetWindowTextLengthW = fn(user32, "GetWindowTextLengthW", i, w.HWND)
        self.GetWindowTextW = fn(user32, "GetWindowTextW", i, w.HWND, w.LPWSTR, i)
        self.SetWindowTextW = fn(user32, "SetWindowTextW", w.BOOL, w.HWND, w.LPCWSTR)
        self.CreateFontW = fn(gdi32, "CreateFontW", w.HFONT, i, i, i, i, i, w.DWORD, w.DWORD, w.DWORD,
                              w.DWORD, w.DWORD, w.DWORD, w.DWORD, w.DWORD, w.LPCWSTR)
        self.DeleteObject = fn(gdi32, "DeleteObject", w.BOOL, w.HGDIOBJ)
        self.GetModuleHandleW = fn(kernel32, "GetModuleHandleW", w.HMODULE, w.LPCWSTR)
        self.OleInitialize = fn(ole32, "OleInitialize", ctypes.c_long, w.LPVOID)

    def fehler(self):
        return self._ct.get_last_error()

    def text(self, hwnd):
        n = self.GetWindowTextLengthW(hwnd)
        if n <= 0:
            return ""
        puffer = self._ct.create_unicode_buffer(n + 1)
        self.GetWindowTextW(hwnd, puffer, n + 1)
        return puffer.value


class WindowsEingabe:
    """[TE] Echtes Windows-Eingabefeld (wie im Editor) statt des Tk-Felds: Nur in so
    ein Feld kann die Windows-Spracheingabe (Win+H) schreiben. Enter schickt ab -
    Luna schaut alle 0,1 s nach, ob ein Zeilenumbruch dazukam (auch "neue Zeile"
    beim Diktieren schickt also ab). Eingefügter Text mit Zeilenumbrüchen mitten
    drin wird nur zu einer Zeile, damit du ihn noch ändern kannst. Klappt das
    Anlegen nicht, nimmt das Fenster das einfache Tk-Feld."""
    art = "windows"
    ZEILEN = 2                          # [TE] sichtbare Zeilen, langes Diktat bricht um
    TAKT_MS = 100
    RAND = 2                            # schmaler Tk-Rand ums Feld: zeigt beim Hineinfahren den Textcursor
    WS_CHILD, WS_VISIBLE, WS_TABSTOP, WS_EX_CLIENTEDGE = 0x40000000, 0x10000000, 0x00010000, 0x0200
    ES_MULTILINE, ES_AUTOVSCROLL, ES_WANTRETURN = 0x0004, 0x0040, 0x1000
    WM_SETFONT, EM_GETSEL, EM_SETSEL, EM_SCROLLCARET = 0x0030, 0x00B0, 0x00B1, 0x00B7
    EM_SETMARGINS, EC_LEFTMARGIN, EC_RIGHTMARGIN = 0x00D3, 0x0001, 0x0002

    def __init__(self, eltern, schrift, beim_senden, api=None):
        import tkinter as tk
        from tkinter import font as tkfont
        self.beim_senden = beim_senden
        self.hwnd = None
        self.schrift_gdi = None
        self._vorher = ""                   # Feldinhalt bei der letzten Prüfung (ohne Umbrüche)
        self._auswahl = (0, 0)              # Markierung bei der letzten Prüfung (UTF-16-Stellen)
        self.api = api if api is not None else _Win32()
        zeile = tkfont.Font(root=eltern, font=schrift).metrics("linespace")
        self.rahmen = tk.Frame(eltern, height=self.ZEILEN * zeile + 12 + 2 * self.RAND, cursor="xterm")
        self.rahmen.pack(side="left", fill="x", expand=True)
        try:
            self._anlegen(schrift)
        except Exception:
            self._weg()
            raise
        self.rahmen.bind("<Configure>", self._groesse)
        self.rahmen.after(self.TAKT_MS, self._pruefen)

    def _anlegen(self, schrift):
        a = self.api
        try:
            a.OleInitialize(None)       # die Diktier-Schnittstelle (TSF) braucht COM; schadet nicht
        except Exception:
            pass
        self.rahmen.update_idletasks()
        stil = (self.WS_CHILD | self.WS_VISIBLE | self.WS_TABSTOP
                | self.ES_MULTILINE | self.ES_AUTOVSCROLL | self.ES_WANTRETURN)
        r = self.RAND
        self.hwnd = a.CreateWindowExW(self.WS_EX_CLIENTEDGE, "EDIT", "", stil, r, r,
                                      max(1, self.rahmen.winfo_width() - 2 * r),
                                      max(1, self.rahmen.winfo_reqheight() - 2 * r),
                                      self.rahmen.winfo_id(), None, a.GetModuleHandleW(None), None)
        if not self.hwnd:
            raise OSError(f"Windows-Feld nicht angelegt (Fehler {a.fehler()})")
        pixel = -max(8, round(schrift[1] * float(self.rahmen.tk.call("tk", "scaling"))))
        self.schrift_gdi = a.CreateFontW(pixel, 0, 0, 0, 400, 0, 0, 0, 1, 0, 0, 5, 0, schrift[0])
        if self.schrift_gdi:
            a.SendMessageW(self.hwnd, self.WM_SETFONT, self.schrift_gdi, 1)
        a.SendMessageW(self.hwnd, self.EM_SETMARGINS, self.EC_LEFTMARGIN | self.EC_RIGHTMARGIN,
                       6 | (6 << 16))
        probe = "Probe äöüß"            # Schreiben und Lesen muss klappen, sonst das einfache Feld
        a.SetWindowTextW(self.hwnd, probe)
        if a.text(self.hwnd) != probe:
            raise OSError("Windows-Feld liest nicht richtig")
        a.SetWindowTextW(self.hwnd, "")

    def _weg(self):
        try:
            if self.hwnd:
                self.api.DestroyWindow(self.hwnd)
            if self.schrift_gdi:
                self.api.DeleteObject(self.schrift_gdi)
        except Exception:
            pass
        self.hwnd = None
        self.rahmen.destroy()

    def _da(self):
        return bool(self.hwnd) and bool(self.api.IsWindow(self.hwnd))

    def _groesse(self, ereignis):
        try:
            if self._da():
                r = self.RAND
                self.api.MoveWindow(self.hwnd, r, r, max(1, ereignis.width - 2 * r),
                                    max(1, ereignis.height - 2 * r), True)
        except Exception:
            pass

    @staticmethod
    def _einzeilig(t):
        return re.sub(r"\s*[\r\n]+\s*", " ", t).replace("\t", " ").strip()

    def _setzen(self, t):
        a = self.api
        self._auswahl = (0, 0)
        a.SetWindowTextW(self.hwnd, t)
        ende = a.GetWindowTextLengthW(self.hwnd)
        a.SendMessageW(self.hwnd, self.EM_SETSEL, ende, ende)
        a.SendMessageW(self.hwnd, self.EM_SCROLLCARET, 0, 0)

    def _merkzettel(self):
        """Hat das Windows-Feld den Cursor, merkt sich Tk das Feld als "zuletzt benutzt".
        Sonst gäbe Tk den Cursor nach dem Zurückwechseln (Alt+Tab) an den Verlauf."""
        try:
            if self.api.GetFocus() == self.hwnd and self.rahmen.focus_lastfor() is not self.rahmen:
                self.rahmen.focus_set()     # ändert nur Tks Merkzettel, der Windows-Cursor bleibt
        except Exception:
            pass

    def _markierung_ersetzt(self, roh):
        """Enter bei markiertem Text: Windows ersetzt die Markierung durch den Umbruch.
        Dann gilt der ganze Text von vorher - nichts geht verloren."""
        a, e = self._auswahl
        if a >= e:
            return False
        b = self._vorher.encode("utf-16-le")
        vor, nach = b[:2 * a].decode("utf-16-le", "replace"), b[2 * e:].decode("utf-16-le", "replace")
        return roh in (vor + "\r\n" + nach, vor + "\n" + nach, vor + "\r" + nach)

    def _pruefen(self):
        try:
            if not self._da():
                return                  # Fenster ist zu
            self._merkzettel()
            roh = self.api.text(self.hwnd)
            if "\n" in roh or "\r" in roh:
                ersetzt = self._markierung_ersetzt(roh)
                # Enter: nur ein Umbruch kam dazu (auch statt einer Markierung), oder der Text
                # endet mit einem Umbruch. Sonst (z. B. eingefügte Adresse über zwei Zeilen)
                # nur zu einer Zeile machen, damit du sie noch ändern kannst.
                enter = (ersetzt or re.sub(r"[\r\n]+", "", roh) == self._vorher
                         or re.search(r"[\r\n][ \t]*$", roh) is not None)
                sauber = self._einzeilig(self._vorher if ersetzt else roh)
                self._setzen(sauber)
                self._vorher = sauber
                if enter:
                    self.beim_senden()
            else:
                self._vorher = roh
                r = self.api.SendMessageW(self.hwnd, self.EM_GETSEL, 0, 0)
                self._auswahl = (0, 0) if r == -1 else (r & 0xFFFF, (r >> 16) & 0xFFFF)
        except Exception:
            pass                        # [TE] die Prüfung darf Luna nie stören
        try:
            self.rahmen.after(self.TAKT_MS, self._pruefen)
        except Exception:
            pass

    def text(self):
        try:
            return self._einzeilig(self.api.text(self.hwnd)) if self._da() else ""
        except Exception:
            return ""

    def leeren(self):
        try:
            if self._da():
                self._setzen("")
        except Exception:
            pass

    def sperren(self, gesperrt):
        try:
            if self._da():
                self.api.EnableWindow(self.hwnd, not gesperrt)
        except Exception:
            pass

    def fokus(self):
        try:
            if self._da():
                self.api.SetFocus(self.hwnd)
        except Exception:
            pass

    def setzen(self, t):                    # [TE] ab 1.13: Text aus der Spracheingabe
        try:
            if self._da():
                t = self._einzeilig(t)
                self._setzen(t)
                self._vorher = t
        except Exception:
            pass


# =============================================================================
#  UNIVERSUM  (ab 1.27) - dein Beziehungsnetz als Bild: ein Punkt in der Mitte, Ringe drumherum
#  (wie im Jarvis-Bild). Nur Anzeige - liest über die TÜR, ändert nichts.
# =============================================================================
UNI_HINTERGRUND = "#04070d"
UNI_FARBEN = {"privat": "#4d9dff", "Arbeit": "#ffb347", "öffentlich": "#6dff9e"}
FARBE_GRUND, FARBE_SPALTE, FARBE_LEISTE, FARBE_RAND = "#f6f6f9", "#f1f2f7", "#eceef4", "#dde0e8"   # [TE] ab 1.29
FARBE_CHIP = {"privat": ("#fde4e4", "#b3261e"), "Arbeit": ("#fbf1cc", "#7a5d00"), "öffentlich": ("#e3f4e5", "#2e7d32")}
UNI_FARBEN = {"privat": "#ff5f6d", "Arbeit": "#ffd84d", "öffentlich": "#6dff9e"}   # [TE] ab 1.29: rot · gelb · grün
UNI_MARKIERT = "#ffa64d"                  # [TE] ab 1.29: was an einem markierten Knotenpunkt hängt
UNI_DATEI, UNI_OHNE, UNI_MITTE = "#c792ff", "#46e0f0", "#e8fbff"
UNI_LINIE, UNI_QUER, UNI_LEUCHT = "#1d5d70", "#143642", "#7fe9ff"
UNI_SCHRIFT = "Segoe UI" if os.name == "nt" else "DejaVu Sans"


def farbe_mischen(farbe, hinten, anteil):
    """[TE] anteil (0..1) von farbe, der Rest von hinten - so „leuchten“ die Punkte auf dunklem Grund."""
    a = [int(farbe[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hinten[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{max(0, min(255, round(x * anteil + y * (1 - anteil)))):02x}" for x, y in zip(a, b))


def universum_anordnen(daten, breite, hoehe, rand=40):
    """[TE] ab 1.27: rund anordnen wie im Jarvis-Bild - die Mitte, Ring 1 = direkt verbunden, Ring 2 … Jeder Ast
    bekommt so viel vom Kreis, wie er Punkte trägt. Reine Rechnung. Liefert ({id: (x, y)}, [Ring-Radien])."""
    knoten, mitte = daten["knoten"], daten["mitte"]
    cx, cy = breite / 2, hoehe / 2
    tiefe = max((k["ring"] for k in knoten.values()), default=0)
    r_max = max(10.0, min(breite, hoehe) / 2 - rand)
    stufen = {1: (1.0,), 2: (0.52, 1.0), 3: (0.38, 0.7, 1.0)}.get(tiefe, tuple((i + 1) / max(tiefe, 1)
                                                                             for i in range(tiefe)))
    kinder = {}
    for k in knoten.values():
        if k["eltern"] is not None and k["eltern"] in knoten:
            kinder.setdefault(k["eltern"], []).append(k["id"])
    gewicht = {}

    def wiegen(i):
        gewicht[i] = max(1, sum(wiegen(c) for c in kinder.get(i, [])))
        return gewicht[i]
    wiegen(mitte)
    for i, liste in kinder.items():             # große und kleine Äste abwechselnd - der größte oben
        liste.sort(key=lambda j: (-gewicht[j], -knoten[j]["grad"], knoten[j]["name"].lower()))
        kinder[i] = [liste[n // 2] if n % 2 == 0 else liste[-(n // 2) - 1] for n in range(len(liste))]
    pos = {mitte: (cx, cy)}

    def anteile(kids):                          # jeder Ast mindestens einen halben gleichen Anteil
        gesamt = sum(gewicht[c] for c in kids)
        extra = gesamt / max(1, len(kids))
        return [(gewicht[c] + extra) / (gesamt + extra * len(kids)) for c in kids]

    def verteilen(i, von, bis):
        kids = kinder.get(i, [])
        a = von
        for c, teil in zip(kids, anteile(kids)):
            stueck = (bis - von) * teil
            w = a + stueck / 2
            r = r_max * stufen[min(knoten[c]["ring"], len(stufen)) - 1]
            pos[c] = (cx + r * math.cos(w), cy + r * math.sin(w))
            verteilen(c, a, a + stueck)
            a += stueck
    erste = kinder.get(mitte, [])
    anfang = -math.pi / 2 - (math.pi * anteile(erste)[0] if erste else 0)
    verteilen(mitte, anfang, anfang + 2 * math.pi)
    return pos, [r_max * s for s in stufen[:tiefe]]


class UniversumBild:
    """[TE] ab 1.27: zeichnet das Universum auf eine Leinwand (Tk-Canvas). klein = das Feld rechts: nur Punkte,
    Klick öffnet das große Fenster. Groß: Namen und Beziehungswörter, Klick = in die Mitte (mit Bewegung),
    Doppelklick = Einzelheiten, Maus darüber = Verbindungen leuchten. Ein Abtaster kreist wie beim Radar,
    um die Mitte drehen sich Bögen - sonst bleibt alles ruhig."""
    HINWEIS = "Punkt anklicken = in die Mitte · Doppelklick = Einzelheiten · Maus darüber = Verbindungen leuchten"

    def __init__(self, leinwand, holen, klein=False, beim_klick=None, beim_doppelklick=None, melden=None,
                 nach_laden=None):
        self.c, self.holen, self.klein = leinwand, holen, klein
        self.beim_klick, self.beim_doppelklick = beim_klick, beim_doppelklick
        self.melden, self.nach_laden = melden, nach_laden
        self.mitte, self.tiefe, self.daten, self.fehler = None, 2, None, None
        self.pos, self.radien, self.teile, self.linien, self.schilder = {}, [], {}, [], []
        self.kennung, self.ueber, self.letzter_klick, self.verlauf, self.woerter = None, None, None, [], {}
        self.takt = 90 if klein else 50                       # ms je Bild - klein darf gemütlicher sein
        self.zeit, self.abtaster, self.abtast_linie, self.kreisel, self.puls_ring = 0, [], None, [], None
        self._geplant = self._bewegung = self._lebend = None
        self.c.configure(background=UNI_HINTERGRUND, highlightthickness=0, cursor="hand2")
        self.c.bind("<Configure>", lambda ereignis: self._spaeter())
        self.c.bind("<Destroy>", self._weg, add="+")
        self.c.bind("<Button-1>", self._klick)
        if not klein:
            self.c.bind("<Double-Button-1>", self._doppelklick)
            self.c.bind("<Motion>", self._ueber)
        self._lebend = self.c.after(150, self._lebendig)

    # ---------------- Daten ----------------
    def laden(self, mitte=None, tiefe=None, animiert=False, merken=True):
        alt = dict(self.pos) if animiert else None
        try:
            daten = self.holen(mitte, tiefe or self.tiefe)
        except Exception as fehler:            # die Anzeige darf Luna nie stören
            text = str(fehler) or type(fehler).__name__
            if self.daten is not None:          # das alte Bild bleibt stehen
                if self.melden:
                    self.melden(f"Gerade nicht möglich: {text}")
                return None
            self.fehler = text
            self.zeichnen()
            return None
        if tiefe:
            self.tiefe = tiefe
        if merken and self.daten is not None and daten["mitte"] != self.daten["mitte"]:
            self.verlauf.append(self.daten["mitte"])
        self.daten, self.fehler, self.mitte = daten, None, daten["mitte"]
        self.zeichnen(alt)
        if self.melden:
            self.melden(self.HINWEIS)
        if self.nach_laden:
            self.nach_laden(self)
        return daten

    def zurueck(self):
        if self.verlauf:
            ziel = self.verlauf.pop()
            if self.laden(ziel, animiert=True, merken=False) is None:
                self.verlauf.append(ziel)

    def auffrischen(self, kennung):
        """klein: nur neu laden, wenn sich im Speicher etwas geändert hat."""
        if kennung != self.kennung:
            self.kennung = kennung
            self.laden(None, merken=False)

    def _spaeter(self):
        if self._geplant is not None:
            self.c.after_cancel(self._geplant)
        self._geplant = self.c.after(120, self._neu_zeichnen)

    def _neu_zeichnen(self):
        self._geplant = None
        if self.daten is not None or self.fehler:
            self.zeichnen()

    def _weg(self, ereignis=None):
        """Leinwand geschlossen: nichts mehr nachplanen."""
        for nr in (self._lebend, self._geplant, self._bewegung):
            if nr is not None:
                try:
                    self.c.after_cancel(nr)
                except Exception:
                    pass
        self._lebend = self._geplant = self._bewegung = None

    # ---------------- Zeichnen ----------------
    def _farbe(self, k):
        if k.get("markiert"):                   # [TE] ab 1.29: markierter Knotenpunkt und was daran hängt
            return UNI_MARKIERT
        if k["ring"] == 0:
            return UNI_MITTE
        if k["typ"] in (TEXT_TYP, FOTO_TYP):
            return UNI_DATEI
        for b in k["bereiche"]:
            if b in UNI_FARBEN:
                return UNI_FARBEN[b]
        return UNI_OHNE

    def _radius(self, k):
        stufe = (6.0, 3.4, 2.4, 2.0) if self.klein else (11.0, 6.5, 4.6, 3.6)
        return stufe[min(k["ring"], 3)] + min(k["grad"], 10) * (0.08 if self.klein else 0.25)

    @staticmethod
    def _kurz(name, laenge):
        return name if len(name) <= laenge else name[:laenge - 1] + "…"

    def zeichnen(self, alt=None):
        c = self.c
        if self._bewegung is not None:
            c.after_cancel(self._bewegung)
            self._bewegung = None
        c.delete("all")
        self.teile, self.linien, self.schilder, self.ueber, self.woerter = {}, [], [], None, {}
        self.abtaster, self.abtast_linie, self.kreisel, self.puls_ring = [], None, [], None
        w, h = max(c.winfo_width(), 60), max(c.winfo_height(), 60)
        if self.daten is None:
            text = f"Universum gerade nicht verfügbar ({self.fehler})" if self.fehler else "…"
            c.create_text(w / 2, h / 2, text=text, fill="#5f8fa0", width=w - 20,
                          font=(UNI_SCHRIFT, 8 if self.klein else 10))
            return
        knoten = self.daten["knoten"]
        anzahl = {}
        for k in knoten.values():
            anzahl[k["ring"]] = anzahl.get(k["ring"], 0) + 1
        self.pos, self.radien = universum_anordnen(self.daten, w, h, 14 if self.klein else 74)
        plan = self._namen_plan(anzahl)
        aussen = plan.get(len(self.radien), (False, False, 0))
        if aussen[0] and aussen[1]:             # Namen außen strahlenförmig: mehr Rand, damit sie ins Bild passen
            self.pos, self.radien = universum_anordnen(self.daten, w, h, 112)
            plan = self._namen_plan(anzahl)
        cx, cy = w / 2, h / 2
        if self.radien:
            self._hud(cx, cy)
        if len(knoten) == 1:
            c.create_text(cx, cy + (34 if self.klein else 70), fill="#4d8091",
                          font=(UNI_SCHRIFT, 7 if self.klein else 9),
                          text="noch nichts verbunden – erzähl mir etwas über dich")
        for von, nach, wort, baum in self.daten["kanten"]:
            if von not in self.pos or nach not in self.pos:
                continue
            if baum:
                self.woerter[nach] = (wort, von)
            farbe, schein = (UNI_LINIE if baum else UNI_QUER), None
            if baum and not self.klein:                 # weicher Schein unter der Linie
                schein = c.create_line(*self.pos[von], *self.pos[nach], width=5, capstyle="round",
                                       fill=farbe_mischen(UNI_LINIE, UNI_HINTERGRUND, 0.4))
            lid = c.create_line(*self.pos[von], *self.pos[nach], fill=farbe,
                                width=(1 if self.klein else 1.4) if baum else 1, dash=() if baum else (2, 3))
            self.linien.append((lid, schein, von, nach, farbe))
            if (not self.klein and baum and wort and knoten[nach]["ring"] == 1 and anzahl.get(1, 0) <= 12):
                (x1, y1), (x2, y2) = self.pos[von], self.pos[nach]
                tid = c.create_text(x1 + (x2 - x1) * 0.6, y1 + (y2 - y1) * 0.6, text=wort, fill="#4d8091",
                                    font=(UNI_SCHRIFT, 7))
                self.schilder.append((tid, von, nach, 0.6))
        for kid, k in sorted(knoten.items(), key=lambda kv: -kv[1]["ring"]):
            x, y = self.pos[kid]
            farbe, r = self._farbe(k), self._radius(k)
            schein = UNI_LEUCHT if k["ring"] == 0 else farbe
            kreise = []
            for faktor, anteil in ((2.6, 0.10), (1.7, 0.28), (1.0, 1.0)):
                rr = r * faktor
                kreise.append((c.create_oval(x - rr, y - rr, x + rr, y + rr, outline="",
                                             fill=farbe_mischen(farbe if faktor == 1.0 else schein,
                                                                UNI_HINTERGRUND, anteil)), rr))
            text, kasten, dx, dy = None, None, 0, 0
            zeigen, gedreht, zeichen = plan.get(k["ring"], (False, False, 22))
            if zeigen:
                text, kasten, dx, dy = self._schild(k, x, y, cx, cy, r, gedreht, zeichen)
            self.teile[kid] = {"kreise": kreise, "text": text, "kasten": kasten, "dx": dx, "dy": dy,
                               "schein": schein}
        x, y = self.pos[self.mitte]
        r = self._radius(knoten[self.mitte])
        self.puls_ring = c.create_oval(x - r * 2.9, y - r * 2.9, x + r * 2.9, y + r * 2.9, outline="#2c8fb0")
        bahnen = [(3.6, 0, 70, 4.0, "#1f6f86", 1 if self.klein else 2),
                  (3.6, 180, 70, 4.0, "#1f6f86", 1 if self.klein else 2)]
        if not self.klein:
            bahnen += [(4.3, 90, 40, -2.5, "#174f60", 1), (4.3, 270, 40, -2.5, "#174f60", 1)]
        for faktor, anfang, breite, tempo, farbe, dicke in bahnen:
            rk = r * faktor
            self.kreisel.append((c.create_arc(x - rk, y - rk, x + rk, y + rk, start=anfang, extent=breite,
                                              style="arc", outline=farbe, width=dicke), anfang, tempo))
        self._drehen()
        if self.daten.get("mehr"):
            c.create_text(w - 8, h - 6, anchor="se", text=f"+{self.daten['mehr']} weitere", fill="#3e6b7a",
                          font=(UNI_SCHRIFT, 7 if self.klein else 8))
        if not self.klein:
            xl = 12
            for name, farbe in (("ohne Bereich", UNI_OHNE), ("privat", UNI_FARBEN["privat"]),
                                ("Arbeit", UNI_FARBEN["Arbeit"]), ("öffentlich", UNI_FARBEN["öffentlich"]),
                                ("Text/Foto", UNI_DATEI)):
                c.create_oval(xl, 12, xl + 8, 20, fill=farbe, outline="")
                t = c.create_text(xl + 12, 16, anchor="w", text=name, fill="#7fa9b8", font=(UNI_SCHRIFT, 8))
                xl = c.bbox(t)[2] + 14
        if alt:
            self._bewegen(alt)

    def _hud(self, cx, cy):
        """Radar-Abtaster, Umlaufbahnen und (groß) der Skalenring außen - wie im Jarvis-Bild."""
        c, r = self.c, self.radien[-1] + (6 if self.klein else 14)
        for breite, anteil in ((40, 0.025), (16, 0.04), (5, 0.06)):
            self.abtaster.append(c.create_arc(cx - r, cy - r, cx + r, cy + r, start=0, extent=breite,
                                              style="pieslice", outline="",
                                              fill=farbe_mischen(UNI_LEUCHT, UNI_HINTERGRUND, anteil)))
        self.abtast_linie = c.create_line(cx, cy, cx + r, cy, fill=farbe_mischen(UNI_LEUCHT, UNI_HINTERGRUND, 0.16))
        for rr in self.radien:
            c.create_oval(cx - rr, cy - rr, cx + rr, cy + rr, outline="#0f2b36", dash=(2, 5))
        if not self.klein:
            r0 = self.radien[-1] + 24
            c.create_oval(cx - r0, cy - r0, cx + r0, cy + r0, outline="#0c2530")
            for grad in range(0, 360, 5):
                lang, w = (10 if grad % 30 == 0 else 4), math.radians(grad)
                c.create_line(cx + r0 * math.cos(w), cy + r0 * math.sin(w), cx + (r0 + lang) * math.cos(w),
                              cy + (r0 + lang) * math.sin(w), fill="#16495a" if grad % 30 == 0 else "#0e2c38")

    def _namen_plan(self, anzahl):
        """Je Ring: (Namen zeigen, strahlenförmig, höchstens so viele Zeichen). Die Mitte immer; groß auch Ring 1
        und - wenn Platz ist - Ring 2. Wird es eng, stehen die Namen strahlenförmig nach außen."""
        plan = {0: (True, False, 30)}
        for ring in range(1, len(self.radien) + 1):
            abstand = 2 * math.pi * self.radien[ring - 1] / max(1, anzahl.get(ring, 0))   # Platz je Punkt
            zeigen = not self.klein and (ring == 1 or (ring == 2 and abstand >= 15))
            gedreht = abstand < 64
            if not gedreht:
                zeichen = 22
            elif ring < len(self.radien):       # innen: nur so lang, wie Platz bis zum nächsten Ring ist
                zeichen = max(6, int((self.radien[ring] - self.radien[ring - 1] - 26) / 6.5))
            else:
                zeichen = 16
            plan[ring] = (zeigen, gedreht, min(22, zeichen))
        return plan

    def _mitte_schild(self, x, y, r, name, farbe, schrift):
        """Der Name der Mitte kommt dahin, wo nichts im Weg ist (Punkte, Namen, Beziehungswörter) - ist rundherum
        alles voll, dicht unter die Mitte. Ein dunkles Schild dahinter hält ihn lesbar."""
        c = self.c
        text = c.create_text(x, y, text=name, fill=farbe, font=schrift)
        im_weg = []
        for kid, t in self.teile.items():        # alle anderen Punkte sind schon gezeichnet
            px, py = self.pos[kid]
            rr = t["kreise"][1][1]
            im_weg.append((px - rr, py - rr, px + rr, py + rr))
            if t["text"]:
                im_weg.append(c.bbox(t["text"]))
        im_weg += [c.bbox(s[0]) for s in self.schilder]

        def frei(b):
            return not any(h and b[0] < h[2] and b[2] > h[0] and b[1] < h[3] and b[3] > h[1] for h in im_weg)
        d = r * 3.6 + 3 if self.klein else r * 4.3 + 5
        wahl = (0, r * (1.7 if self.klein else 2.0), "n")      # rundherum voll: dicht unter die Mitte
        for winkel, anker in ((90, "n"), (270, "s"), (45, "nw"), (135, "ne"), (315, "sw"), (225, "se"), (0, "w"),
                              (180, "e")):
            dx, dy = d * math.cos(math.radians(winkel)), d * math.sin(math.radians(winkel))
            c.coords(text, x + dx, y + dy)
            c.itemconfigure(text, anchor=anker)
            if frei(c.bbox(text)):
                wahl = (dx, dy, anker)
                break
        dx, dy, anker = wahl
        c.coords(text, x + dx, y + dy)
        c.itemconfigure(text, anchor=anker)
        x0, y0, x1, y1 = c.bbox(text)
        kasten = c.create_rectangle(x0 - 4, y0, x1 + 4, y1, fill=UNI_HINTERGRUND, outline="#123845")
        c.tag_raise(text, kasten)
        return text, kasten, dx, dy

    def _schild(self, k, x, y, cx, cy, r, gedreht, zeichen):
        ring = k["ring"]
        groesse = (7 if self.klein else 11) if ring == 0 else (9 if ring == 1 else 8)
        farbe = {0: "#e8fbff", 1: "#bfe9f7"}.get(ring, "#7fa9b8")
        schrift = (UNI_SCHRIFT, groesse, "bold" if ring == 0 else "normal")
        name, winkel = self._kurz(k["name"], zeichen), 0
        if ring == 0:
            return self._mitte_schild(x, y, r, name, farbe, schrift)
        w = math.atan2(y - cy, x - cx)
        dx, dy = math.cos(w) * (r + 7), math.sin(w) * (r + 7)
        if gedreht:                             # eng: Namen strahlenförmig nach außen
            anker, winkel = ("w", -math.degrees(w)) if math.cos(w) >= 0 else ("e", 180 - math.degrees(w))
        elif math.cos(w) > 0.35:
            anker = "w"
        elif math.cos(w) < -0.35:
            anker = "e"
        else:
            anker = "n" if math.sin(w) > 0 else "s"
        try:
            if winkel:
                text = self.c.create_text(x + dx, y + dy, anchor=anker, text=name, fill=farbe, font=schrift,
                                          angle=winkel)
            else:
                text = self.c.create_text(x + dx, y + dy, anchor=anker, text=name, fill=farbe, font=schrift)
        except Exception:                       # ältere Tk ohne Drehen
            text = self.c.create_text(x + dx, y + dy, anchor=anker, text=name, fill=farbe, font=schrift)
        return text, None, dx, dy

    def _setzen(self, p):
        c = self.c
        for kid, t in self.teile.items():
            x, y = p[kid]
            for oid, rr in t["kreise"]:
                c.coords(oid, x - rr, y - rr, x + rr, y + rr)
            if t["text"]:
                c.coords(t["text"], x + t["dx"], y + t["dy"])
        for lid, schein, von, nach, farbe in self.linien:
            c.coords(lid, *p[von], *p[nach])
            if schein:
                c.coords(schein, *p[von], *p[nach])
        for tid, von, nach, anteil in self.schilder:
            (x1, y1), (x2, y2) = p[von], p[nach]
            c.coords(tid, x1 + (x2 - x1) * anteil, y1 + (y2 - y1) * anteil)

    def _bewegen(self, alt):
        """Neue Mitte: die Punkte gleiten an ihren neuen Platz, neue wachsen aus ihrem Ast heraus."""
        ziel, knoten, start = dict(self.pos), self.daten["knoten"], {}

        def anfang(kid):
            if kid not in start:
                if kid in alt:
                    start[kid] = alt[kid]
                else:
                    eltern = knoten[kid]["eltern"]
                    start[kid] = anfang(eltern) if eltern is not None else ziel[kid]
            return start[kid]
        for kid in ziel:
            anfang(kid)
        mitte = self.teile.get(self.mitte, {})
        versteckt = [s[0] for s in self.schilder] + [b[0] for b in self.kreisel] + \
            [i for i in (self.puls_ring, mitte.get("text"), mitte.get("kasten")) if i]
        for i in versteckt:
            self.c.itemconfigure(i, state="hidden")
        schritte = 14

        def bild(i):
            e = 1 - (1 - i / schritte) ** 3
            try:
                self._setzen({k: (start[k][0] + (ziel[k][0] - start[k][0]) * e,
                                  start[k][1] + (ziel[k][1] - start[k][1]) * e) for k in ziel})
                if i < schritte:
                    self._bewegung = self.c.after(22, bild, i + 1)
                    return
                self._bewegung = None
                for j in versteckt:
                    self.c.itemconfigure(j, state="normal")
            except Exception:
                self._bewegung = None
        bild(0)

    def _drehen(self):
        """Abtaster, Bögen um die Mitte und Puls auf den Stand der Zeit bringen."""
        c = self.c
        winkel = (self.zeit * 40 * self.takt / 1000) % 360        # 40 Grad je Sekunde
        for a in self.abtaster:
            c.itemconfigure(a, start=-winkel)
        if self.abtast_linie and self.abtaster:
            x0, y0, x1, y1 = c.coords(self.abtaster[0])
            mx, my, r, w = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, math.radians(winkel)
            c.coords(self.abtast_linie, mx, my, mx + r * math.cos(w), my + r * math.sin(w))
        if self._bewegung is None and self.daten and self.mitte in self.pos:
            sekunden = self.zeit * self.takt / 1000
            for bogen, anfang, tempo in self.kreisel:
                c.itemconfigure(bogen, start=(anfang + tempo * 10 * sekunden) % 360)
            if self.puls_ring:
                x, y = self.pos[self.mitte]
                r = self._radius(self.daten["knoten"][self.mitte]) * (2.75 + 0.45 * math.sin(sekunden * 2.2))
                c.coords(self.puls_ring, x - r, y - r, x + r, y + r)

    def _lebendig(self):
        self._lebend = None
        try:
            if not self.c.winfo_exists():
                return
            self.zeit += 1
            self._drehen()
            self._lebend = self.c.after(self.takt, self._lebendig)
        except Exception:
            return

    # ---------------- Maus ----------------
    def _treffer(self, x, y):
        beste, abstand = None, None
        for kid, (px, py) in self.pos.items():
            d = (px - x) ** 2 + (py - y) ** 2
            r = self.teile.get(kid, {}).get("kreise", [(None, 6)])[-1][1] * 1.8 + 5
            if d <= r * r and (abstand is None or d < abstand):
                beste, abstand = kid, d
        return beste

    def _info(self, kid):
        k, knoten = self.daten["knoten"][kid], self.daten["knoten"]
        bereiche = ", ".join(k["bereiche"]) or ("Datei" if k["typ"] in (TEXT_TYP, FOTO_TYP) else "kein Bereich")
        teile = [k["name"], bereiche, f"{k['grad']} Verbindung{'en' if k['grad'] != 1 else ''}"]
        wort, eltern = self.woerter.get(kid, (None, None))
        if eltern in knoten:
            teile.append(f"„{wort}“ mit {knoten[eltern]['name']}" if wort else f"mit {knoten[eltern]['name']}")
        return "  ·  ".join(teile) + "   —   Klick: in die Mitte  ·  Doppelklick: Einzelheiten"

    def _ueber(self, ereignis):
        if self.daten is None:
            return
        kid = self._treffer(ereignis.x, ereignis.y)
        if kid == self.ueber:
            return
        vorher, self.ueber = self.ueber, kid
        for lid, schein, von, nach, farbe in self.linien:
            an = kid is not None and kid in (von, nach)
            self.c.itemconfigure(lid, fill=UNI_LEUCHT if an else farbe,
                                 width=2 if an else (1.4 if farbe == UNI_LINIE else 1))
            if schein:
                self.c.itemconfigure(schein, fill=farbe_mischen(UNI_LEUCHT if an else UNI_LINIE, UNI_HINTERGRUND,
                                                                0.25 if an else 0.4))
        for p, anteil in ((vorher, 0.10), (kid, 0.30)):     # der Punkt unter der Maus leuchtet stärker
            t = self.teile.get(p)
            if t:
                self.c.itemconfigure(t["kreise"][0][0], fill=farbe_mischen(t["schein"], UNI_HINTERGRUND, anteil))
        self.c.delete("schwebe")
        if kid is not None and self.teile.get(kid, {}).get("text") is None:
            x, y = self.pos[kid]
            self.c.create_text(x, y - 12, anchor="s", text=self.daten["knoten"][kid]["name"], fill="#e8fbff",
                               font=(UNI_SCHRIFT, 8), tags="schwebe")
        if self.melden:
            self.melden(self._info(kid) if kid is not None else self.HINWEIS)

    def _klick(self, ereignis):
        if self.klein:
            if self.beim_klick:
                self.beim_klick()
            return
        kid = self._treffer(ereignis.x, ereignis.y)
        self.letzter_klick = kid
        if kid is not None and kid != self.mitte:
            self.laden(kid, animiert=True)

    def _doppelklick(self, ereignis):
        kid = self.letzter_klick if self.letzter_klick is not None else self._treffer(ereignis.x, ereignis.y)
        if kid is not None and self.daten and kid in self.daten["knoten"] and self.beim_doppelklick:
            self.beim_doppelklick(self.daten["knoten"][kid])


UNI_RAND = {"privat": "#ff5f6d", "Arbeit": "#ffd84d", "öffentlich": "#6dff9e"}   # [TE] ab 1.29: Rand = Freigabe
NETZ_LINIE, NETZ_LAENGE = "#2b7f97", 95.0      # [TE] ab 1.29: Farbe einer Verbindung · Wunschlänge im Netz
ANSICHTEN = ("ich", "Arbeit", "öffentlich")    # [TE] ab 1.29: „Ansehen als …“ im großen Universum


def netz_schritt(pos, kanten, fest=(), laenge=NETZ_LAENGE, temp=10.0):
    """[TE] ab 1.29: ein Schritt „Gummibänder“ - alle Punkte stoßen sich ab, jede Verbindung zieht ihre zwei Punkte
    zusammen (Wunschabstand = laenge), ein schwacher Zug zur Mitte hält alles beisammen. pos {id: [x, y]} wird
    verändert, feste Punkte (die Mitte, ein gezogener oder festgehaltener Punkt) bleiben stehen; kein Punkt
    springt weiter als temp. Liefert die größte Bewegung. Reine Rechnung."""
    ids = list(pos)
    dx, dy = dict.fromkeys(ids, 0.0), dict.fromkeys(ids, 0.0)
    k2, weit = laenge * laenge, 9 * laenge * laenge
    for a in range(len(ids)):
        i = ids[a]
        xi, yi = pos[i]
        for b in range(a + 1, len(ids)):
            j = ids[b]
            ex, ey = xi - pos[j][0], yi - pos[j][1]
            d2 = ex * ex + ey * ey
            if d2 < 0.01:                       # genau übereinander: fest vorgegeben auseinander
                ex, ey = 0.3 * ((a % 7) - 3) + 0.17, 0.3 * ((b % 5) - 2) + 0.11
                d2 = ex * ex + ey * ey
            f = k2 / d2 if d2 < weit else k2 * weit / (d2 * d2)   # weit weg: schwächer (kein Auseinanderfliegen)
            dx[i] += ex * f
            dy[i] += ey * f
            dx[j] -= ex * f
            dy[j] -= ey * f
    for v, n in kanten:
        if v == n or v not in pos or n not in pos:
            continue
        ex, ey = pos[v][0] - pos[n][0], pos[v][1] - pos[n][1]
        f = math.hypot(ex, ey) / laenge
        dx[v] -= ex * f
        dy[v] -= ey * f
        dx[n] += ex * f
        dy[n] += ey * f
    groesste = 0.0
    for i in ids:
        if i in fest:
            continue
        gx, gy = dx[i] - pos[i][0] * 0.05, dy[i] - pos[i][1] * 0.05
        d = math.hypot(gx, gy)
        if d > 0:
            s = min(d, temp) / d
            pos[i][0] += gx * s
            pos[i][1] += gy * s
            groesste = max(groesste, d * s)
    return groesste


def netz_filtern(daten, ansicht):
    """[TE] ab 1.29: „Ansehen als Arbeit / öffentlich“ - nur, was du dafür freigegeben hast (Bereich, auch geerbt;
    öffentlich sieht auch, wem du Arbeit zeigst; ohne Bereich = nicht freigegeben). Die Mitte bleibt.
    Reine Rechnung - im Speicher ändert sich nichts."""
    if ansicht not in ANSICHTEN or ansicht == "ich":
        return dict(daten, versteckt=0, ansicht="ich")
    stufe = OFFENHEIT[ansicht]
    knoten = {i: k for i, k in daten["knoten"].items()
              if i == daten["mitte"] or max((OFFENHEIT.get(b, -1) for b in k["bereiche"]), default=-1) >= stufe}
    kanten = [x for x in daten["kanten"] if x[0] in knoten and x[1] in knoten]
    return dict(daten, knoten=knoten, kanten=kanten, versteckt=len(daten["knoten"]) - len(knoten), ansicht=ansicht)


def netz_einpassen(pos, breite, hoehe, rand, zoom_max=1.6):
    """[TE] ab 1.29: Zoom und Verschiebung, damit alle Punkte ins Bild passen. Liefert (zoom, vx, vy)."""
    if not pos:
        return 1.0, 0.0, 0.0
    xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    z = min(max(20, breite - 2 * rand) / max(bw, 1.0), max(20, hoehe - 2 * rand) / max(bh, 1.0), zoom_max)
    return max(0.12, z), -(max(xs) + min(xs)) / 2, -(max(ys) + min(ys)) / 2


class NetzBild(UniversumBild):
    """[TE] ab 1.29: das Universum als freies Netz statt Ringe (Dennis, 04.10.2026: „ein Beziehungsnetzwerk, keine
    starre Baumstruktur“). Verbundene Punkte ziehen sich an wie Gummibänder, alle anderen stoßen sich ab - jede
    Verbindung ist gleich gut zu sehen. Der Rand eines Punkts zeigt die Freigabe (privat · Arbeit · öffentlich) -
    es bleibt EIN Netz. Groß: Punkt ziehen (Verbundene gehen mit, er bleibt dann dort), Mausrad = Zoom zur Maus,
    freie Fläche ziehen = Bild schieben, Klick = in die Mitte, Doppelklick = Einzelheiten. Nur Anzeige."""
    HINWEIS = ("Punkt ziehen = verschieben (Verbundene gehen mit) · Mausrad = Zoom · freie Fläche ziehen = Bild "
               "schieben · Klick = in die Mitte · Doppelklick = Einzelheiten")

    def __init__(self, leinwand, holen, klein=False, **weitere):
        self.ansicht = "ich"
        self.welt, self.fest, self.waerme = {}, set(), 1.0
        self.zoom, self.vx, self.vy, self._ziel_v = 1.0, 0.0, 0.0, None
        self.einpassen, self.welt_mitte, self._gezeichnet_zoom = True, None, None
        self._druck_an, self._gezogen, self._schiebt = None, None, False
        self._boegen, self._mitte_r = [], 6.0
        super().__init__(leinwand, lambda m, t: netz_filtern(holen(m, t), self.ansicht), klein=klein, **weitere)
        if not klein:
            self.c.bind("<Button-1>", self._druck)
            self.c.bind("<B1-Motion>", self._ziehen)
            self.c.bind("<ButtonRelease-1>", self._loslassen)
            for folge in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
                self.c.bind(folge, self._rad)
            self.tiefe = 3                      # groß: drei Schritte weit (z. B. du – GroTeck – Herr Müller – Müller)

    # ---------------- von außen ----------------
    def ansehen_als(self, ansicht):
        """„Ansehen als: ich / Arbeit / öffentlich“ - nur Anzeige."""
        self.ansicht = ansicht if ansicht in ANSICHTEN else "ich"
        self.einpassen, self.waerme = True, max(self.waerme, 0.5)
        return self.laden(self.mitte, merken=False)

    def ordnen(self):
        """Alles neu ordnen: festgehaltene Punkte los, Bild einpassen."""
        self.fest, self.welt, self.welt_mitte = set(), {}, None
        self.einpassen, self.waerme, self._ziel_v, self._gezeichnet_zoom = True, 1.0, None, None
        self.zeichnen()

    # ---------------- Welt <-> Bildschirm ----------------
    def _masse(self):
        return max(self.c.winfo_width(), 60), max(self.c.winfo_height(), 60)

    def _bild(self, x, y, w, h):
        return w / 2 + (x + self.vx) * self.zoom, h / 2 + (y + self.vy) * self.zoom

    def _welt_von(self, sx, sy):
        w, h = self._masse()
        return (sx - w / 2) / self.zoom - self.vx, (sy - h / 2) / self.zoom - self.vy

    def _rand(self):
        return 14 if self.klein else 80

    def _skala(self):
        return 1.0 if self.klein else max(0.7, min(1.8, self.zoom ** 0.5))

    def _welt_ordnen(self):
        """Neue Punkte bekommen einen Platz (beim ersten Mal wie die alten Ringe, später neben ihrem Ast);
        bekannte behalten ihren. Neue Mitte: alles so verschieben, dass auf dem Bildschirm nichts springt."""
        knoten, mitte = self.daten["knoten"], self.daten["mitte"]
        if self.welt_mitte is not None and self.welt_mitte != mitte and mitte in self.welt:
            mx, my = self.welt[mitte]
            for p in self.welt.values():
                p[0] -= mx
                p[1] -= my
            self.vx, self.vy = self.vx + mx, self.vy + my
            self.fest.discard(mitte)
            if not self.einpassen:
                self._ziel_v = (0.0, 0.0)           # die neue Mitte gleitet in die Bildmitte
        self.welt_mitte = mitte
        for i in list(self.welt):
            if i not in knoten:
                del self.welt[i]
                self.fest.discard(i)
        neu = [i for i in knoten if i not in self.welt]
        if not neu:
            return False
        alles_neu = len(neu) == len(knoten)
        vorlage, radien = universum_anordnen(self.daten, 800, 800, 40) if alles_neu else ({}, [])
        tiefe = max([k["ring"] for k in knoten.values()] + [1])
        r_max = radien[-1] if radien else 1.0
        for n, i in enumerate(neu):
            eltern, w = knoten[i].get("eltern"), n * 2.39996
            if i == mitte:
                self.welt[i] = [0.0, 0.0]
            elif i in vorlage:
                px, py = vorlage[i]
                self.welt[i] = [(px - 400) / r_max * tiefe * NETZ_LAENGE * 1.15,
                                (py - 400) / r_max * tiefe * NETZ_LAENGE * 1.15]
            elif eltern in self.welt:
                ex, ey = self.welt[eltern]
                self.welt[i] = [ex + math.cos(w) * NETZ_LAENGE * 0.7, ey + math.sin(w) * NETZ_LAENGE * 0.7]
            else:
                r = NETZ_LAENGE * max(1, knoten[i]["ring"])
                self.welt[i] = [math.cos(w) * r, math.sin(w) * r]
        self.waerme = max(self.waerme, 1.0 if alles_neu else 0.6)
        return alles_neu

    # ---------------- Zeichnen ----------------
    def zeichnen(self, alt=None):
        c = self.c
        if self._bewegung is not None:
            c.after_cancel(self._bewegung)
            self._bewegung = None
        c.delete("all")
        self.teile, self.linien, self.schilder, self.ueber, self.woerter = {}, [], [], None, {}
        self.abtaster, self.abtast_linie, self.kreisel, self.puls_ring, self.radien = [], None, [], None, []
        self._boegen = []
        w, h = self._masse()
        if self.daten is None:
            text = f"Universum gerade nicht verfügbar ({self.fehler})" if self.fehler else "…"
            c.create_text(w / 2, h / 2, text=text, fill="#5f8fa0", width=w - 20,
                          font=(UNI_SCHRIFT, 8 if self.klein else 10))
            return
        knoten, mitte = self.daten["knoten"], self.daten["mitte"]
        if self._welt_ordnen() or self._gezeichnet_zoom is None:
            if self.einpassen:                  # erstes Bild: gleich passend, nicht erst heranzoomen
                self.zoom, self.vx, self.vy = netz_einpassen(self.welt, w, h, self._rand(), 3.0 if self.klein else 1.6)
        self._gezeichnet_zoom = self.zoom
        s = self._skala()
        pos = {i: self._bild(*self.welt[i], w, h) for i in knoten}
        self.pos = pos
        worte = not self.klein and self.zoom >= 1.5 and len(self.daten["kanten"]) <= 160
        for von, nach, wort, baum in self.daten["kanten"]:
            if von not in pos or nach not in pos:
                continue
            lid = c.create_line(*pos[von], *pos[nach], fill=NETZ_LINIE, width=1 if self.klein else max(1.0, 1.2 * s))
            self.linien.append((lid, None, von, nach, NETZ_LINIE))
            if worte and wort:
                (x1, y1), (x2, y2) = pos[von], pos[nach]
                tid = c.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=wort, fill="#6fb3c7",
                                    font=(UNI_SCHRIFT, 8 if s >= 1.3 else 7))
                self.schilder.append((tid, von, nach, 0.5))
        namen = not self.klein and (len(knoten) <= 45 or self.zoom >= 1.25)
        for kid, k in sorted(knoten.items(), key=lambda kv: -kv[1]["ring"]):
            x, y = pos[kid]
            farbe, r = self._farbe(k), self._radius(k) * s
            schein = UNI_LEUCHT if kid == mitte else farbe
            kreise = []
            for faktor, anteil in ((2.6, 0.10), (1.7, 0.28), (1.0, 1.0)):
                rr = r * faktor
                kreise.append((c.create_oval(x - rr, y - rr, x + rr, y + rr, outline="",
                                             fill=farbe_mischen(farbe if faktor == 1.0 else schein,
                                                                UNI_HINTERGRUND, anteil)), rr))
            raender = []
            for nr, b in enumerate([b for b in BEREICHE if b in k["bereiche"]]):
                rr = r + (1.6 if self.klein else 2.6) + nr * (1.8 if self.klein else 3.0)
                raender.append((c.create_oval(x - rr, y - rr, x + rr, y + rr, outline=UNI_RAND[b],
                                              width=1 if self.klein else 1.6), rr))
            text, kasten, dy = None, None, 0
            if not self.klein and (kid == mitte or namen or (k["ring"] <= 1 and len(knoten) <= 120)):
                dy = (raender[-1][1] if raender else r) + (6 if kid == mitte else 3)
                if kid == mitte:
                    text = c.create_text(x, y + dy, anchor="n", text=self._kurz(k["name"], 30), fill="#e8fbff",
                                         font=(UNI_SCHRIFT, 11, "bold"))
                    x0, y0, x1, y1 = c.bbox(text)
                    kasten = c.create_rectangle(x0 - 4, y0, x1 + 4, y1, fill=UNI_HINTERGRUND, outline="#123845")
                    c.tag_raise(text, kasten)
                else:
                    text = c.create_text(x, y + dy, anchor="n", text=self._kurz(k["name"], 24),
                                         fill="#bfe9f7" if k["ring"] <= 1 else "#8fb9c8",
                                         font=(UNI_SCHRIFT, 9 if k["ring"] <= 1 else 8))
            self.teile[kid] = {"kreise": kreise, "raender": raender, "text": text, "kasten": kasten,
                               "dx": 0, "dy": dy, "schein": schein}
        x, y = pos[mitte]
        r = self._radius(knoten[mitte]) * s
        self._mitte_r = r
        self.puls_ring = c.create_oval(x - r * 2.9, y - r * 2.9, x + r * 2.9, y + r * 2.9, outline="#2c8fb0")
        bahnen = [(3.6, 0, 70, 4.0, "#1f6f86", 1 if self.klein else 2),
                  (3.6, 180, 70, 4.0, "#1f6f86", 1 if self.klein else 2)]
        if not self.klein:
            bahnen += [(4.3, 90, 40, -2.5, "#174f60", 1), (4.3, 270, 40, -2.5, "#174f60", 1)]
        for faktor, anfang, breite, tempo, f, dicke in bahnen:
            rk = r * faktor
            self._boegen.append((c.create_arc(x - rk, y - rk, x + rk, y + rk, start=anfang, extent=breite,
                                              style="arc", outline=f, width=dicke), anfang, tempo, faktor))
        if len(knoten) == 1:
            c.create_text(x, y + (34 if self.klein else 70), fill="#4d8091", font=(UNI_SCHRIFT, 7 if self.klein else 9),
                          text="noch nichts verbunden – erzähl mir etwas über dich")
        if self.daten.get("mehr"):
            c.create_text(w - 8, h - 6, anchor="se", text=f"+{self.daten['mehr']} weitere", fill="#3e6b7a",
                          font=(UNI_SCHRIFT, 7 if self.klein else 8))
        if not self.klein:
            self._legende(w, h)

    def _legende(self, w, h):
        c, xl = self.c, 12
        t = c.create_text(xl, 16, anchor="w", text="Rand = Freigabe:", fill="#7fa9b8", font=(UNI_SCHRIFT, 8))
        xl = c.bbox(t)[2] + 8
        for b in BEREICHE:
            c.create_oval(xl, 11, xl + 10, 21, outline=UNI_RAND[b], width=2)
            t = c.create_text(xl + 14, 16, anchor="w", text=b, fill="#7fa9b8", font=(UNI_SCHRIFT, 8))
            xl = c.bbox(t)[2] + 10
        t = c.create_text(xl, 16, anchor="w", text="ohne Rand = nicht freigegeben", fill="#4d7585",
                          font=(UNI_SCHRIFT, 8))
        xl = c.bbox(t)[2] + 16
        for name, farbe in (("Text/Foto", UNI_DATEI), ("markiert", UNI_MARKIERT)):
            c.create_oval(xl, 12, xl + 8, 20, fill=farbe, outline="")
            t = c.create_text(xl + 12, 16, anchor="w", text=name, fill="#7fa9b8", font=(UNI_SCHRIFT, 8))
            xl = c.bbox(t)[2] + 14
        if self.daten.get("versteckt"):
            c.create_text(12, h - 6, anchor="sw", fill="#ffd84d", font=(UNI_SCHRIFT, 9),
                          text=f"Ansehen als „{self.daten['ansicht']}“: {self.daten['versteckt']} Punkte sind dafür "
                               "nicht freigegeben und ausgeblendet")

    def _setzen(self, p=None):
        c = self.c
        w, h = self._masse()
        p = {i: self._bild(*self.welt[i], w, h) for i in self.teile if i in self.welt}
        self.pos = p
        for kid, t in self.teile.items():
            if kid not in p:
                continue
            x, y = p[kid]
            for oid, rr in t["kreise"] + t["raender"]:
                c.coords(oid, x - rr, y - rr, x + rr, y + rr)
            if t["text"]:
                c.coords(t["text"], x, y + t["dy"])
                if t["kasten"]:
                    x0, y0, x1, y1 = c.bbox(t["text"])
                    c.coords(t["kasten"], x0 - 4, y0, x1 + 4, y1)
        for lid, schein, von, nach, farbe in self.linien:
            if von in p and nach in p:
                c.coords(lid, *p[von], *p[nach])
        for tid, von, nach, anteil in self.schilder:
            if von in p and nach in p:
                (x1, y1), (x2, y2) = p[von], p[nach]
                c.coords(tid, x1 + (x2 - x1) * anteil, y1 + (y2 - y1) * anteil)
        if self.mitte in p:
            x, y = p[self.mitte]
            for bogen, anfang, tempo, faktor in self._boegen:
                rk = self._mitte_r * faktor
                c.coords(bogen, x - rk, y - rk, x + rk, y + rk)
        if self.ueber is not None:
            self._schwebe_zeigen()

    # ---------------- Bewegung (jeder Takt) ----------------
    def _rechnen(self):
        if self.daten is None or not self.welt or (self.waerme < 0.015 and self._gezogen is None):
            return False
        kanten = [(x[0], x[1]) for x in self.daten["kanten"]]
        fest = set(self.fest) | {self.daten["mitte"]}
        if self._gezogen is not None:
            fest.add(self._gezogen)
        ende = time.perf_counter() + (0.010 if self.klein else 0.020)
        bewegt = 0.0
        for _ in range(6):
            bewegt = netz_schritt(self.welt, kanten, fest, NETZ_LAENGE, 2 + 26 * self.waerme)
            self.waerme *= 0.985
            if time.perf_counter() > ende:
                break
        if bewegt < 0.15 and self._gezogen is None:
            self.waerme = min(self.waerme, 0.01)
        return True

    def _ansicht_nachfuehren(self):
        w, h = self._masse()
        if self.einpassen and self.welt:
            z, vx, vy = netz_einpassen(self.welt, w, h, self._rand(), 3.0 if self.klein else 1.6)
        elif self._ziel_v is not None:
            z, (vx, vy) = self.zoom, self._ziel_v
        else:
            return False
        if abs(z - self.zoom) < 0.002 and abs(vx - self.vx) < 0.3 and abs(vy - self.vy) < 0.3:
            self._ziel_v = None
            return False
        a = 0.3
        self.zoom += (z - self.zoom) * a
        self.vx += (vx - self.vx) * a
        self.vy += (vy - self.vy) * a
        return True

    def _drehen(self):
        if self.daten is None or not self.teile:
            return
        bewegt = self._rechnen()
        bewegt = self._ansicht_nachfuehren() or bewegt
        if (not self.klein and self._gezeichnet_zoom
                and abs(self.zoom - self._gezeichnet_zoom) / self.zoom > 0.15 and self._gezogen is None):
            self.zeichnen()                     # deutlich anders gezoomt: Namen, Wörter und Größen neu
            return
        if bewegt:
            self._setzen()
        c, sekunden = self.c, self.zeit * self.takt / 1000
        for bogen, anfang, tempo, faktor in self._boegen:
            c.itemconfigure(bogen, start=(anfang + tempo * 10 * sekunden) % 360)
        if self.puls_ring and self.mitte in self.pos:
            x, y = self.pos[self.mitte]
            r = self._mitte_r * (2.75 + 0.45 * math.sin(sekunden * 2.2))
            c.coords(self.puls_ring, x - r, y - r, x + r, y + r)

    # ---------------- Maus ----------------
    def _druck(self, ereignis):
        if self.daten is None:
            return
        self._druck_an = (ereignis.x, ereignis.y, self._treffer(ereignis.x, ereignis.y))
        self._gezogen, self._schiebt = None, False

    def _ziehen(self, ereignis):
        if self._druck_an is None or self.daten is None:
            return
        x0, y0, kid = self._druck_an
        if self._gezogen is None and not self._schiebt:
            if abs(ereignis.x - x0) + abs(ereignis.y - y0) < 5:
                return
            if kid is not None and kid in self.welt:
                self._gezogen = kid
            else:
                self._schiebt = True
            self.einpassen, self._ziel_v = False, None
            self.c.delete("schwebe")
        if self._gezogen is not None:
            self.welt[self._gezogen] = list(self._welt_von(ereignis.x, ereignis.y))
            self.waerme = max(self.waerme, 0.35)
        else:
            self.vx += (ereignis.x - x0) / self.zoom
            self.vy += (ereignis.y - y0) / self.zoom
            self._druck_an = (ereignis.x, ereignis.y, None)
        self._setzen()

    def _loslassen(self, ereignis):
        an, self._druck_an = self._druck_an, None
        if self._gezogen is not None:
            self.fest.add(self._gezogen)        # bleibt, wo du ihn hingezogen hast („Ordnen“ = alle wieder frei)
            if self.melden:
                self.melden(f"„{self.daten['knoten'][self._gezogen]['name']}“ bleibt hier – „Ordnen“ = alle wieder frei")
            self._gezogen = None
            return
        if self._schiebt:
            self._schiebt = False
            return
        if an is not None:
            self._klick(ereignis)               # wie bisher: Klick = in die Mitte

    def _rad(self, ereignis):
        if self.daten is None:
            return
        hoch = getattr(ereignis, "delta", 0) > 0 or getattr(ereignis, "num", 0) == 4
        neu = max(0.15, min(6.0, self.zoom * (1.18 if hoch else 1 / 1.18)))
        wx, wy = self._welt_von(ereignis.x, ereignis.y)
        w, h = self._masse()
        self.zoom = neu
        self.vx, self.vy = (ereignis.x - w / 2) / neu - wx, (ereignis.y - h / 2) / neu - wy
        self.einpassen, self._ziel_v = False, None
        if self._gezeichnet_zoom and abs(self.zoom - self._gezeichnet_zoom) / self.zoom > 0.12:
            self.zeichnen()
        else:
            self._setzen()

    def _info(self, kid):
        k, knoten = self.daten["knoten"][kid], self.daten["knoten"]
        frei = ", ".join(k["bereiche"]) if k["bereiche"] else (
            "Datei" if k["typ"] in (TEXT_TYP, FOTO_TYP) else "nicht freigegeben")
        verbunden = []
        for von, nach, wort, baum in self.daten["kanten"]:
            if kid in (von, nach):
                anderer = nach if von == kid else von
                verbunden.append(f"{wort} {knoten[anderer]['name']}" if wort else knoten[anderer]["name"])
        teile = [k["name"], f"Freigabe: {frei}", f"{k['grad']} Verbindung{'en' if k['grad'] != 1 else ''}"]
        if verbunden:
            teile.append(" · ".join(verbunden[:3]) + (" …" if len(verbunden) > 3 else ""))
        return "  ·  ".join(teile) + "   —   ziehen · Klick: in die Mitte · Doppelklick: Einzelheiten"

    def _ueber(self, ereignis):
        if self.daten is None or self._gezogen is not None or self._schiebt:
            return
        kid = self._treffer(ereignis.x, ereignis.y)
        if kid == self.ueber:
            return
        self.ueber = kid
        breit = max(1.0, 1.2 * self._skala())
        for lid, schein, von, nach, farbe in self.linien:
            an = kid is not None and kid in (von, nach)
            self.c.itemconfigure(lid, fill=UNI_LEUCHT if an else NETZ_LINIE, width=2.2 if an else breit)
        self._schwebe_zeigen()
        if self.melden:
            self.melden(self._info(kid) if kid is not None else self.HINWEIS)

    def _schwebe_zeigen(self):
        """Maus über einem Punkt: sein Name (falls er keinen hat) und die Wörter an seinen Linien."""
        c = self.c
        c.delete("schwebe")
        kid = self.ueber
        if kid is None or kid not in self.pos:
            return
        x, y = self.pos[kid]
        if self.teile.get(kid, {}).get("text") is None:
            c.create_text(x, y - 12, anchor="s", text=self.daten["knoten"][kid]["name"], fill="#e8fbff",
                          font=(UNI_SCHRIFT, 9), tags="schwebe")
        if self.schilder:                       # die Wörter stehen schon an den Linien
            return
        for von, nach, wort, baum in self.daten["kanten"]:
            if wort and kid in (von, nach) and von in self.pos and nach in self.pos:
                (x1, y1), (x2, y2) = self.pos[von], self.pos[nach]
                c.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=wort, fill=UNI_LEUCHT, font=(UNI_SCHRIFT, 8),
                              tags="schwebe")


class Fenster:
    """Eingabe (Mensch -> Oberfläche -> TÜR), Ansicht (Bestand -> Oberfläche,
    rechts) und Entscheidung (TÜR fragt -> Knöpfe -> du antwortest). Die Arbeit
    läuft im Hintergrund, damit das Fenster nicht hängt, während Luna denkt."""

    def __init__(self, root, tuer, zentrum, speicherpfad, schattenkopie=None):
        """[TE] ab 1.29 (B4): links „wartet auf dich“ und Knotenpunkte, Mitte nur das Gespräch, rechts Universum und
        Bestand, unten Entscheidungs-Tresen, Eingabe und die Zeile „Mehr“ (Entwurf vom 04.10.2026)."""
        import tkinter as tk
        from tkinter import scrolledtext
        self.tk = tk
        self.root, self.tuer, self.z, self.speicherpfad = root, tuer, zentrum, speicherpfad
        self.ansicht = Ansicht(tuer, schattenkopie)
        self.ergebnisse = queue.Queue()
        self.arbeitet = False
        familie = "Segoe UI" if os.name == "nt" else "DejaVu Sans"
        fest = "Consolas" if os.name == "nt" else "DejaVu Sans Mono"
        self._familie = familie
        root.title(KI_NAME + (f" – TESTFASSUNG {VERSION} (Kopie)" if TESTFASSUNG else ""))
        root.geometry("1200x760")
        root.minsize(960, 600)
        root.configure(background=FARBE_GRUND)
        self.status = tk.StringVar()            # [TE] bleibt für ältere Teile; angezeigt wird rechts unter ZUSTAND
        self.pruef_knopf = None                 # [TE] ab 1.29: die Prüfliste steht links unter „wartet auf dich“
        if TESTFASSUNG:
            tk.Label(root, text=(f"TESTFASSUNG {VERSION} – arbeitet mit einer KOPIE deines Speichers (Ordner "
                                 f"„{TEST_ORDNER}“) · nichts wird installiert · Fenster zu = deine Luna bleibt, wie sie war"),
                     background="#fdebd0", foreground="#8a4b08", font=(familie, 9, "bold"), anchor="w",
                     padx=10, pady=4).pack(side="top", fill="x")
        # ---- unten: Zeile „Mehr“, Eingabe, Tresen (von unten nach oben gepackt)
        mehr = tk.Frame(root, background=FARBE_LEISTE, padx=10, pady=5)
        mehr.pack(side="bottom", fill="x")
        tk.Label(mehr, text="Mehr:", background=FARBE_LEISTE, foreground="#555555", font=(familie, 9)).pack(side="left")
        self._mehr_knoepfe = {}
        for text, befehl in (("Lernen", self.lernen_fenster), ("Texte", self.texte_fenster),
                             ("Fotos", self.fotos_fenster), ("Netz", self.netz_fenster),
                             ("Regeln", self.regeln_fenster), ("Module", self.module_fenster),
                             ("Wörter", self.woerter_fenster), ("Satzformen", self.saetze_fenster),
                             ("Einstellungen", self.einstellungen_fenster)):
            k = tk.Button(mehr, text=text, command=befehl, relief="flat", background="#e6e6ee",
                          activebackground="#d8d8e6", font=(familie, 9), padx=8, pady=1, cursor="hand2")
            k.pack(side="left", padx=(6, 0))
            self._mehr_knoepfe[text] = k
        unten = tk.Frame(root, padx=10, pady=8, background=FARBE_GRUND)
        unten.pack(side="bottom", fill="x")
        self.knoepfe = tk.Frame(root, padx=10, background=FARBE_GRUND)
        self.knoepfe.pack(side="bottom", fill="x")
        # ---- Mitte: drei Spalten
        haupt = tk.Frame(root, background=FARBE_GRUND)
        haupt.pack(side="top", fill="both", expand=True)
        links = tk.Frame(haupt, width=250, background=FARBE_SPALTE, highlightthickness=0)
        links.pack(side="left", fill="y")
        links.pack_propagate(False)
        tk.Frame(haupt, width=1, background=FARBE_RAND).pack(side="left", fill="y")
        rechts = tk.Frame(haupt, width=268, background="#ffffff")
        rechts.pack(side="right", fill="y")
        rechts.pack_propagate(False)
        tk.Frame(haupt, width=1, background=FARBE_RAND).pack(side="right", fill="y")
        self._links_bauen(links)
        self._rechts_bauen(rechts)
        self.text = scrolledtext.ScrolledText(haupt, wrap="word", font=(familie, 11), state="disabled",
                                              padx=16, pady=12, relief="flat", borderwidth=0)
        self.text.pack(side="left", fill="both", expand=True)
        self.text.tag_configure("name_du", foreground="#1f4e8c", font=(familie, 11, "bold"))
        self.text.tag_configure("name_luna", foreground="#7a3e9d", font=(familie, 11, "bold"))
        self.text.tag_configure("du", foreground="#1f4e8c")
        self.text.tag_configure("luna", foreground="#202020", lmargin2=24)
        self.text.tag_configure("frage", foreground="#a0520f", lmargin2=24)          # [TE] ab 1.29: Fragen farbig
        self.text.tag_configure("tabelle", foreground="#202020", font=(fest, 10), lmargin1=24, lmargin2=24)
        self.text.tag_configure("plaudern", foreground="#707070", font=(familie, 11, "italic"),
                                lmargin2=24)
        self.text.tag_configure("hinweis", foreground="#8a8a8a", font=(familie, 9))
        # ---- Eingabezeile: Feld · Diktieren · Foto · Senden
        schrift = (familie, 11)
        self.feld_hinweis = None
        self.eingabe = None
        einstellungen = einstellungen_laden()
        einfach = isinstance(einstellungen, dict) and einstellungen.get("eingabefeld") == "einfach"
        if os.name == "nt" and not einfach:   # [TE] Windows-Feld, damit Win+H hineinschreiben kann
            try:
                self.eingabe = WindowsEingabe(unten, schrift, self.senden)
            except Exception as fehler:
                self.feld_hinweis = (f"Das Windows-Eingabefeld ging nicht ({fehler or type(fehler).__name__}). "
                                     "Ich nehme das einfache Feld - Diktieren mit Win+H geht darin nicht.")
        if self.eingabe is None:
            self.eingabe = TkEingabe(unten, schrift, self.senden)
        self.mikro = tk.Button(unten, text="🎤 Diktieren", command=self.diktieren, padx=12, pady=4)   # [TE] ab 1.13
        self.mikro.pack(side="left", padx=(8, 0))
        self.foto_knopf = tk.Button(unten, text="Foto", command=self.foto_geben, padx=12, pady=4)   # [TE] ab 1.16
        self.foto_knopf.pack(side="left", padx=(8, 0))
        self.texte_knopf = None                 # [TE] ab 1.29: Texte-Ordner unter „Mehr: Texte“ und Einstellungen
        self.diktat_warteschlange = queue.Queue()
        self.diktiert_text = None
        self.knopf = tk.Button(unten, text="Senden", command=self.senden, padx=16, pady=4, background="#2e8b57",
                               foreground="#ffffff", activebackground="#256f46", activeforeground="#ffffff",
                               font=(familie, 10, "bold"))
        self.knopf.pack(side="left", padx=(8, 0))
        self._fokus_geplant = False
        if self.eingabe.art == "windows":
            root.bind("<Activate>", self._aktiviert, add="+")
            root.bind("<FocusIn>", self._aktiviert, add="+")
            # Klick in Verlauf oder Übersicht: Tastatur dorthin holen (Markieren, Strg+C). Tk macht
            # das nicht von selbst, solange das Windows-Feld den Cursor hat.
            for teil in (self.text, self.uebersicht):
                teil.bind("<Button-1>", lambda ereignis: ereignis.widget.focus_force(), add="+")
            root.after(300, self.eingabe.fokus)
        self.eingabe.fokus()
        self._status_zeigen()
        self._uhr_zeigen()
        self.root.after(100, self._ergebnisse_holen)
        self.root.after(5000, self._regelmaessig)

    # ---------------- lokale Spracheingabe (ab 1.13, Plan G) ----------------
    # ---------------- Zuordnen-Leiste (ab 1.19, Plan R) ----------------
    def _leiste_zeigen(self):
        for kind in self.leiste_knoepfe.winfo_children():
            kind.destroy()
        try:
            liste = self.tuer.bezugspunkte_rangliste()
        except Exception:
            liste = []
        self.tk.Label(self.leiste_knoepfe, text="Zuordnen:", fg="#555555").pack(side="left", padx=(0, 6))
        for name, n in liste:
            self.tk.Button(self.leiste_knoepfe, text=f"{name} ({n})", padx=6,
                           command=lambda name=name: self.bezugspunkt_fenster(name)).pack(side="left", padx=(0, 4), pady=(4, 0))

    def zuordnen(self, name):
        if not self.arbeitet and self.tuer.wartet is None:
            self.senden(f"ordne zu: {name}")

    # ---------------- Sätze, Wörter, Lernen als Baum (ab 1.22) ----------------
    def _baum_fenster(self, titel, zweige, hinweis, extra=()):
        """zweige: [(text, [(kind_text, aktion[, enkel])])] - oder eine Funktion, die sie liefert (dann gibt es
        „Aktualisieren“). aktion = ("einfuegen", text) | ("senden", text) | ("foto", datei) | ("text", datei)
        | ("bereich", (art, datei)) | None. extra: [(knopf, funktion(aktion, fenster))] (ab 1.23)."""
        from tkinter import ttk
        tk = self.tk
        offen = self.__dict__.setdefault("_baumfenster", {})   # [TE] ab 1.26: jedes Fenster nur einmal -
        alt = offen.pop(titel, None)                             # ein zweiter Klick holt es frisch nach vorn
        if alt is not None:
            try:
                alt.destroy()
            except Exception:
                pass
        fenster = tk.Toplevel(self.root)
        offen[titel] = fenster
        fenster.title(f"{KI_NAME} – {titel}")
        fenster.geometry("600x520")
        tk.Label(fenster, text=hinweis, fg="#555555", anchor="w", justify="left", wraplength=570).pack(
            fill="x", padx=10, pady=(8, 2))
        rahmen = tk.Frame(fenster)
        rahmen.pack(fill="both", expand=True, padx=10)
        baum = ttk.Treeview(rahmen, show="tree", selectmode="browse")
        rollen = ttk.Scrollbar(rahmen, orient="vertical", command=baum.yview)
        baum.configure(yscrollcommand=rollen.set)
        baum.pack(side="left", fill="both", expand=True)
        rollen.pack(side="right", fill="y")
        aktionen = {}

        def einhaengen(eltern, kinder):
            for k in kinder:
                kind = baum.insert(eltern, "end", text=k[0])
                if k[1]:
                    aktionen[kind] = k[1]
                if len(k) > 2 and k[2]:
                    einhaengen(kind, k[2])

        def fuellen():
            baum.delete(*baum.get_children())
            aktionen.clear()
            for text, kinder in (zweige() if callable(zweige) else zweige):
                iid = baum.insert("", "end", text=text)
                einhaengen(iid, kinder or [("(leer)", None)])
        fuellen()

        def ausfuehren(ereignis=None):
            aktion = aktionen.get(baum.focus())
            if not aktion:
                return
            art, text = aktion
            if art == "einfuegen":
                self.eingabe.setzen(text)
                self.eingabe.fokus()
            elif art == "senden" and not self.arbeitet and self.tuer.wartet is None:
                fenster.destroy()
                self.senden(text)
            elif art in (FOTO_TYP, TEXT_TYP) and not self.arbeitet:      # [TE] ab 1.23: Datei öffnen
                self.zeige(KI_NAME, self.tuer.datei_oeffnen(art, text), "hinweis")
            elif art == "bereich" and not self.arbeitet:                 # [TE] ab 1.23: Bereich einer Datei
                self.datei_bereich_fenster(*text)
        baum.bind("<Double-Button-1>", ausfuehren)
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="Ausführen / einfügen", command=ausfuehren).pack(side="left")
        for knopf, funktion in extra:
            tk.Button(knoepfe, text=knopf, command=lambda f=funktion: f(aktionen.get(baum.focus()), fenster)).pack(
                side="left", padx=(6, 0))
        if callable(zweige):
            tk.Button(knoepfe, text="Aktualisieren", command=fuellen).pack(side="left", padx=(6, 0))
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        return fenster, baum, aktionen, ausfuehren

    def saetze_fenster(self):
        return self._baum_fenster("Sätze", self.tuer.saetze_baum(),
                                  "Was ich verstehe. Doppelklick setzt das Beispiel ins Eingabefeld – "
                                  "… durch deine Angabe ersetzen, dann Enter.")

    def woerter_fenster(self):
        if self.arbeitet:
            return None
        return self._baum_fenster("Wörter", self.tuer.woerter_baum(),
                                  "Welche Zusammenhänge ich kenne: Beziehungswörter (wie oft benutzt), gleiche "
                                  "Bedeutung, Gegenrichtung, Regeln, Vorrang, Messgrößen, Quellen.")

    def lernen_fenster(self):
        if self.arbeitet:
            return None
        return self._baum_fenster("Lernen", self.tuer.lernen_baum(),
                                  "Was offen ist und was ich gelernt habe. Doppelklick schickt den Befehl – "
                                  "gespeichert wird nur nach deinem „ja“.")

    # ---------------- Regeln, Bereiche, Fotos, Texte als Baum (ab 1.23) ----------------
    @staticmethod
    def _datei_aus_aktion(aktion):
        if aktion and aktion[0] in (FOTO_TYP, TEXT_TYP):
            return aktion
        if aktion and aktion[0] == "bereich":
            return aktion[1]
        return None

    def regeln_fenster(self):
        if self.arbeitet:
            return None

        def pruefen(aktion, fenster):
            if not self.arbeitet and self.tuer.wartet is None:
                fenster.destroy()
                self.senden("prüfe regeln")
        return self._baum_fenster("Regeln", self.tuer.regeln_baum,
                                  "Deine Regeln (U–B–U), Vorrang, Rechte der Module, Widersprüche und deine Grundsätze. "
                                  "Doppelklick auf eine Regel setzt „Regel N gilt nicht mehr.“ ins Eingabefeld – Enter "
                                  "nimmt sie zurück (mit Rückfrage).", extra=[("prüfe regeln", pruefen)])

    def fotos_fenster(self):
        if self.arbeitet:
            return None

        def bereich(aktion, fenster):
            d = self._datei_aus_aktion(aktion)
            if d and d[0] == FOTO_TYP:
                self.datei_bereich_fenster(*d)
            else:
                self.zeige(KI_NAME, "Erst ein Foto anklicken.", "hinweis")
        return self._baum_fenster("Fotos", self.tuer.fotos_baum,
                                  "Deine Fotos: was drauf ist, Bereich, wozu sie gehören und ob eine Kopie im Ausgang "
                                  "liegt. Doppelklick öffnet das Foto.",
                                  extra=[("Bereich …", bereich),
                                         ("Foto geben", lambda aktion, fenster: self.foto_geben())])

    def texte_fenster(self):
        if self.arbeitet:
            return None

        def bereich(aktion, fenster):
            d = self._datei_aus_aktion(aktion)
            if d and d[0] == TEXT_TYP:
                self.datei_bereich_fenster(*d)
            else:
                self.zeige(KI_NAME, "Erst einen Text anklicken.", "hinweis")

        def vorlesen(aktion, fenster):
            d = self._datei_aus_aktion(aktion)
            if not d or d[0] != TEXT_TYP:
                self.zeige(KI_NAME, "Erst einen Text anklicken.", "hinweis")
            elif not self.arbeitet and self.tuer.wartet is None:
                fenster.destroy()
                self.senden(f"lies vor {d[1][:-4]}")
        def lernen(aktion, fenster):            # [TE] ab 1.24: „lerne aus <Titel>“
            d = self._datei_aus_aktion(aktion)
            if not d or d[0] != TEXT_TYP:
                self.zeige(KI_NAME, "Erst einen Text anklicken.", "hinweis")
            elif not self.arbeitet and self.tuer.wartet is None:
                fenster.destroy()
                self.senden(f"lerne aus {d[1][:-4]}")
        return self._baum_fenster("Texte", self.tuer.texte_baum,
                                  f"Deine Texte im Ordner '{ORDNER_TEXTE}': Bereich, wozu sie gehören, Lesezeichen und "
                                  "Ausgang. Doppelklick öffnet den Text im Editor.",
                                  extra=[("Vorlesen", vorlesen), ("Lernen", lernen), ("Bereich …", bereich),
                                         ("Ordner öffnen", lambda aktion, fenster: self.texte_oeffnen())])

    # ---------------- Prüfliste (ab 1.24) ----------------
    def _pruef_knopf_zeigen(self):
        knopf = getattr(self, "pruef_knopf", None)
        if knopf is None:
            return
        try:
            n = self.tuer.pruef_anzahl()
        except Exception:
            n = 0
        knopf.configure(text=f"Prüfliste ({n})" if n else "Prüfliste")

    @staticmethod
    def _bereichs_text(nummern):
        """[1, 2, 3, 5] -> "1 bis 3, 5" (so versteht es auch die Prüfliste im Chat)."""
        n, teile, i = sorted(nummern), [], 0
        while i < len(n):
            j = i
            while j + 1 < len(n) and n[j + 1] == n[j] + 1:
                j += 1
            teile.append(str(n[i]) if i == j else f"{n[i]}, {n[j]}" if j == i + 1 else f"{n[i]} bis {n[j]}")
            i = j + 1
        return ", ".join(teile)

    def pruefliste_fenster(self):
        """[TE] ab 1.24: je Vorschlag „gut“ oder „nicht gut“ anklicken, dann „Übernehmen“ - das schickt deine
        Entscheidung als Satz („1, 2 gut, 3 nicht gut“); Rückfragen kommen wie sonst im Chat."""
        if self.arbeitet:
            return None
        from tkinter import ttk
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Prüfliste")
        fenster.geometry("780x540")
        tk.Label(fenster, text=("Was ich aus deinen Texten speichern würde. Markiere je Vorschlag „gut“ oder „nicht gut“ "
                                "(mehrere mit Strg oder Umschalt; Doppelklick wechselt), dann „Übernehmen“. Gespeichert "
                                "wird nur, was du gut findest – „nicht gut“ merke ich mir und schlage es nicht wieder vor."),
                 fg="#555555", anchor="w", justify="left", wraplength=750).pack(fill="x", padx=10, pady=(8, 2))
        rahmen = tk.Frame(fenster)
        rahmen.pack(fill="both", expand=True, padx=10)
        baum = ttk.Treeview(rahmen, columns=("wahl",), show="tree headings", selectmode="extended")
        baum.heading("#0", text="Vorschlag  ·  darunter der Satz aus dem Text", anchor="w")
        baum.heading("wahl", text="Deine Wahl")
        baum.column("wahl", width=120, stretch=False, anchor="center")
        rollen = ttk.Scrollbar(rahmen, orient="vertical", command=baum.yview)
        baum.configure(yscrollcommand=rollen.set)
        baum.pack(side="left", fill="both", expand=True)
        rollen.pack(side="right", fill="y")
        nummern = {}
        gut_, nicht_ = "✓ gut", "✗ nicht gut"

        def fuellen():
            alt = {nummern[i]: baum.set(i, "wahl") for i in nummern if baum.exists(i)}
            baum.delete(*baum.get_children())
            nummern.clear()
            liste = self.tuer.pruefliste()
            if not liste:
                baum.insert("", "end", text="(leer – „lerne aus <Titel>“ oder im Fenster „Texte“ der Knopf „Lernen“)",
                            values=("",))
            for p in liste:
                iid = baum.insert("", "end", text=f"{p['nr']}) {p['anzeige']}", values=(alt.get(p["nr"], ""),),
                                  open=True)
                nummern[iid] = p["nr"]
                baum.insert(iid, "end", text=self._pruef_darunter(p), values=("",))   # [TE] 1.29
                if p.get("bisher"):
                    baum.insert(iid, "end", text=f"bisher: {', '.join(p['bisher'])}", values=("",))
        fuellen()

        def gewaehlt():
            ids = set()
            for i in baum.selection():
                while i and i not in nummern:
                    i = baum.parent(i)
                if i:
                    ids.add(i)
            return ids

        def setzen(wert):
            ids = gewaehlt()
            if not ids:
                self.zeige(KI_NAME, "Erst einen Vorschlag anklicken.", "hinweis")
            for i in ids:
                baum.set(i, "wahl", wert)

        def wechseln(ereignis=None):
            for i in gewaehlt():
                bisher = baum.set(i, "wahl")
                baum.set(i, "wahl", gut_ if not bisher else nicht_ if bisher == gut_ else "")
            return "break"

        def uebernehmen():
            gut = [nummern[i] for i in nummern if baum.set(i, "wahl") == gut_]
            nicht = [nummern[i] for i in nummern if baum.set(i, "wahl") == nicht_]
            if not gut and not nicht:
                self.zeige(KI_NAME, "Noch nichts markiert – erst „gut“ oder „nicht gut“ wählen.", "hinweis")
                return None
            if self.arbeitet or self.tuer.wartet is not None:
                self.zeige(KI_NAME, "Erst die offene Frage im Chat beantworten – dann „Übernehmen“.", "hinweis")
                return None
            satz = ", ".join(([self._bereichs_text(gut) + " gut"] if gut else [])
                             + ([self._bereichs_text(nicht) + " nicht gut"] if nicht else []))
            fenster.destroy()
            self.senden(satz)
            return satz
        baum.bind("<Double-Button-1>", wechseln)
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        for text, befehl in (("gut", lambda: setzen(gut_)), ("nicht gut", lambda: setzen(nicht_)),
                             ("offen lassen", lambda: setzen("")),
                             ("alle gut", lambda: [baum.set(i, "wahl", gut_) for i in nummern])):
            tk.Button(knoepfe, text=text, command=befehl).pack(side="left", padx=(0, 6))
        tk.Button(knoepfe, text="Übernehmen", command=uebernehmen).pack(side="left", padx=(12, 0))

        def einzeln():                          # im Chat einen nach dem anderen („das ist gut“ …)
            if self.arbeitet or self.tuer.wartet is not None:
                self.zeige(KI_NAME, "Erst die offene Frage im Chat beantworten.", "hinweis")
                return None
            fenster.destroy()
            self.senden("einzeln")
            return "einzeln"
        tk.Button(knoepfe, text="Einzeln im Chat", command=einzeln).pack(side="left", padx=(6, 0))
        tk.Button(knoepfe, text="Aktualisieren", command=fuellen).pack(side="left", padx=(6, 0))
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        return fenster, baum, nummern, uebernehmen

    def datei_bereich_fenster(self, art, datei):
        """[TE] ab 1.23: Bereich eines Fotos oder Textes setzen (deine Haken = deine Entscheidung)."""
        if self.arbeitet:
            return None
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Bereich")
        fenster.geometry("440x150")
        name = f"Foto {datei}" if art == FOTO_TYP else f"Text {datei[:-4]}"
        tk.Label(fenster, text=name, font=("Segoe UI", 10, "bold"), anchor="w").pack(fill="x", padx=10, pady=(8, 2))
        zeile = tk.Frame(fenster)
        zeile.pack(fill="x", padx=10, pady=(4, 0))
        tk.Label(zeile, text="Bereich:").pack(side="left")
        jetzt = set(self.tuer.datei_bereiche(art, datei))
        haken = {}

        def geaendert():
            if self.arbeitet:
                self.zeige(KI_NAME, "Ich denke gerade – bitte gleich noch einmal.", "hinweis")
                return
            gewaehlt = [b for b in BEREICHE if haken[b].get()]
            self.zeige(KI_NAME, self.tuer.datei_bereiche_setzen(art, datei, gewaehlt), "hinweis")
            self._uebersicht_zeigen()
        for b in BEREICHE:
            haken[b] = tk.IntVar(value=1 if b in jetzt else 0)
            tk.Checkbutton(zeile, text=b, variable=haken[b], command=geaendert).pack(side="left")
        tk.Label(fenster, text="Ohne „öffentlich“ (und ohne passende Regel) gebe ich nichts frei.",
                 fg="#555555", anchor="w").pack(fill="x", padx=10, pady=(6, 0))
        tk.Button(fenster, text="Schließen", command=fenster.destroy).pack(side="right", padx=10, pady=8)
        return fenster, haken

    def bereiche_fenster(self):
        """[TE] ab 1.23: Baum „Bereiche“ - was steckt in privat, Arbeit, öffentlich (oder in keinem)?
        Eintrag anklicken, unten die Haken setzen (deine Entscheidung) oder zuordnen; ▸ zeigt Verbindungen."""
        if self.arbeitet:
            return None
        from tkinter import ttk
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Bereiche")
        fenster.geometry("620x580")
        tk.Label(fenster, text="Was in welchem Bereich steckt. Eintrag anklicken – unten die Haken setzen (deine "
                 "Entscheidung, gleich gespeichert) oder zuordnen. ▸ zeigt, womit er zusammenhängt.",
                 fg="#555555", anchor="w", justify="left", wraplength=590).pack(fill="x", padx=10, pady=(8, 2))
        rahmen = tk.Frame(fenster)
        rahmen.pack(fill="both", expand=True, padx=10)
        baum = ttk.Treeview(rahmen, show="tree", selectmode="browse")
        rollen = ttk.Scrollbar(rahmen, orient="vertical", command=baum.yview)
        baum.configure(yscrollcommand=rollen.set)
        baum.pack(side="left", fill="both", expand=True)
        rollen.pack(side="right", fill="y")
        daten = {}

        def fuellen():
            offen = {baum.item(i, "text").split(" (")[0] for i in baum.get_children("") if baum.item(i, "open")}
            baum.delete(*baum.get_children())
            daten.clear()
            for titel, zeilen in self.tuer.bereiche_baum():
                iid = baum.insert("", "end", text=titel, open=titel.split(" (")[0] in offen)
                for text, info in zeilen:
                    kind = baum.insert(iid, "end", text=text)
                    daten[kind] = info
                    if info.get("pid"):
                        baum.insert(kind, "end", text="…")
                if not zeilen:
                    baum.insert(iid, "end", text="(leer)")

        def aufklappen(ereignis=None):
            iid = baum.focus()
            info = daten.get(iid)
            if not info or not info.get("pid"):
                return
            kinder = baum.get_children(iid)
            if len(kinder) == 1 and baum.item(kinder[0], "text") == "…":
                baum.delete(kinder[0])
                for zeile, pid, typ, datei, pname in self.tuer.netz_kinder(info["pid"]):
                    kind = baum.insert(iid, "end", text=zeile)
                    daten[kind] = {"pid": pid if typ != "beziehung" else None, "name": pname, "typ": typ,
                                   "datei": datei, "art": typ if typ in (FOTO_TYP, TEXT_TYP) else None}
                    if typ != "beziehung":
                        baum.insert(kind, "end", text="…")
                if not baum.get_children(iid):
                    baum.insert(iid, "end", text="(nichts weiter verbunden)")
        zeile = tk.Frame(fenster)
        zeile.pack(fill="x", padx=10, pady=(6, 0))
        beschriftung = tk.StringVar(value="Bereich: (erst einen Eintrag anklicken)")
        tk.Label(zeile, textvariable=beschriftung, anchor="w").pack(side="left")
        haken, kaesten = {}, []

        def gewaehlt():
            info = daten.get(baum.focus())
            if not info or (not info.get("pid") and not info.get("datei")) or info.get("typ") in Tuer.OHNE_BEREICH:
                return None
            return info

        def auswahl(ereignis=None):
            info = gewaehlt()
            if info is None:
                beschriftung.set("Bereich: (erst einen Eintrag anklicken)")
                for b in BEREICHE:
                    haken[b].set(0)
                for k in kaesten:
                    k.configure(state="disabled")
                return
            jetzt = set(self.tuer.bereiche_von(info["pid"]) if info.get("pid")
                        else self.tuer.datei_bereiche(info["art"], info["datei"]))
            beschriftung.set(f"Bereich von {info['name'][:28]}:")
            for b in BEREICHE:
                haken[b].set(1 if b in jetzt else 0)
            for k in kaesten:
                k.configure(state="normal")

        def geaendert():
            info = gewaehlt()
            if info is None:
                return
            if self.arbeitet:
                self.zeige(KI_NAME, "Ich denke gerade – bitte gleich noch einmal.", "hinweis")
                return
            gewuenscht = [b for b in BEREICHE if haken[b].get()]
            if info.get("pid"):
                meldung = self.tuer.bereiche_setzen(info["pid"], gewuenscht)
            else:
                meldung = self.tuer.datei_bereiche_setzen(info["art"], info["datei"], gewuenscht)
            self.zeige(KI_NAME, meldung, "hinweis")
            self._uebersicht_zeigen()
            fuellen()
            auswahl()
        for b in BEREICHE:
            haken[b] = tk.IntVar(value=0)
            k = tk.Checkbutton(zeile, text=b, variable=haken[b], command=geaendert, state="disabled")
            k.pack(side="left")
            kaesten.append(k)

        def oeffnen():
            info = daten.get(baum.focus())
            if not info or self.arbeitet:
                return
            if info.get("art") in (FOTO_TYP, TEXT_TYP) and info.get("datei"):
                self.zeige(KI_NAME, self.tuer.datei_oeffnen(info["art"], info["datei"]), "hinweis")
            elif info.get("pid"):
                self.bezugspunkt_fenster(info["name"].replace(" (du)", ""))

        def zuordnen():
            info = daten.get(baum.focus())
            if info and info.get("pid") and not info.get("datei"):
                self.zuordnen(info["name"].replace(" (du)", ""))
        baum.bind("<<TreeviewOpen>>", aufklappen)
        baum.bind("<<TreeviewSelect>>", auswahl)
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="Zuordnen …", command=zuordnen).pack(side="left")
        tk.Button(knoepfe, text="Öffnen / Einzelheiten", command=oeffnen).pack(side="left", padx=6)
        tk.Button(knoepfe, text="Aktualisieren", command=lambda: (fuellen(), auswahl())).pack(side="left")
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        fuellen()
        return fenster, baum, daten, aufklappen, haken

    # ---------------- Netz als Baum (ab 1.21) ----------------
    def netz_fenster(self):
        if self.arbeitet:
            return
        from tkinter import ttk
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Netz")
        fenster.geometry("520x480")
        rahmen = tk.Frame(fenster)
        rahmen.pack(fill="both", expand=True, padx=10, pady=(8, 0))
        baum = ttk.Treeview(rahmen, show="tree", selectmode="browse")
        leiste = ttk.Scrollbar(rahmen, orient="vertical", command=baum.yview)
        baum.configure(yscrollcommand=leiste.set)
        baum.pack(side="left", fill="both", expand=True)
        leiste.pack(side="right", fill="y")
        daten = {}                              # iid -> (punkt_id, typ, datei, name)

        def fuellen():
            baum.delete(*baum.get_children())
            daten.clear()
            for pid, name, n in self.tuer.netz_wurzeln():
                iid = baum.insert("", "end", text=f"{name}   ({n})")
                daten[iid] = (pid, None, None, name)
                if n:
                    baum.insert(iid, "end", text="…")

        def aufklappen(ereignis=None):
            iid = baum.focus()
            if not iid or iid not in daten:
                return
            kinder = baum.get_children(iid)
            if len(kinder) == 1 and baum.item(kinder[0], "text") == "…":
                baum.delete(kinder[0])
                for zeile, pid, typ, datei, pname in self.tuer.netz_kinder(daten[iid][0]):
                    kind = baum.insert(iid, "end", text=zeile)
                    daten[kind] = (pid, typ, datei, pname)
                    baum.insert(kind, "end", text="…")
                if not baum.get_children(iid):
                    baum.insert(iid, "end", text="(nichts weiter)")

        def gewaehlt():
            iid = baum.focus()
            return daten.get(iid)

        def oeffnen():
            d = gewaehlt()
            if not d or self.arbeitet:
                return
            pid, typ, datei, name = d
            if typ == TEXT_TYP and datei:
                self.zeige(KI_NAME, self.tuer._datei_oeffnen(datei[:-4]), "hinweis")
            elif typ == FOTO_TYP and datei:
                self.zeige(KI_NAME, self.tuer._foto_zeigen(datei), "hinweis")
            elif typ != "beziehung":
                self.bezugspunkt_fenster(name.replace(" (du)", ""))

        def zuordnen():
            d = gewaehlt()
            if d and d[2] is None and d[1] != "beziehung":
                self.zuordnen(d[3].replace(" (du)", ""))
        baum.bind("<<TreeviewOpen>>", aufklappen)
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="Zuordnen …", command=zuordnen).pack(side="left")
        tk.Button(knoepfe, text="Öffnen / Einzelheiten", command=oeffnen).pack(side="left", padx=6)
        tk.Button(knoepfe, text="Aktualisieren", command=fuellen).pack(side="left")
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        fuellen()
        return fenster, baum, daten, aufklappen

    # ---------------- Module als Baum (ab 1.21) ----------------
    def module_fenster(self):
        from tkinter import ttk
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Module")
        fenster.geometry("560x520")
        baum = ttk.Treeview(fenster, columns=("wichtig", "zustand"), selectmode="browse")
        baum.heading("#0", text="Modul")
        baum.heading("wichtig", text="Wichtigkeit")
        baum.heading("zustand", text="Zustand")
        baum.column("wichtig", width=80, anchor="center")
        baum.column("zustand", width=140)
        baum.pack(fill="both", expand=True, padx=10, pady=(8, 0))
        info = tk.Text(fenster, height=9, wrap="word", font=("Segoe UI", 9))
        info.pack(fill="x", padx=10, pady=(6, 0))
        verwaltung = self.tuer.module
        liste = alle_module(verwaltung)
        kinder = {}
        for m in liste:
            kinder.setdefault(m.gilt_unter, []).append(m)

        def zustand(m):
            if m.adresse == "LUNA/M7":
                return self.z.text() if self.z else "aus"
            if m.extern and verwaltung is not None:
                return verwaltung.zustand(m.adresse) or "?"
            return "an (Kern)"

        def zweig(eltern, adresse):
            for m in kinder.get(adresse, []):
                iid = baum.insert(eltern, "end", iid=m.adresse, text=f"{m.kurz}  {m.name}",
                                  values=(m.wichtigkeit, zustand(m)), open=adresse == "LUNA")
                zweig(iid, m.adresse)
        zweig("", "LUNA")

        def gewaehlt(ereignis=None):
            adresse = baum.focus()
            info.configure(state="normal")
            info.delete("1.0", "end")
            if adresse:
                info.insert("end", self.tuer._zeige_modul(adresse))
            info.configure(state="disabled")

        def schalten(an):
            m = modul(baum.focus(), verwaltung) if baum.focus() else None
            if m is None:
                return
            if not m.extern:
                self.zeige(KI_NAME, f"„{m.name}“ gehört zum Kern von Luna und bleibt immer an.", "hinweis")
                return
            fenster.destroy()
            self.senden(f"modul {'einschalten' if an else 'ausschalten'} {m.name}")
        baum.bind("<<TreeviewSelect>>", gewaehlt)
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="Einschalten", command=lambda: schalten(True)).pack(side="left")
        tk.Button(knoepfe, text="Ausschalten", command=lambda: schalten(False)).pack(side="left", padx=6)
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        return fenster, baum, info

    def bezugspunkt_fenster(self, name):
        """[TE] ab 1.19: kleines Fenster - was hängt mit diesem Bezugspunkt zusammen?
        Doppelklick auf eine Zeile: Text/Foto öffnen oder zum nächsten Bezugspunkt weitergehen."""
        if self.arbeitet:
            return
        daten = self.tuer.verbindungen(name)
        if daten is None:
            self.zeige(KI_NAME, f"„{name}“ finde ich nicht eindeutig im Speicher.", "hinweis")
            return
        titel, zeilen, eid = daten
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – {titel}")
        fenster.geometry("420x340")
        tk.Label(fenster, text=f"{titel} – hängt zusammen mit:", font=("Segoe UI", 10, "bold"),
                 anchor="w").pack(fill="x", padx=10, pady=(8, 2))
        liste = tk.Listbox(fenster, activestyle="none")
        liste.pack(fill="both", expand=True, padx=10)
        for zeile in zeilen:
            liste.insert("end", zeile[0])
        if not zeilen:
            liste.insert("end", "(noch nichts verbunden)")

        def oeffnen(ereignis=None):
            wahl = liste.curselection()
            if not wahl or wahl[0] >= len(zeilen):
                return
            text, pname, typ, datei = zeilen[wahl[0]]
            if typ == TEXT_TYP and datei:
                self.zeige(KI_NAME, self.tuer._datei_oeffnen(datei[:-4]), "hinweis")
            elif typ == FOTO_TYP and datei:
                self.zeige(KI_NAME, self.tuer._foto_zeigen(datei), "hinweis")
            else:
                self.bezugspunkt_fenster(pname)
        liste.bind("<Double-Button-1>", oeffnen)
        zeile_bereich = tk.Frame(fenster)       # [TE] ab 1.20: Bereiche als Haken
        zeile_bereich.pack(fill="x", padx=10, pady=(6, 0))
        tk.Label(zeile_bereich, text="Bereich:").pack(side="left")
        jetzt = set(self.tuer.bereiche_von(eid))
        haken = {}

        def bereich_geaendert():
            gewaehlt = [b for b in BEREICHE if haken[b].get()]
            self.zeige(KI_NAME, self.tuer.bereiche_setzen(eid, gewaehlt), "hinweis")
            self._uebersicht_zeigen()
        for b in BEREICHE:
            haken[b] = tk.IntVar(value=1 if b in jetzt else 0)
            tk.Checkbutton(zeile_bereich, text=b, variable=haken[b], command=bereich_geaendert).pack(side="left")
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="Öffnen / weiter", command=oeffnen).pack(side="left")
        tk.Button(knoepfe, text="Etwas zuordnen …",
                  command=lambda: (fenster.destroy(), self.zuordnen(titel))).pack(side="left", padx=6)
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        return fenster

    def zuordnen_neu(self):
        wort = self.neu_wort.get().strip()
        if wort:
            self.neu_wort.delete(0, "end")
            self.zuordnen(wort)

    def foto_geben(self):
        """[TE] ab 1.16: Auswahlfenster für ein Foto; Luna legt eine Kopie ab und fragt, was darauf ist."""
        if self.arbeitet:
            return
        from tkinter import filedialog
        pfad = filedialog.askopenfilename(parent=self.root, title="Foto für Luna auswählen",
                                          filetypes=[("Bilder", "*.jpg *.jpeg *.png *.gif *.bmp *.webp *.heic"),
                                                     ("Alle Dateien", "*.*")])
        if not pfad:
            return
        self.zeige("Du", f"(Foto: {os.path.basename(pfad)})", "du")
        self.arbeitet = True
        self.eingabe.sperren(True)
        self.knopf.configure(state="disabled")
        self._knoepfe_zeigen([])

        def arbeit():
            try:
                teile = [("luna", self.tuer.foto_aufnehmen(pfad))]
            except Exception as fehler:
                teile = [("hinweis", f"Das Foto konnte ich nicht übernehmen: {fehler}")]
            self.ergebnisse.put(teile)
        threading.Thread(target=arbeit, daemon=True).start()

    def texte_oeffnen(self):
        """[TE] ab 1.15: Ausgabestelle - Ordner 'texte' im Explorer öffnen."""
        self.zeige(KI_NAME, self.tuer._texte_oeffnen(), "hinweis")

    def diktieren(self):
        se = self.tuer._se()
        if se.hoert:                            # zweiter Klick = fertig, das Erkannte bleibt
            se.fertig()
            return
        if not se.vorhanden():
            self.zeige(KI_NAME, f"Für die Spracheingabe fehlen Dateien im Ordner '{ORDNER_SPRACHE}' "
                                "(libvosk.dll und das Modell 'modell-de').", "hinweis")
            return
        self.mikro.configure(text="Fertig")
        self.zeige(KI_NAME, "Ich höre zu – sprich jetzt. Nach einer kurzen Pause höre ich auf (oder: Knopf Fertig – oder nach einer Pause „fertig“ sagen)."
                   + ("" if se.modell else " Beim ersten Mal lade ich das Sprachmodell, das dauert ein paar Sekunden."),
                   "hinweis")

        def arbeit():
            try:
                self.diktat_warteschlange.put(("text", se.hoeren()))
            except Exception as fehler:
                self.diktat_warteschlange.put(("fehler", str(fehler) or type(fehler).__name__))
        threading.Thread(target=arbeit, daemon=True).start()
        self.root.after(200, self._diktat_holen)

    def _diktat_holen(self):
        try:
            art, inhalt = self.diktat_warteschlange.get_nowait()
        except queue.Empty:
            self.root.after(200, self._diktat_holen)
            return
        self.mikro.configure(text="Diktieren")
        if art == "fehler":
            self.zeige(KI_NAME, f"Die Spracheingabe ging nicht: {inhalt}", "hinweis")
        elif not inhalt:
            self.zeige(KI_NAME, "Ich habe nichts verstanden. Noch mal: Diktieren", "hinweis")
        else:
            inhalt = self.tuer.gesprochen_bereinigen(inhalt)    # [TE] ab 1.14
            vorher = self.eingabe.text()
            neu = f"{vorher} {inhalt}".strip() if vorher else inhalt
            self.eingabe.setzen(neu)
            self.diktiert_text = neu
            self.zeige(KI_NAME, "Erkannt – steht im Eingabefeld. Prüfen, ändern, dann Enter.", "hinweis")
        self.eingabe.fokus()

    def zeige(self, wer, text, stil="luna"):
        self.text.configure(state="normal")
        if stil != "hinweis":
            self.text.insert("end", f"{wer}: " + ("\n" if stil == "tabelle" else ""),
                             "name_du" if wer == "Du" else "name_luna")
        self.text.insert("end", text + "\n\n", stil)
        self.text.configure(state="disabled")
        self.text.see("end")

    def senden(self, text=None):
        if self.arbeitet:
            return
        text = (self.eingabe.text() if text is None else text).strip()
        if FOTO_GEBEN.match(text):              # [TE] ab 1.16: Auswahlfenster für ein Foto
            self.eingabe.leeren()
            self.foto_geben()
            return
        if HOER_ZU.match(text):                 # [TE] ab 1.13: "hör zu" startet die Spracheingabe
            self.eingabe.leeren()
            self.diktieren()
            return
        self.tuer.naechste_diktiert = bool(self.diktiert_text) and text == self.diktiert_text
        self.diktiert_text = None
        if not text and self.tuer.wartet is None:
            return                          # bei einer Rückfrage zählt auch "leer" (wird geprüft)
        self.eingabe.leeren()
        self.zeige("Du", text or "(leer)", "du")
        self.arbeitet = True
        self.eingabe.sperren(True)
        self.knopf.configure(state="disabled")
        self._knoepfe_zeigen([])
        threading.Thread(target=self._verarbeiten, args=(text,), daemon=True).start()

    def _verarbeiten(self, text):
        try:
            teile = self.tuer.eingabe(text)
        except (Exception, SystemExit) as fehler:
            self.tuer.wartet, self.tuer.schlange = None, []
            teile = [("hinweis", f"Fehler: {fehler or type(fehler).__name__} – nichts gespeichert.")]
        self.ergebnisse.put(teile)

    def _ergebnisse_holen(self):
        try:
            while True:
                teile = self.ergebnisse.get_nowait()
                for nr, (stil, t) in enumerate(teile):   # [TE] ab 1.29: die offene Frage farbig
                    if stil == "luna" and nr == len(teile) - 1 and self.tuer.wartet is not None:
                        stil = "frage"
                    self.zeige(KI_NAME, t, stil)
                self.arbeitet = False
                self.eingabe.sperren(False)
                self.knopf.configure(state="normal")
                self.eingabe.fokus()
                self.nachher()
        except queue.Empty:
            pass
        self.root.after(100, self._ergebnisse_holen)

    def _aktiviert(self, ereignis=None):
        if not self._fokus_geplant:          # kommt für jedes Teil des Fensters - nur einmal handeln
            self._fokus_geplant = True
            self.root.after(50, self._fokus_zurueck)

    def _fokus_zurueck(self):
        """Kommt Luna wieder nach vorn, gehört der Cursor ins Eingabefeld (für Win+H) -
        außer du hast gerade in den Verlauf geklickt (zum Markieren und Kopieren)."""
        self._fokus_geplant = False
        if self.arbeitet:
            return
        try:
            jetzt = self.root.focus_get()
        except Exception:
            jetzt = None
        if jetzt is None or jetzt is self.root or jetzt is getattr(self.eingabe, "rahmen", None):
            self.eingabe.fokus()

    # ---------------- Universum (ab 1.27) ----------------
    def _universum_holen(self, mitte=None, tiefe=2):
        """[TE] ab 1.29: das kleine Universum - ist ein Knotenpunkt markiert, steht er in der Mitte und alles, was
        daran hängt, leuchtet orange."""
        m = getattr(self.tuer, "markiert", None)
        if mitte is None and m and m.get("id") and self.tuer.s.aktuell(m["id"]) is not None:
            mitte = m["id"]
        daten = self.tuer.universum(mitte, tiefe)
        if m:
            ids = m.get("ids") or set()
            for k in daten["knoten"].values():
                k["markiert"] = k["id"] in ids or k["id"] == m.get("id")
        return daten

    def _universum_auffrischen(self):
        bild = getattr(self, "universum_klein", None)
        if bild is None or self.arbeitet:
            return
        try:
            z = self.tuer.s.zaehle()
            m = getattr(self.tuer, "markiert", None)
            bild.auffrischen((z.get("bezugspunkte"), z.get("beziehungen"), z.get("heute"),
                              m.get("id") if m else None, len(m.get("ids") or ()) if m else 0))
        except Exception:
            pass

    def _universum_platz(self):
        """[TE] ab 1.29: das kleine Universum hat oben rechts eine feste Größe."""
        return None

    def universum_fenster(self, mitte=None):
        """[TE] ab 1.27: das Universum groß. Punkt anklicken = in die Mitte (von jedem Punkt aus weitersuchen),
        Doppelklick = Einzelheiten (Texte und Fotos: öffnen), oben suchen. Nur Anzeige. Schon offen: nach vorn."""
        if self.arbeitet:
            return None
        offen = getattr(self, "_universum_offen", None)
        if offen is not None:
            try:
                if offen[0].winfo_exists():
                    offen[0].deiconify()
                    offen[0].lift()
                    offen[1].laden(mitte if mitte is not None else offen[1].mitte, merken=mitte is not None)
                    return offen
            except Exception:
                pass
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Universum")
        fenster.geometry("980x760")
        fenster.minsize(560, 460)
        fenster.configure(background=UNI_HINTERGRUND)
        dunkel, hell, grau = "#0a121c", "#cfefff", "#8fb9c8"
        kopf = tk.Frame(fenster, background=dunkel)
        kopf.pack(side="top", fill="x")
        zeile2 = tk.Frame(fenster, background=dunkel)
        zeile2.pack(side="top", fill="x")
        mitte_text = tk.StringVar(value="…")
        info = tk.StringVar(value=UniversumBild.HINWEIS)
        tk.Label(fenster, textvariable=info, background=dunkel, foreground=grau, anchor="w", padx=12,
                 pady=6, font=(UNI_SCHRIFT, 9)).pack(side="bottom", fill="x")
        leinwand = tk.Canvas(fenster)
        leinwand.pack(fill="both", expand=True)

        def holen(m, t):
            if self.arbeitet:
                raise RuntimeError("ich denke gerade – gleich noch einmal klicken")
            return self.tuer.universum(m, t)

        def geladen(b):
            k = b.daten["knoten"][b.mitte]
            versteckt = (f"   ·   als „{b.daten['ansicht']}“: {b.daten['versteckt']} ausgeblendet"
                         if b.daten.get("versteckt") else "")
            mitte_text.set(f"Mitte: {k['name']}   ·   {len(b.daten['knoten']) - 1} Punkte im Netz{versteckt}")
            ringe_knopf.configure(text="3 Schritte weit" if b.tiefe == 2 else "2 Schritte weit")
        bild = NetzBild(leinwand, holen, beim_doppelklick=self._universum_einzelheiten, melden=info.set,
                             nach_laden=geladen)

        def knopf(eltern, text, befehl, seite="right"):
            k = tk.Button(eltern, text=text, command=befehl, background="#132433", foreground=hell, relief="flat",
                          activebackground="#1d3b52", activeforeground="#ffffff", padx=10, pady=2)
            k.pack(side=seite, padx=(0, 6) if seite == "right" else (6, 0), pady=6)
            return k

        def suchen(ereignis=None):
            text = suche.get().strip()
            if not text:
                info.set("Erst einen Namen eintippen.")
                return
            if self.arbeitet:
                info.set("Ich denke gerade – gleich noch einmal suchen.")
                return
            treffer = self.tuer.universum_suche(text)
            if not treffer:
                info.set(f"„{text}“ finde ich nicht im Netz.")
                return
            if bild.laden(treffer[0][0], animiert=True) is not None and len(treffer) > 1:
                info.set(f"{len(treffer)} Treffer – in der Mitte: „{treffer[0][1]}“ (die meisten Verbindungen)")
        knopf(kopf, "Schließen", fenster.destroy)
        knopf(kopf, "Ordnen", bild.ordnen)       # [TE] ab 1.29: festgehaltene Punkte los, einpassen
        ringe_knopf = knopf(kopf, "3 Schritte weit",
                            lambda: bild.laden(bild.mitte, tiefe=3 if bild.tiefe == 2 else 2, merken=False))
        knopf(kopf, "Ich in die Mitte", lambda: bild.laden(None, animiert=True))
        knopf(kopf, "← Zurück", bild.zurueck)
        # die Überschrift erst nach den Knöpfen - bei schmalem Fenster wird sie gekürzt, nicht die Knöpfe
        tk.Label(kopf, textvariable=mitte_text, background=dunkel, foreground=UNI_LEUCHT, anchor="w",
                 font=(UNI_SCHRIFT, 11, "bold"), padx=12, pady=8).pack(side="left", fill="x", expand=True)
        tk.Label(zeile2, text="Mitte suchen:", background=dunkel, foreground=grau,
                 font=(UNI_SCHRIFT, 9)).pack(side="left", padx=(12, 6), pady=(0, 8))
        suche = tk.Entry(zeile2, width=30, background="#101b26", foreground="#e8fbff", insertbackground="#e8fbff",
                         relief="flat", font=(UNI_SCHRIFT, 10), highlightthickness=1,
                         highlightbackground="#1d3b52", highlightcolor=UNI_LEUCHT)
        suche.pack(side="left", ipady=3, pady=(0, 8))
        suche.bind("<Return>", suchen)
        knopf(zeile2, "Suchen", suchen, "left").pack_configure(pady=(0, 8))
        ansicht = tk.StringVar(value=bild.ansicht)   # [TE] ab 1.29: Bereich = Freigabe - so sähe es jemand
        fenster.ansicht = ansicht                    # (Tk-Variable festhalten)
        tk.Label(zeile2, text="Ansehen als:", background=dunkel, foreground=grau,
                 font=(UNI_SCHRIFT, 9)).pack(side="left", padx=(20, 6), pady=(0, 8))
        for wert in ANSICHTEN:
            tk.Radiobutton(zeile2, text=wert, value=wert, variable=ansicht, indicatoron=0,
                           command=lambda: bild.ansehen_als(ansicht.get()), background="#132433", foreground=hell,
                           selectcolor="#1d5d70", activebackground="#1d3b52", activeforeground="#ffffff",
                           relief="flat", padx=9, pady=2, font=(UNI_SCHRIFT, 9)).pack(side="left", padx=(0, 3),
                                                                                       pady=(0, 8))
        self._universum_offen = (fenster, bild, suche, suchen)
        fenster.after(80, lambda: bild.laden(mitte))
        suche.focus_set()
        return self._universum_offen

    def _universum_einzelheiten(self, k):
        if self.arbeitet:
            return
        if k["typ"] in (TEXT_TYP, FOTO_TYP) and k.get("datei"):
            self.zeige(KI_NAME, self.tuer.datei_oeffnen(k["typ"], k["datei"]), "hinweis")
        elif k["typ"] != "beziehung":
            self.bezugspunkt_fenster(k["name"].replace(" (du)", ""))

    def nachher(self):
        """Nach jeder Antwort: Entscheidungsknöpfe und Übersicht erneuern."""
        self._knoepfe_zeigen(self.tuer.antwortknoepfe())
        self._uebersicht_zeigen()
        self._knoten_zeigen()                   # [TE] ab 1.29: Knotenpunkte links (statt Zuordnen-Leiste)
        self._pruef_knopf_zeigen()              # [TE] ab 1.24

    KLICK_SPERRE = 0.4                          # [TE] ab 1.28 (A3): Sekunden nach einer neuen Frage

    def _knoepfe_zeigen(self, beschriftungen):
        """[TE] ab 1.28: der ENTSCHEIDUNGS-Tresen - die offene Frage bleibt hier stehen (scrollt nicht weg),
        Klartext-Knöpfe auf festen Plätzen, „abbrechen“ rechts abgesetzt, „Satz x von y“. Nach einer neuen Frage
        reagieren die Knöpfe erst nach KLICK_SPERRE Sekunden (ein Doppelklick beantwortet sonst gleich die
        nächste Frage mit). Ohne Frage: nur der Link „letzte Entscheidung zurücknehmen“."""
        tk = self.tk
        for kind in self.knoepfe.winfo_children():
            kind.destroy()
        self._klick_ab = time.monotonic() + self.KLICK_SPERRE
        familie = "Segoe UI" if os.name == "nt" else "DejaVu Sans"
        zurueck = False
        if not self.arbeitet:
            try:
                zurueck = self.tuer.zuruecknehmen_moeglich()
            except Exception:
                zurueck = False
        if not beschriftungen:
            if zurueck:
                self._zurueck_link(self.knoepfe, None, familie).pack(side="left", pady=(4, 0))
            return
        try:
            t = self.tuer.tresen() or {}
        except Exception:
            t = {}
        hell, rand = "#fff6ec", "#d9822b"
        rahmen = tk.Frame(self.knoepfe, background=hell, highlightthickness=1, highlightbackground=rand,
                          highlightcolor=rand, padx=12, pady=8)
        rahmen.pack(fill="x", pady=(6, 0))
        tk.Label(rahmen, text=t.get("kopf") or "ENTSCHEIDUNG", background=hell, foreground="#b8641b",
                 font=(familie, 9, "bold"), anchor="w").pack(fill="x")
        if t.get("frage"):
            tk.Label(rahmen, text=t["frage"], background=hell, foreground="#202020", font=(familie, 11),
                     anchor="w", justify="left", wraplength=760).pack(fill="x", pady=(2, 0))
        if t.get("hinweis"):                    # [TE] ab 1.29: Bereich vom Knotenpunkt / warum ein Vorschlag passt
            tk.Label(rahmen, text=t["hinweis"], background=hell, foreground="#777777", font=(familie, 9),
                     anchor="w", justify="left", wraplength=760).pack(fill="x", pady=(2, 0))
        if t.get("anteil"):
            balken = tk.Canvas(rahmen, height=6, width=420, background="#f6dcc2", highlightthickness=0)
            balken.pack(anchor="w", pady=(4, 0))
            balken.create_rectangle(0, 0, max(2, int(420 * t["anteil"])), 6, fill="#d9822b", width=0)
        reihe = tk.Frame(rahmen, background=hell)
        reihe.pack(fill="x", pady=(8, 0))
        ja_artig = {"speichern", "ja", "gut", "gleicher eintrag", "weiter"}
        nein_artig = {"nicht speichern", "nein", "nicht gut", "neuer eintrag"}
        self._tresen_knoepfe = {}
        for b in [b for b in beschriftungen if b.lower() not in ("abbrechen", "stopp")]:
            if b.lower() in ja_artig:
                farbe = {"background": "#2e8b57", "foreground": "#ffffff", "activebackground": "#256f46",
                         "activeforeground": "#ffffff"}
            elif b.lower() in nein_artig:
                farbe = {"background": "#ffffff", "foreground": "#b42318"}
            else:
                farbe = {"background": "#ffffff", "foreground": "#202020"}
            k = tk.Button(reihe, text=b, width=16, command=lambda b=b: self._knopf_klick(b), **farbe)
            k.pack(side="left", padx=(0, 8))
            self._tresen_knoepfe[b] = k
        k = tk.Button(reihe, text="abbrechen", width=12, background="#fdecec", foreground="#b42318",
                      activebackground="#f9d6d6", command=lambda: self._knopf_klick("abbrechen"))
        k.pack(side="right")
        self._tresen_knoepfe["abbrechen"] = k
        if zurueck:
            self._zurueck_link(rahmen, hell, familie).pack(anchor="w", pady=(6, 0))

    def _zurueck_link(self, eltern, hintergrund, familie):
        farbe = {"background": hintergrund} if hintergrund else {}
        link = self.tk.Label(eltern, text="↶ letzte Entscheidung zurücknehmen", foreground="#1f4e8c", cursor="hand2",
                             font=(familie, 9, "underline"), **farbe)
        link.bind("<Button-1>", lambda ereignis: self._knopf_klick("letzte Entscheidung zurücknehmen"))
        self._zurueck_knopf = link
        return link

    def _knopf_klick(self, text):
        """[TE] ab 1.28 (A3): Klick-Sperre - kurz nach einer neuen Frage und während Luna denkt, zählt kein Klick."""
        if self.arbeitet or time.monotonic() < getattr(self, "_klick_ab", 0):
            return False
        self.senden(text)
        return True

    def _uebersicht_zeigen(self):
        """[TE] ab 1.29 (B4): rechts der Bestand - Zahlen, ZUSTAND, HEUTE (mit Protokoll), BEREICHE; links die Zähler
        unter „wartet auf dich“ und die Knotenpunkte."""
        if self.arbeitet:
            return
        try:
            lage = self.tuer.lage()
        except Exception as fehler:            # [TE] die Ansicht darf Luna nie stören
            lage = {"fehler": str(fehler) or type(fehler).__name__}
        self._lage = lage
        u = self.uebersicht
        u.configure(state="normal")
        u.delete("1.0", "end")
        if lage.get("fehler"):
            u.insert("end", f"Übersicht gerade nicht verfügbar ({lage['fehler']})\n", "grau")
        else:
            m = lage.get("markiert")
            if m:
                u.insert("end", "● ", "orange")
                u.insert("end", f"markiert: {m.get('name')}", ("orange", "markiert"))
                u.insert("end", "   ✕\n", ("grau", "entmarkieren"))
            u.insert("end", f"{lage['knoten']}", "fett")
            u.insert("end", " Knoten · ")
            u.insert("end", f"{lage['beziehungen']}", "fett")
            u.insert("end", " Beziehungen\n")
            u.insert("end", "ZUSTAND\n", "kopf")
            zentrum = self.z.text() if self.z else "aus"
            u.insert("end", "● ", "gruen" if "bereit" in zentrum.lower() else "grau")
            u.insert("end", f"Sprachzentrum {zentrum}\n", "gruen" if "bereit" in zentrum.lower() else "grau")
            schatten = self.ansicht.schattenkopie
            if schatten:
                tag_text = "heute " if schatten[:10] == datetime.now().date().isoformat() else f"{schatten[8:10]}.{schatten[5:7]}. "
                u.insert("end", "● ", "gruen")
                u.insert("end", f"gesichert {tag_text}{schatten[11:16]} (Schattenkopie)\n", "gruen")
            else:
                u.insert("end", "● keine Schattenkopie bei diesem Start\n", "grau")
            u.insert("end", f"Ausgang: {lage['ausgang']} freigegeben\n" if lage["ausgang"] else "Ausgang: nichts freigegeben\n")
            if TESTFASSUNG:
                u.insert("end", "● TESTFASSUNG – Kopie, nichts installiert\n", "orange")
            u.insert("end", "HEUTE\n", "kopf")
            h = lage["heute"]
            u.insert("end", f"{h['neu']} neu · {h['geändert']} geändert · {h['zurückgenommen']} zurückgenommen\n")
            u.insert("end", "Protokoll ansehen", ("link", "protokoll"))
            u.insert("end", "\n")
            u.insert("end", "FREIGABE (wem du was zeigst)\n", "kopf")
            for b in BEREICHE:
                u.insert("end", f" {b} {lage['bereiche'][b]} ", ("chip_" + b, "bereich_" + b))
                u.insert("end", "  ")
            u.insert("end", "\n")
        u.configure(state="disabled")
        self._links_zahlen(lage)
        self._knoten_zeigen()
        self._universum_auffrischen()

    def _regelmaessig(self):
        self._uebersicht_zeigen()
        self.root.after(5000, self._regelmaessig)

    def _status_zeigen(self):
        denkt = "Luna denkt …" if self.arbeitet else "bereit"
        zentrum = self.z.text() if self.z else "aus"
        self.status.set(f"Speicher: {self.speicherpfad}   ·   Sprachzentrum: {zentrum}   ·   {denkt}")
        punkt = getattr(self, "_zustand_punkt", None)
        if punkt is not None:
            try:
                punkt.configure(text=("● Luna denkt …" if self.arbeitet else "● bereit"),
                                foreground="#b8641b" if self.arbeitet else "#2e8b57")
            except Exception:
                pass
        self.root.after(500, self._status_zeigen)

    # ---------------- Fenster 1.29: linke Spalte ----------------
    def _links_bauen(self, links):
        tk, familie = self.tk, self._familie
        lernen = tk.Button(links, text="+  Lernen aus Text / Foto", relief="groove", background="#ffffff",
                           foreground="#7a3e9d", activebackground="#f4ecfa", font=(familie, 10, "bold"), cursor="hand2",
                           command=self._lernen_menue, pady=6)
        lernen.pack(fill="x", padx=10, pady=(10, 8))
        self._lernen_knopf = lernen
        tk.Label(links, text="WARTET AUF DICH", background=FARBE_SPALTE, foreground="#7a3e9d",
                 font=(familie, 9, "bold"), anchor="w").pack(fill="x", padx=12)
        self._warte_zeilen = {}
        for schluessel, text, befehl, farbe in (
                ("pruef", "Prüfliste", self.pruefliste_fenster, "#d9822b"),
                ("eingang", "Eingang", lambda: self._befehl("prüfe eingang"), "#d9822b"),
                ("vermutungen", "Vermutungen", lambda: self._befehl("zeige vermutungen"), "#9aa3b5"),
                ("luecken", "Lücken (offene Ziele)", lambda: self._befehl("zeige ziele"), "#9aa3b5"),
                ("doppelt", "Doppelt?", lambda: self._befehl("prüfe doppelte"), "#d9822b"),
                ("widerspruch", "⚠ Widerspruch", lambda: self._befehl("zeige widersprüche"), "#c62828")):
            zeile = tk.Frame(links, background="#ffffff", highlightthickness=1, highlightbackground="#d4d8e2",
                             cursor="hand2")
            zeile.pack(fill="x", padx=10, pady=(4, 0))
            name = tk.Label(zeile, text=text, background="#ffffff", foreground="#202020", font=(familie, 10), anchor="w",
                            padx=8, pady=6, cursor="hand2")
            name.pack(side="left", fill="x", expand=True)
            zahl = tk.Label(zeile, text="0", background=farbe, foreground="#ffffff", font=(familie, 9, "bold"),
                            padx=7, cursor="hand2")
            zahl.pack(side="right", padx=8)
            for w in (zeile, name, zahl):
                w.bind("<Button-1>", lambda ereignis, b=befehl: b())
            self._warte_zeilen[schluessel] = (zeile, name, zahl, farbe, text)
        kopf = tk.Frame(links, background=FARBE_SPALTE)
        kopf.pack(fill="x", padx=12, pady=(12, 2))
        tk.Label(kopf, text="MEINE KNOTENPUNKTE", background=FARBE_SPALTE, foreground="#7a3e9d",
                 font=(familie, 9, "bold"), anchor="w").pack(side="left")
        aendern = tk.Label(kopf, text="✎ ändern", background=FARBE_SPALTE, foreground="#777777", font=(familie, 9),
                           cursor="hand2")
        aendern.pack(side="right")
        aendern.bind("<Button-1>", lambda ereignis: self.knoten_aendern_fenster())
        neu = tk.Button(links, text="+  neuer Knotenpunkt", relief="groove", background="#ffffff", foreground="#7a3e9d",
                        activebackground="#f4ecfa", font=(familie, 10), cursor="hand2", command=self._knoten_neu, pady=4)
        neu.pack(side="bottom", fill="x", padx=10, pady=(4, 10))
        rahmen = tk.Frame(links, background=FARBE_SPALTE)
        rahmen.pack(fill="both", expand=True, padx=(10, 4))
        leinwand = tk.Canvas(rahmen, background=FARBE_SPALTE, highlightthickness=0, borderwidth=0)
        rollen = tk.Scrollbar(rahmen, orient="vertical", command=leinwand.yview, width=10)
        leinwand.configure(yscrollcommand=rollen.set)
        rollen.pack(side="right", fill="y")
        leinwand.pack(side="left", fill="both", expand=True)
        innen = tk.Frame(leinwand, background=FARBE_SPALTE)
        fenster_id = leinwand.create_window((0, 0), window=innen, anchor="nw")
        innen.bind("<Configure>", lambda ereignis: leinwand.configure(scrollregion=leinwand.bbox("all")))
        leinwand.bind("<Configure>", lambda ereignis: leinwand.itemconfigure(fenster_id, width=ereignis.width))

        def rad(ereignis):
            leinwand.yview_scroll(-1 if (getattr(ereignis, "delta", 0) > 0 or getattr(ereignis, "num", 0) == 4) else 1, "units")
        for w in (leinwand, innen):
            w.bind("<MouseWheel>", rad)
            w.bind("<Button-4>", rad)
            w.bind("<Button-5>", rad)
        self._knoten_rahmen, self._knoten_leinwand, self._knoten_rad = innen, leinwand, rad
        self._knoten_offen = set()              # aufgeklappte Pfade (Tupel von Ids)
        self._knoten_stand = None

    def _befehl(self, text):
        """Ein Klick, der einen Satz schickt - nur, wenn gerade keine Frage offen ist."""
        if self.arbeitet:
            return None
        if self.tuer.wartet is not None:
            self.zeige(KI_NAME, "Erst die offene Frage unten im Tresen beantworten (oder „abbrechen“).", "hinweis")
            return None
        self.senden(text)
        return text

    def _lernen_menue(self):
        menue = self.tk.Menu(self.root, tearoff=0)
        menue.add_command(label="Aus einem Text lernen …  (Fenster „Texte“, Knopf „Lernen“)", command=self.texte_fenster)
        menue.add_command(label="Foto geben …", command=self.foto_geben)
        menue.add_separator()
        menue.add_command(label="Prüfliste öffnen", command=self.pruefliste_fenster)
        k = self._lernen_knopf
        try:
            menue.tk_popup(k.winfo_rootx() + 10, k.winfo_rooty() + k.winfo_height())
        finally:
            menue.grab_release()

    def _links_zahlen(self, lage):
        zeilen = getattr(self, "_warte_zeilen", None)
        if not zeilen or lage.get("fehler"):
            return
        werte = {"pruef": lage["pruef"], "eingang": lage["eingang"], "vermutungen": lage["vermutungen"],
                 "luecken": lage["luecken"], "widerspruch": lage["widerspruch"], "doppelt": lage.get("doppelt", 0)}
        for schluessel, (zeile, name, zahl, farbe, text) in zeilen.items():
            n = werte.get(schluessel, 0)
            zahl.configure(text=str(n), background=farbe if n else "#c9ced8")
            if schluessel == "eingang" and lage.get("eingang_dateien"):
                name.configure(text=f"Eingang ({lage['eingang_dateien']} Datei{'en' if lage['eingang_dateien'] != 1 else ''})")
            elif schluessel == "eingang":
                name.configure(text="Eingang")
            hell = {"pruef": "#fff6ec", "widerspruch": "#fdecec"}.get(schluessel) if n else None
            for w in (zeile, name):
                w.configure(background=hell or "#ffffff")
            zeile.configure(highlightbackground={"pruef": "#d9822b", "widerspruch": "#c62828"}.get(schluessel, "#d4d8e2")
                            if n and schluessel in ("pruef", "widerspruch") else "#d4d8e2")

    # ---------------- Knotenpunkte links (B1) ----------------
    def _knoten_zeigen(self, erzwingen=False):
        rahmen = getattr(self, "_knoten_rahmen", None)
        if rahmen is None or self.arbeitet:
            return
        try:
            punkte = self.tuer.knotenpunkte()
            zeilen = []

            def sammeln(liste, ebene, pfad):
                for p in liste:
                    weg = pfad + (p["id"] or p["name"],)
                    offen = weg in self._knoten_offen and p.get("hat_kinder") and p["id"]
                    zeilen.append((p, ebene, weg, bool(offen)))
                    if offen and ebene < 8:
                        sammeln(self.tuer.knoten_kinder(p["id"], weg), ebene + 1, weg)
            sammeln(punkte, 0, ())
        except Exception as fehler:
            zeilen, punkte = [], []
            self._knoten_fehler = str(fehler) or type(fehler).__name__
        m = getattr(self.tuer, "markiert", None)
        stand = repr([(p["id"], p["name"], p["bereiche"], p["anzahl"], p.get("vorschlaege"), p.get("widerspruch"),
                       p.get("auch"), e, w, o) for p, e, w, o in zeilen]) + repr(m.get("id") if m else None)
        if stand == self._knoten_stand and not erzwingen:
            return
        self._knoten_stand = stand
        for kind in rahmen.winfo_children():
            kind.destroy()
        tk, familie = self.tk, self._familie
        if not zeilen:
            tk.Label(rahmen, text=("Noch keine Knotenpunkte.\n„+ neuer Knotenpunkt“ unten\noder tippen: zeige Box-1 links"),
                     background=FARBE_SPALTE, foreground="#777777", font=(familie, 9), justify="left",
                     anchor="w").pack(fill="x", pady=6)
            return
        for p, ebene, weg, offen in zeilen:
            markiert = bool(m and p["id"] and m.get("id") == p["id"])
            hinter = "#eaf7fb" if markiert else "#ffffff"
            zeile = tk.Frame(rahmen, background=hinter, highlightthickness=1,
                             highlightbackground="#46b4d0" if markiert else "#d4d8e2")
            zeile.pack(fill="x", padx=(ebene * 16, 2), pady=(4, 0))
            pfeil = "▾" if offen else ("▸" if p.get("hat_kinder") else " ")
            teile = [tk.Label(zeile, text=pfeil, background=hinter, foreground="#555555", font=(familie, 9), width=2,
                              cursor="hand2" if p.get("hat_kinder") else "")]
            teile.append(tk.Label(zeile, text="◦" if p.get("verbunden") else "◉", background=hinter,
                                  foreground="#1fb5d6" if p["id"] else "#9aa3b5", font=(familie, 10)))
            name = tk.Label(zeile, text=p["name"], background=hinter, foreground="#202020" if p["id"] else "#777777",
                            font=(familie, 10, "bold" if ebene == 0 else "normal"), anchor="w", cursor="hand2")
            teile.append(name)
            for t in teile:
                t.pack(side="left")
            if not p.get("verbunden") and (ebene == 0 or p["id"]):      # [TE] ⊕ = von Hand verbinden
                plus = tk.Label(zeile, text="⊕", background=hinter, foreground="#7a3e9d", font=(familie, 11),
                                cursor="hand2")
                plus.pack(side="right", padx=(0, 4))
                plus.bind("<Button-1>", lambda ereignis, p=p: self.verbinden_fenster(p))
                zeile.plus = plus
            if p.get("verbunden"):
                art = tk.Label(zeile, text=p["verbunden"], background=hinter, foreground="#999999", font=(familie, 8))
                art.pack(side="left", padx=(4, 0))
                teile.append(art)
            if p.get("bereiche") and (ebene == 0 or p.get("woher") == "eigener Bereich" or p.get("widerspruch")):
                b = p["bereiche"][0] if len(p["bereiche"]) == 1 else "/".join(x[:1] for x in p["bereiche"])
                hell, dunkel = FARBE_CHIP.get(p["bereiche"][0], ("#eeeeee", "#555555"))
                chip = tk.Label(zeile, text=("öffentl." if b == "öffentlich" else b), background=hell, foreground=dunkel,
                                font=(familie, 8), padx=5)
                chip.pack(side="left", padx=(6, 0))
                teile.append(chip)
            if p.get("widerspruch"):
                w = tk.Label(zeile, text="⚠", background=hinter, foreground="#c62828", font=(familie, 9))
                w.pack(side="left", padx=(4, 0))
                teile.append(w)
            if p.get("vorschlaege"):
                v = tk.Label(zeile, text=f"+{p['vorschlaege']} Vorschläge", background=hinter, foreground="#d9822b",
                             font=(familie, 8, "bold"), cursor="hand2")
                v.pack(side="right", padx=(0, 6))
                v.bind("<Button-1>", lambda ereignis: self.pruefliste_fenster())
                teile.append(v)
            if p.get("anzahl"):
                a = tk.Label(zeile, text=str(p["anzahl"]), background=hinter, foreground="#888888", font=(familie, 8))
                a.pack(side="right", padx=(0, 6))
                teile.append(a)
            if p.get("auch"):
                auch = tk.Label(zeile, text="↗ auch: " + ", ".join(p["auch"][:2]), background=hinter, foreground="#999999",
                                font=(familie, 8))
                auch.pack(side="right", padx=(0, 6))
                teile.append(auch)
            if p.get("kreis"):
                k = tk.Label(zeile, text="(Kreis – STOPP)", background=hinter, foreground="#c62828", font=(familie, 8))
                k.pack(side="right", padx=(0, 6))
                teile.append(k)
            teile[0].bind("<Button-1>", lambda ereignis, w=weg, p=p: self._knoten_klappen(w, p))
            for t in [zeile] + teile[1:]:
                t.bind("<Double-Button-1>", lambda ereignis, p=p: self._knoten_doppelklick(p))
            for t in (zeile, name, teile[1]):
                t.bind("<Button-1>", lambda ereignis, p=p, w=weg: self._knoten_klick(p, w))
            for t in [zeile] + teile + ([zeile.plus] if hasattr(zeile, "plus") else []):
                t.bind("<MouseWheel>", self._knoten_rad, add="+")
                t.bind("<Button-4>", self._knoten_rad, add="+")
                t.bind("<Button-5>", self._knoten_rad, add="+")
            zeile.knoten = p                    # [TE] für Tests: welcher Punkt in dieser Zeile steht
            zeile.ebene = ebene

    def _knoten_klappen(self, weg, p):
        if not p.get("hat_kinder"):
            return
        if weg in self._knoten_offen:
            self._knoten_offen.discard(weg)
        else:
            self._knoten_offen.add(weg)
        self._knoten_zeigen(erzwingen=True)

    def _knoten_klick(self, p, weg):
        """Klick auf einen Knotenpunkt = alles, was daran hängt (auch über Umwege), im Universum markiert."""
        if p.get("hat_kinder") and weg not in self._knoten_offen:
            self._knoten_offen.add(weg)
        self._befehl(f"was hängt an {p['name']}?")

    def _knoten_doppelklick(self, p):
        if p.get("id"):
            self.bezugspunkt_fenster(p["name"])

    def _knoten_neu(self):
        """„+ neuer Knotenpunkt“ - ein kleines Fenster für den Namen (Dennis 04.10.2026). Getippt geht weiter:
        neuer Knotenpunkt Buch."""
        return self._eingabe_fenster("Neuer Knotenpunkt", "Name des neuen Knotenpunkts (z. B. Buch):",
                                     lambda name: self._befehl(f"neuer Knotenpunkt {name}"))

    def _eingabe_fenster(self, titel, frage, beim_ok):
        """Kleines Fenster mit einem Eingabefeld - Enter oder OK = beim_ok(text), Esc = abbrechen."""
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – {titel}")
        fenster.geometry("380x130")
        fenster.transient(self.root)
        tk.Label(fenster, text=frage, anchor="w").pack(fill="x", padx=12, pady=(12, 4))
        feld = tk.Entry(fenster, font=(self._familie, 11))
        feld.pack(fill="x", padx=12)
        feld.focus_set()

        def ok(ereignis=None):
            text = feld.get().strip()
            if not text:
                return None
            fenster.destroy()
            beim_ok(text)
            return text
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=12, pady=10)
        tk.Button(knoepfe, text="OK", width=10, command=ok, background="#2e8b57", foreground="#ffffff").pack(side="right")
        tk.Button(knoepfe, text="Abbrechen", command=fenster.destroy).pack(side="right", padx=(0, 6))
        feld.bind("<Return>", ok)
        fenster.bind("<Escape>", lambda ereignis: fenster.destroy())
        return fenster, feld, ok

    def _aktion(self, anzeige, funktion):
        """[TE] ab 1.29: eine Fenster-Aktion wie eine Eingabe ausführen (im Hintergrund, Antwort und Tresen wie sonst)."""
        if self.arbeitet:
            return None
        if self.tuer.wartet is not None:
            self.zeige(KI_NAME, "Erst die offene Frage unten im Tresen beantworten (oder „abbrechen“).", "hinweis")
            return None
        self.zeige("Du", anzeige, "du")
        self.arbeitet = True
        self.eingabe.sperren(True)
        self.knopf.configure(state="disabled")
        self._knoepfe_zeigen([])
        t = self.tuer

        def arbeit():
            try:
                t._freigabe, t.schlange, t.beleg_text = None, [], [anzeige]
                text = funktion()
                t._letzte_frage = text if t.wartet is not None else ""
                teile = [("luna", text)]
            except Exception as fehler:
                t.wartet = None
                teile = [("hinweis", f"Fehler: {fehler or type(fehler).__name__} – nichts gespeichert.")]
            self.ergebnisse.put(teile)
        threading.Thread(target=arbeit, daemon=True).start()
        return anzeige

    def verbinden_fenster(self, p):
        """[TE] ab 1.29: ⊕ verbinden - Einträge suchen und anklicken (mehrere mit Strg/Umschalt) oder einen neuen
        Namen tippen; „verbinden“ legt alles in EINER Vorlage vor (ein „speichern“). Im Netz ändert sich erst danach etwas."""
        if self.arbeitet:
            return None
        from tkinter import ttk
        tk = self.tk
        offen = self.__dict__.setdefault("_baumfenster", {})
        alt = offen.pop("Verbinden", None)
        if alt is not None:
            try:
                alt.destroy()
            except Exception:
                pass
        fenster = tk.Toplevel(self.root)
        offen["Verbinden"] = fenster
        fenster.title(f"{KI_NAME} – mit {p['name']} verbinden")
        fenster.geometry("460x520")
        tk.Label(fenster, text=(f"Was soll zu ◉ {p['name']} gehören? Suchen, anklicken (mehrere mit Strg oder Umschalt) – "
                                "oder einen neuen Namen tippen. Gespeichert wird erst nach deinem „speichern“."),
                 fg="#555555", wraplength=430, justify="left", anchor="w").pack(fill="x", padx=10, pady=(10, 4))
        gesucht = tk.StringVar()
        suche = tk.Entry(fenster, font=(self._familie, 11), textvariable=gesucht)
        suche.pack(fill="x", padx=10)
        rahmen = tk.Frame(fenster)
        rahmen.pack(fill="both", expand=True, padx=10, pady=6)
        liste = tk.Listbox(rahmen, selectmode="extended", activestyle="none", font=(self._familie, 10))
        rollen = ttk.Scrollbar(rahmen, orient="vertical", command=liste.yview)
        liste.configure(yscrollcommand=rollen.set)
        liste.pack(side="left", fill="both", expand=True)
        rollen.pack(side="right", fill="y")
        alle = self.tuer.verbinden_kandidaten(p.get("id"))
        sichtbar = []

        def filtern(ereignis=None):
            t = suche.get().strip().lower()
            liste.delete(0, "end")
            sichtbar.clear()
            for eid, name in alle:
                if not t or t in name.lower():
                    sichtbar.append((eid, name))
                    liste.insert("end", name)
        gesucht.trace_add("write", lambda *a: filtern())    # tippen, einfügen und diktieren
        fenster.gesucht = gesucht                           # [TE] festhalten - sonst räumt Python die Variable weg
        filtern()
        wort = tk.StringVar(value=GEHOERT_ZU)
        art = tk.Frame(fenster)
        art.pack(fill="x", padx=10)
        tk.Radiobutton(art, text=f"… gehört zu {p['name']}", variable=wort, value=GEHOERT_ZU).pack(side="left")
        tk.Radiobutton(art, text=f"… ist ein(e) {p['name']}", variable=wort, value=IST_EIN).pack(side="left", padx=(10, 0))

        def verbinden():
            gewaehlt = [sichtbar[i] for i in liste.curselection()]
            teile = [eid for eid, name in gewaehlt]
            namen = [name for eid, name in gewaehlt]
            neu = suche.get().strip()
            if not teile and neu:
                teile, namen = [neu], [neu]
            if not teile:
                self.zeige(KI_NAME, "Erst etwas anklicken – oder oben einen neuen Namen tippen.", "hinweis")
                return None
            if self.arbeitet or self.tuer.wartet is not None:
                self.zeige(KI_NAME, "Erst die offene Frage unten im Tresen beantworten.", "hinweis")
                return None
            fenster.destroy()
            w = wort.get()
            return self._aktion(f"verbinde {', '.join(namen)} mit {p['name']}",
                                lambda: self.tuer.knoten_verbinden_vorlegen(teile, p["name"], w))
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="verbinden", command=verbinden, background="#2e8b57", foreground="#ffffff",
                  padx=12).pack(side="left")
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        suche.focus_set()
        return fenster, suche, liste, wort, verbinden, sichtbar

    def knoten_aendern_fenster(self):
        """[TE] ab 1.29: „✎ ändern“ - Knotenpunkte hinzufügen, entfernen, Reihenfolge (nur Anzeige)."""
        if self.arbeitet:
            return None
        tk = self.tk
        fenster = tk.Toplevel(self.root)
        fenster.title(f"{KI_NAME} – Knotenpunkte ändern")
        fenster.geometry("420x380")
        tk.Label(fenster, text=("Deine Knotenpunkte links – nur die Anzeige. Im Netz ändert sich dabei nichts "
                                "(alle Verbindungen bleiben)."), fg="#555555", wraplength=390, justify="left",
                 anchor="w").pack(fill="x", padx=10, pady=(8, 4))
        liste = tk.Listbox(fenster, activestyle="none")
        liste.pack(fill="both", expand=True, padx=10)
        namen = [k["name"] for k in self.tuer._knoten_liste()]
        for n in namen:
            liste.insert("end", n)

        def sichern():
            self.tuer.knoten_reihenfolge(list(liste.get(0, "end")))
            self._knoten_zeigen(erzwingen=True)

        def schieben(richtung):
            wahl = liste.curselection()
            if not wahl:
                return
            i = wahl[0]
            j = i + richtung
            if 0 <= j < liste.size():
                text = liste.get(i)
                liste.delete(i)
                liste.insert(j, text)
                liste.selection_set(j)
                sichern()

        def entfernen():
            wahl = liste.curselection()
            if wahl:
                liste.delete(wahl[0])
                sichern()
        zeile = tk.Frame(fenster)
        zeile.pack(fill="x", padx=10, pady=6)
        tk.Button(zeile, text="↑", width=3, command=lambda: schieben(-1)).pack(side="left")
        tk.Button(zeile, text="↓", width=3, command=lambda: schieben(1)).pack(side="left", padx=(4, 0))
        tk.Button(zeile, text="entfernen", command=entfernen).pack(side="left", padx=(8, 0))
        neu = tk.Entry(zeile, width=16)
        neu.pack(side="left", padx=(12, 4))

        def dazu(ereignis=None):
            name = neu.get().strip()
            if not name:
                return
            neu.delete(0, "end")
            fenster.destroy()
            self._befehl(f"zeige {name} links")
        neu.bind("<Return>", dazu)
        tk.Button(zeile, text="+ dazu", command=dazu).pack(side="left")
        tk.Button(fenster, text="Schließen", command=fenster.destroy).pack(side="right", padx=10, pady=(0, 8))
        return fenster, liste, schieben, entfernen

    # ---------------- Fenster 1.29: rechte Spalte ----------------
    def _rechts_bauen(self, rechts):
        tk, familie = self.tk, self._familie
        kopf = tk.Frame(rechts, background="#ffffff")
        kopf.pack(fill="x", padx=12, pady=(10, 4))
        tk.Label(kopf, text="UNIVERSUM", background="#ffffff", foreground="#7a3e9d",
                 font=(familie, 9, "bold")).pack(side="left")
        self._uhr = tk.Label(kopf, text="", background="#ffffff", foreground="#202020", font=(familie, 9, "bold"))
        self._uhr.pack(side="right")
        leinwand = tk.Canvas(rechts, width=240, height=150)
        leinwand.pack(fill="x", padx=12)
        self.universum_klein = NetzBild(leinwand, self._universum_holen, klein=True,
                                        beim_klick=self.universum_fenster)
        self._zustand_punkt = tk.Label(rechts, text="● bereit", background="#ffffff", foreground="#2e8b57",
                                       font=(familie, 9), anchor="w")
        self.uebersicht = tk.Text(rechts, width=34, wrap="word", font=(familie, 9), state="disabled",
                                  padx=12, pady=8, relief="flat", borderwidth=0, background="#ffffff", cursor="arrow")
        self.uebersicht.pack(side="top", fill="both", expand=True)
        self._zustand_punkt.pack(side="bottom", fill="x", padx=12, pady=(0, 8))
        u = self.uebersicht
        u.tag_configure("kopf", font=(familie, 9, "bold"), foreground="#7a3e9d", spacing1=10, spacing3=2)
        u.tag_configure("fett", font=(familie, 9, "bold"))
        u.tag_configure("grau", foreground="#888888")
        u.tag_configure("gruen", foreground="#2e8b57")
        u.tag_configure("orange", foreground="#d9822b")
        u.tag_configure("link", foreground="#1f4e8c", underline=True)
        for b in BEREICHE:
            hell, dunkel = FARBE_CHIP[b]
            u.tag_configure("chip_" + b, background=hell, foreground=dunkel)
            u.tag_bind("bereich_" + b, "<Button-1>", lambda ereignis: self.bereiche_fenster())
            u.tag_bind("bereich_" + b, "<Enter>", lambda ereignis: u.configure(cursor="hand2"))
            u.tag_bind("bereich_" + b, "<Leave>", lambda ereignis: u.configure(cursor="arrow"))
        for marke, befehl in (("protokoll", self.protokoll_fenster), ("markiert", self.universum_fenster),
                              ("entmarkieren", self._entmarkieren)):
            u.tag_bind(marke, "<Button-1>", lambda ereignis, b=befehl: b())
            u.tag_bind(marke, "<Enter>", lambda ereignis: u.configure(cursor="hand2"))
            u.tag_bind(marke, "<Leave>", lambda ereignis: u.configure(cursor="arrow"))

    def _entmarkieren(self):
        self.tuer.markiert = None
        self._uebersicht_zeigen()

    def _uhr_zeigen(self):
        uhr = getattr(self, "_uhr", None)
        if uhr is None:
            return
        tage = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")
        jetzt_ = datetime.now()
        try:
            uhr.configure(text=f"{tage[jetzt_.weekday()]} {jetzt_:%d.%m.%Y} · {jetzt_:%H:%M}")
        except Exception:
            return
        tag_ = jetzt_.date()
        if getattr(self, "_uhr_tag", None) not in (None, tag_):     # um Mitternacht springt HEUTE auf den neuen Tag
            self._uebersicht_zeigen()
        self._uhr_tag = tag_
        self.root.after(20000, self._uhr_zeigen)

    # ---------------- Protokoll „Heute“ (B5) ----------------
    def protokoll_fenster(self):
        """[TE] ab 1.29 (B5): jede Änderung von heute mit Zeitpunkt und Quelle; filtern nach Quelle und Knotenpunkt;
        „zurücknehmen“ schickt „Protokoll <Nr> zurücknehmen“ (mit Rückfrage, nichts gelöscht)."""
        if self.arbeitet:
            return None
        from tkinter import ttk
        tk = self.tk
        offen = self.__dict__.setdefault("_baumfenster", {})
        alt = offen.pop("Protokoll", None)
        if alt is not None:
            try:
                alt.destroy()
            except Exception:
                pass
        fenster = tk.Toplevel(self.root)
        offen["Protokoll"] = fenster
        fenster.title(f"{KI_NAME} – Protokoll heute")
        fenster.geometry("820x480")
        oben = tk.Frame(fenster)
        oben.pack(fill="x", padx=10, pady=(8, 4))
        tk.Label(oben, text="Quelle:").pack(side="left")
        quellen = ["alle"] + self.tuer.protokoll_quellen()
        q = tk.StringVar(value="alle")
        wahl_q = ttk.Combobox(oben, textvariable=q, values=quellen, width=18, state="readonly")
        wahl_q.pack(side="left", padx=(4, 12))
        tk.Label(oben, text="Knotenpunkt:").pack(side="left")
        knoten = ["alle"] + [k["name"] for k in self.tuer._knoten_liste()]
        kp = tk.StringVar(value="alle")
        wahl_k = ttk.Combobox(oben, textvariable=kp, values=knoten, width=18, state="readonly")
        wahl_k.pack(side="left", padx=(4, 12))
        zahlen = tk.Label(oben, text="", fg="#555555")
        zahlen.pack(side="right")
        rahmen = tk.Frame(fenster)
        rahmen.pack(fill="both", expand=True, padx=10)
        baum = ttk.Treeview(rahmen, columns=("zeit", "quelle", "art", "was"), show="headings", selectmode="browse")
        for spalte, text, breite in (("zeit", "Zeit", 60), ("quelle", "Quelle", 130), ("art", "Art", 110), ("was", "Was", 480)):
            baum.heading(spalte, text=text, anchor="w")
            baum.column(spalte, width=breite, stretch=spalte == "was", anchor="w")
        rollen = ttk.Scrollbar(rahmen, orient="vertical", command=baum.yview)
        baum.configure(yscrollcommand=rollen.set)
        baum.pack(side="left", fill="both", expand=True)
        rollen.pack(side="right", fill="y")
        nummern = {}

        def fuellen(ereignis=None):
            baum.delete(*baum.get_children())
            nummern.clear()
            liste = self.tuer.protokoll(quelle=None if q.get() == "alle" else q.get(),
                                        knoten=None if kp.get() == "alle" else kp.get())
            for x in reversed(liste):
                iid = baum.insert("", "end", values=(x["t"][11:16], x["quelle"],
                                                     x["art"] + ("" if x["gilt"] else " (gilt nicht)"), x["text"]))
                nummern[iid] = x
            z = {a: sum(1 for x in liste if x["art"] == a) for a in ("neu", "geändert", "zurückgenommen")}
            zahlen.configure(text=f"{z['neu']} neu · {z['geändert']} geändert · {z['zurückgenommen']} zurückgenommen")
        wahl_q.bind("<<ComboboxSelected>>", fuellen)
        wahl_k.bind("<<ComboboxSelected>>", fuellen)
        fuellen()

        def zuruecknehmen():
            wahl = baum.selection()
            if not wahl:
                self.zeige(KI_NAME, "Erst eine Zeile im Protokoll anklicken.", "hinweis")
                return None
            x = nummern[wahl[0]]
            if self.arbeitet or self.tuer.wartet is not None:
                self.zeige(KI_NAME, "Erst die offene Frage unten beantworten.", "hinweis")
                return None
            fenster.destroy()
            self.senden(f"Protokoll {x['nr']} zurücknehmen")
            return x["nr"]
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=10, pady=8)
        tk.Button(knoepfe, text="zurücknehmen (wird „veraltet“)", command=zuruecknehmen).pack(side="left")
        tk.Button(knoepfe, text="Aktualisieren", command=fuellen).pack(side="left", padx=(6, 0))
        tk.Button(knoepfe, text="Schließen", command=fenster.destroy).pack(side="right")
        return fenster, baum, nummern, q, kp, fuellen, zuruecknehmen

    # ---------------- Einstellungen (B4: Speicherort, Sprachzentrum) ----------------
    def einstellungen_fenster(self):
        tk = self.tk
        offen = self.__dict__.setdefault("_baumfenster", {})
        alt = offen.pop("Einstellungen", None)
        if alt is not None:
            try:
                alt.destroy()
            except Exception:
                pass
        fenster = tk.Toplevel(self.root)
        offen["Einstellungen"] = fenster
        fenster.title(f"{KI_NAME} – Einstellungen")
        fenster.geometry("560x330")
        familie = self._familie
        zeilen = [("Speicherort", self.speicherpfad), ("Sprachzentrum", self.z.text() if self.z else "aus"),
                  ("Eingabefeld", "Windows-Feld (Win+H diktiert hinein)" if self.eingabe.art == "windows" else "einfaches Feld"),
                  ("Programmordner", programmordner()), ("Version", VERSION + ("  –  TESTFASSUNG (Kopie)" if TESTFASSUNG else ""))]
        for titel, wert in zeilen:
            z = tk.Frame(fenster)
            z.pack(fill="x", padx=12, pady=(8, 0))
            tk.Label(z, text=titel + ":", width=15, anchor="w", font=(familie, 9, "bold")).pack(side="left")
            tk.Label(z, text=wert, anchor="w", justify="left", wraplength=380, font=(familie, 9)).pack(side="left")
        knoepfe = tk.Frame(fenster)
        knoepfe.pack(fill="x", padx=12, pady=14)
        tk.Button(knoepfe, text="Speicher-Ordner öffnen",
                  command=lambda: self.tuer._oeffnen(os.path.dirname(self.speicherpfad))).pack(side="left")
        tk.Button(knoepfe, text="Texte-Ordner öffnen", command=self.texte_oeffnen).pack(side="left", padx=(6, 0))
        tk.Button(knoepfe, text="Bereiche …", command=self.bereiche_fenster).pack(side="left", padx=(6, 0))
        tk.Label(fenster, text=("Den Speicherort wählst du beim ersten Start; er steht in luna-einstellungen.json "
                                "neben Luna. Das Sprachzentrum läuft nur auf diesem PC."), fg="#777777",
                 wraplength=530, justify="left", anchor="w").pack(fill="x", padx=12)
        tk.Button(fenster, text="Schließen", command=fenster.destroy).pack(side="right", padx=12, pady=10)
        return fenster

    def _pruef_darunter(self, p):
        """[TE] ab 1.29: die Zeile unter einem Prüflisten-Vorschlag - Satz aus dem Text, KI aus dem Eingang oder der
        Grund bei einem Vorschlag zu einem Knotenpunkt."""
        if p.get("knoten"):
            return f"Vorschlag von {KI_NAME} zum Knotenpunkt {p['knoten']} – warum: {p.get('warum', '')}"
        if p.get("eingang"):
            return f"Vorschlag von {p.get('ki') or self.tuer._ki_name(p['datei'])} – {text_anzeige(p['datei'])}, Zeile {p['zeile']}"
        return f"„{p.get('text') or p['satz']}“ – {text_anzeige(p['datei'])}, Zeile {p['zeile']}"


def speicher_oeffnen(pfad):
    """Speicher öffnen. Ist er beschädigt, biete ich an, die neueste lesbare
    Schattenkopie zurückzuholen (die beschädigte Datei bleibt daneben liegen).
    Klappt nur die neue Schattenkopie nicht, ist das kein Grund zur Sorge:
    Luna läuft weiter. Liefert (speicher, zeitpunkt der schattenkopie, hinweis)."""
    from tkinter import messagebox
    if os.path.exists(pfad) and Speicher.pruefe_datei(pfad) == "beschädigt":
        kopie = neueste_schattenkopie(pfad)
        if kopie is None:
            raise RuntimeError(f"Mein Speicher lässt sich nicht lesen:\n{pfad}\n"
                               "Eine Schattenkopie gibt es nicht. Ich habe nichts verändert.")
        if not messagebox.askyesno(
                KI_NAME, "Mein Speicher lässt sich nicht lesen (zum Beispiel nach einem Absturz).\n\n"
                         f"Soll ich die neueste Schattenkopie zurückholen?\n{os.path.basename(kopie)}\n\n"
                         "Die beschädigte Datei lege ich daneben - sie wird nicht gelöscht."):
            raise RuntimeError("Der Speicher ist beschädigt. Ich habe nichts verändert.")
        beiseite = wiederherstellen(pfad, kopie)
        messagebox.showinfo(KI_NAME, f"Zurückgeholt: {os.path.basename(kopie)}\n"
                                     f"Beschädigte Datei liegt daneben: {os.path.basename(beiseite)}")
    hinweis = None
    try:
        schatten = schattenkopie(pfad)
    except Exception as fehler:                     # [TE] Sicherung fehlgeschlagen: nur Hinweis
        schatten, hinweis = None, (f"Die Schattenkopie hat diesmal nicht geklappt ({fehler}). "
                                   "Dein Speicher ist unverändert, ich laufe normal weiter.")
    return Speicher(pfad), schatten, hinweis


def fenster_starten():
    import tkinter as tk
    if os.name == "nt":
        try:                            # [TE] COM vor dem ersten Fenster (für die Diktier-Schnittstelle)
            import ctypes
            ctypes.WinDLL("ole32").OleInitialize(None)
        except Exception:
            pass
    root = tk.Tk()
    root.withdraw()
    if TESTFASSUNG:                             # [TE] ab 1.29: frische Kopie - nichts Echtes wird verändert
        test_vorbereiten()
    ordner = speicherort(root)
    pfad = os.path.join(ordner, SPEICHER_DATEI)
    speicher, schatten, hinweis = speicher_oeffnen(pfad)
    zentrum = Sprachzentrum(programmordner())
    module = Modulverwaltung(os.path.join(programmordner(), ORDNER_MODULE),
                             einstellungen_laden, einstellungen_speichern)
    tuer = Tuer(speicher, zentrum, module)
    zentrum.starten(tuer.kontext.vorwaermen())
    root.deiconify()
    fenster = Fenster(root, tuer, zentrum, pfad, schatten)
    fenster.zeige(KI_NAME, tuer.begruessung())
    if fenster.feld_hinweis:
        fenster.zeige(KI_NAME, fenster.feld_hinweis, "hinweis")
    if hinweis:
        fenster.zeige(KI_NAME, hinweis, "hinweis")
    if zentrum.status != "lädt":
        fenster.zeige(KI_NAME, f"Mein Sprachzentrum ist aus: {zentrum.grund}. "
                               "Feste Sätze verstehe ich trotzdem ('hilfe').", "hinweis")
    try:                                        # [TE] ab 1.16: neue Vorschläge im Eingang
        neu = len(tuer.eingang_neu())
        if neu:
            fenster.zeige(KI_NAME, (f"Im Eingang liegen {neu} neue Vorschläge anderer KIs – 'prüfe eingang'."
                                    if neu <= EINGANG_GRENZE else          # [TE] ab 1.23: Eingang-Schutz
                                    f"Im Eingang liegen {neu} neue Zeilen – 'prüfe eingang' zeigt erst eine Übersicht."),
                          "hinweis")
    except Exception:
        pass
    for e in module.neue():
        fenster.zeige(KI_NAME, f"Im Ordner '{ORDNER_MODULE}' liegt ein Modul, das noch aus ist: "
                               f"{module.name(e)}. Einschalten mit: modul einschalten {module.name(e)}", "hinweis")
    for e in module.gefunden:
        if e.get("zustand") == "fehler":
            fenster.zeige(KI_NAME, f"Modul {e['datei']} ist aus: {e.get('grund')}", "hinweis")
    fenster.nachher()

    def schliessen():
        zentrum.beenden()
        if tuer.vorleser is not None:            # [TE] ab 1.12
            tuer.vorleser.anhalten()
        if tuer.spracheingabe is not None:       # [TE] ab 1.13
            tuer.spracheingabe.fertig()
        try:
            speicher.schliessen()
        finally:
            root.destroy()
    root.protocol("WM_DELETE_WINDOW", schliessen)
    root.mainloop()


def markiermodus_aus():
    """[TE] Unter Windows den Markier-Modus der Konsole abschalten (Bau-Frage)."""
    if os.name != "nt":
        return
    try:
        import ctypes
        k = ctypes.windll.kernel32
        h = k.GetStdHandle(-10)
        m = ctypes.c_uint32()
        if k.GetConsoleMode(h, ctypes.byref(m)):
            k.SetConsoleMode(h, (m.value & ~0x0040) | 0x0080)
    except Exception:
        pass


def ja_oder_nein(frage):
    while True:
        antwort = input(frage).strip().rstrip(".!").lower()
        if antwort in JA:
            return True
        if antwort in NEIN:
            return False
        print("Bitte mit ja oder nein antworten.")


def exe_bauen():
    """[TE] Baut aus Luna.py eine eigenständige Luna.exe (ohne schwarzes
    Konsolenfenster). Braucht einmalig Internet für PyInstaller."""
    ordner = programmordner()
    skript = os.path.abspath(__file__)
    bau = os.path.join(ordner, "_bau")
    ziel = os.path.join(ordner, "dist", "Luna.exe" if os.name == "nt" else "Luna")
    print("\nSchritt 1 von 2: Bauwerkzeug PyInstaller holen (einmalig, braucht Internet) ...\n")
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pyinstaller"])
    if r.returncode != 0:
        print("\nPyInstaller konnte nicht geholt werden. Bitte Internetverbindung prüfen.")
        return False
    print("\nSchritt 2 von 2: Luna bauen (dauert etwa 1-3 Minuten) ...\n")
    r = subprocess.run([sys.executable, "-m", "PyInstaller", "--onefile", "--windowed",
                        "--clean", "--noconfirm", "--name", "Luna",
                        "--distpath", os.path.join(ordner, "dist"),
                        "--workpath", os.path.join(bau, "arbeit"),
                        "--specpath", bau, skript], cwd=ordner)
    if r.returncode != 0 or not os.path.exists(ziel):
        print("\nDer Bau hat nicht geklappt. Die Meldungen oben zeigen den Grund.")
        return False
    shutil.rmtree(bau, ignore_errors=True)
    print(f"\nFertig! Deine Datei liegt hier:\n  {ziel}")
    print(f"Lege sie in den Ordner, in dem auch '{ORDNER_RECHENTEIL}', '{ORDNER_MODELL}' "
          f"und '{ORDNER_MODULE}' liegen.")
    return True


def main():
    if not getattr(sys, "frozen", False) and "--fenster" not in sys.argv:
        markiermodus_aus()
        print("=" * 52)
        print(f"  {KI_NAME}  ·  Version {VERSION}")
        print("=" * 52)
        name = "Luna.exe" if os.name == "nt" else "Luna-Programmdatei"
        if TESTFASSUNG:                         # [TE] ab 1.29: die Testfassung baut nie eine Luna.exe
            print(f"\n  TESTFASSUNG – ich arbeite mit einer KOPIE deines Speichers (Ordner '{TEST_ORDNER}').")
            print("  Deine normale Luna bleibt, wie sie ist. Weiter mit: n")
        bauen = ja_oder_nein(f"\nSoll ich eine {name} bauen? (ja/nein) ")
        if bauen and TESTFASSUNG:
            print("  In der Testfassung baue ich keine Luna.exe – ich starte das Fenster.")
        elif bauen:
            exe_bauen()
            input("\nEnter drücken zum Beenden.")
            return
    fenster_starten()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        pass
    except Exception as fehler:
        try:                                    # Fehler sichtbar machen, auch ohne Konsole
            import tkinter as tk
            from tkinter import messagebox
            tk.Tk().withdraw()
            messagebox.showerror(KI_NAME, f"Es ist ein Fehler aufgetreten:\n{fehler}")
        except Exception:
            print(f"\nEs ist ein Fehler aufgetreten: {fehler}")

