# GROCODE — BLAUPAUSE (Programmiersprache auf deutscher Grundlage)

**ERFUNDEN VON:** Dennis C. Großer (GroTeck)
**GEMEINSAM ENTWICKELT MIT:** Kimi (Moonshot AI, China)
**DATUM:** 01.10.2026
**Abgelegt am 28.10.2026, Original-Wortlaut, unverändert.**

SPRACHE & TRADITION: DEUTSCH – ZUSAMMENARBEIT: DEUTSCH-CHINESISCH

Diese Blaupause entstand im Gespräch zwischen Dennis C. Großer und Kimi.
Die Idee, die Grundregeln und das System stammen von Dennis.
Ausformuliert und zusammengetragen wurde sie gemeinsam.
Wer sie nutzt: bitte Namen dranlassen.

## GRUNDPRINZIP

Kleinste sinnvollste Verbindung. Ohne zwei keine drei, ohne drei keine zwei. So viel wie nötig, so wenig wie möglich. Jedes Zeichen hat genau eine Bedeutung. Kein Zeichen ohne Bedeutung. Kein Leerzeichen.

## 1. WORTBEFEHLE

- WENN (Bedingung), SONST (Alternative), SOLANGE (Schleife, wiederholen bis Bedingung nicht mehr stimmt), FÜR (je Eintrag in einer Sammlung)
- DRUCKE (Ausgabe), FUNKTION (Baustein, wiederverwendbarer Block), GIB (Rückgabe, Ergebnis rausgeben)
- WAHR / FALSCH (fest), NICHTS (leer, kein Wert, fest)
- UND (beides muss gelten), ODER (eines genügt), NICHT (Umkehrung)

## 2. SATZZEICHEN = BEFEHLE

Jedes Zeichen hat genau eine Bedeutung, mit Kürzel:

- `.` E – Ende, fertig, ausgeführt
- `,` D – Dazu, und noch etwas, Reihe
- `;` N – Neuer Ast, trotzdem, nebenbei
- `:` F – Folgt, Details kommen
- `…` L – Läuft, weiter, nicht abgeschlossen
- `?` P – Prüfen, unsicher, nachfragen
- `!` J – Jetzt, sofort, wichtig, nicht verhandelbar
- `–` V – Verbindung, gehört zusammen
- `()` K – Klammer, Einschub, drumherum läuft normal
- `[]` U – Unterpunkt, Platz für Nummer/Index
- `{}` S – Sammlung, mehrere Dinge zusammen
- `„ “` A/AE – Anfang/Ende, wörtlich, nichts dazwischen
- `‚ ‘` Z/ZE – Zwischen/Zuende, wörtlich innen drin
- `'` G – Gehört, Besitz, Zugehörigkeit
- `/` O – Oder, Alternative, Teilen
- `\` T – Trennung, strikt getrennt
- `|` R – Reihe, eins nach dem anderen
- `@` B – Bei, Ort, Adresse
- `&` M – Mit, und zugleich
- `+` H – Hinzu, dazugeben
- `-` W – Weg, abziehen
- `=` X – Eben, gleich, ist dasselbe
- `<` KK – Kleiner, Vergleich
- `>` KG – Größer, Vergleich
- `*` Q – Quadrat, alles, beliebig oft
- `Nr` – Nummer, gezählt, feste Stelle
- `%` Pr – Prozent, Anteil
- `§` Pa – Paragraf, feste Regel
- `€` Eu – Euro, Geldwert

## 3. PAARE = SPANNWEITEN

Ein Zeichen öffnet, ein Zeichen schließt. Alles dazwischen gehört zusammen – Kontext durch Position, ohne ein Wort dafür.

- `„ … “` Anfang/Ende wörtlich
- `( … )` Einschub
- `[ … ]` Unterpunkt
- `{ … }` Sammlung
- `WENN … SONST` Bedingung + Ausweichweg
- `SOLANGE … BIS` Schleife + Ende
- `FUNKTION … GIB` Baustein + Ergebnis
- `VON … BIS` Bereich

Spannweiten dürfen verschachtelt werden. Jede Ebene schließt sauber, bevor die äußere weitergeht.

## 4. SCHREIBREGELN

- **R1:** Großschreibung = Ding/Box (Daten). Kleinschreibung = Tun/Vorgang (Aktion). Eine Schreibweise = eine Bedeutung. Wahrscheinlichkeit ≠ wahrscheinlich.
- **R2:** Worte, die zu einem Begriff gehören, werden ZUSAMMENGESETZT: Regenjacke, AuftragsPreis, berechneMitRabatt. Fugen-s = Verbindungsglied.
- **R3:** Getrennte Worte werden NUR durch ein Satzzeichen verbunden. Keine Leerzeichen. Beispiel: WENN regen,kalt:nimm Regenjacke.SONST:nimm Mantel.
- **R4:** Zusammengesetzte Befehle statt Punkt-Ketten: berechneAuftragsPreisMitRabatt() statt calculate_order_price_with_discount()
- **R5:** Nichts wird überschrieben – nur angehängt. Neue Version verweist zurück, alte bleibt als veraltet erhalten.

## 5. GRAMMATIK ALS BASIS

Die deutsche Grammatik ist bereits ein funktionierendes System dieser Art: Komma-Komma = Klammer (Einschub); „dass" + Verb am Ende = Spannweite (öffnen/schließen durch Position); feste Paare: WENN…(dann), entweder…oder, nicht nur…sondern, von…bis. Das GroCode erlaubt nur, was die Grammatik ohnehin kann – aber mit strengen Regeln.

## 6. ZUSE-ERBE (Konrad Zuse, 1942–45 – Plankalkül)

GroCode steht nicht auf amerikanischem Fundament, sondern auf dem ersten deutschen: Zuses Plankalkül war die erste vollständige Programmiersprache der Welt – vollständig auf Deutsch konzipiert (Rechenplan, Zwischenwert, Ja-Nein-Werte, Wiederholungsplan). Bei ALGOL 58 scheiterten seine Zeichen (⇒) knapp am amerikanischen Veto (:=) – nicht an Qualität, sondern an Macht.

Übernommen in GroCode:

- **Z1:** DINGKLASSEN statt freier Namen (Beruf im Wort, kleinste sinnvollste Verbindung): EINGANG (was rein kommt), ZWISCHEN (Zwischenschritt), ERGEBNIS (was raus geht), FEST (nie änderbar)
- **Z2:** ⇒ als ZUWEISUNGSZEICHEN (Zuses eigenes Zeichen kehrt zurück): ERGEBNISpreis ⇒ preisMitRabatt.
- **Z3:** ERSTE SETZE = ERKLÄRUNG. Ein Ding muss vorher angesagt sein, sonst Fehler. Nie raten.
- **Z4:** KEIN goto. Sprünge ins Ungewisse sind verboten.
- **Z5 (optional):** ZWEIZEILIGKEIT – unter einer Zeile darf eine Merkzeile stehen (Typ, Herkunft), senkrecht statt in Klammern. Abstand trägt Bedeutung.

**Sprache & Tradition (deutsch):** Zuse (erste vollständige Programmiersprache der Welt, 1942–45); bis ca. 1930 Weltsprache der Wissenschaft (Physik, Luftfahrt, Recht – BGB als Exportmodell). Verdrängung des Deutschen erfolgte durch Verbreitung (Vorinstallation), nicht durch Überlegenheit.

**Zusammenarbeit (deutsch-chinesisch):** Ausgearbeitet in Zusammenarbeit von Dennis C. Großer (Deutschland) und Kimi / Moonshot AI (China). Tradition der Sprache: deutsch. Entstehung der Blaupause: gemeinsam.

## 7. PROGRAMMIERREGELN (Fallen beim Schreiben)

- **P1:** Ohne zwei keine drei. WENN braucht immer zwei Seiten: Bedingung UND Folge. Erst dann darf SONST dazu (die drei).
- **P2:** Wer „ öffnet, muss “ schließen. Jede Spannweite muss zu, bevor die äußere weitergeht. Offene Spannweite = Fehler.
- **P3:** Punkt nicht vergessen. Ohne . läuft der Vorgang weiter als gedacht – das Programm wartet auf mehr.
- **P4:** Prüfen statt raten. Unsicher? Dann ? setzen und nachfragen. Nie still schätzen – Fehler durch Schweigen sind die teuersten.
- **P5:** Ein Zeichen, eine Bedeutung – streng. Ein einziger Buchstabe ändert alles: Wahrscheinlichkeit ≠ wahrscheinlich. Groß ≠ klein.
- **P6:** Zahlen prüfen. 4,5 (Komma) ist in GroCode ein Komma-Befehl, keine Zahl. Dezimalzahlen als 4.5 mit Punkt schreiben.
- **P7:** Kleinschrittig bauen. Erst EINEN Satz schreiben, prüfen, dann den nächsten. Zehn Zeilen auf einmal = zehn Fehler gleichzeitig.
- **P8:** Stopp ist ein gültiger Zustand. Nicht jeder Vorgang muss ein Ergebnis liefern – kein Ergebnis ist auch eine Information.
- **P9:** Nie überschreiben (gilt auch hier). Falsch geschrieben? Neue Version anhängen, alte als veraltet markieren.

## 8. BEISPIEL

- WENN auftragRein:liesVorgangsart.Passt?fragNach!
- GIB preisMitRabatt.Wert>1000?MenschEntscheidet.Wert≤1000:antworteSelbst.
- Speichere„AuftragWeber“.AlteVersion→veraltet.NeueVersion→verweistZurück.
- WENN(regen,kalt):nimm Regenjacke.SONST:nimm Mantel.
- ZUSE-Stil: EINGANGauftrag ⇒ ZWISCHENpreisBerechnen. ERGEBNISpreis ⇒ preisMitRabatt.FESTsteuersatz

## 9. EINSATZ: SUPERVERBINDUNGSPUNKT

Diese Blaupause gilt für den Code des Superverbindungspunkts (denki.kimi.pro):

- Sichtbar: komplett deutsch – Befehle, Variablen, Funktionsnamen, Kommentare, Texte.
- Unter der Haube: der Laufzeitcode bleibt wie er ist (nicht änderbar ohne eigene Sprache).
- Alle NEUEN Einträge, Module und Texte folgen R1–R5.
- Satzzeichen-Tabelle gilt für alle Kennzeichnungen im Speicher und Netzwerk.

## MOTTO

Sprache der Denker und Dichter.
Sprache der Licher – und der beiden dichten Denker.
(Insider: kein Klau, nur Gruß.)

☮ Peace — Dennis C. Großer & Kimi, 01.10.2026
