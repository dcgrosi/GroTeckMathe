# Prüfzahl V2 (ohne Germanzia)

**Haus-Chiffre · Integritätsprüfung · Beschreibung vom 24.12.2026**

Diese Seite beschreibt die Prüfzahl V2 in Sprache. Sie enthält **keinen lauffähigen Code** — das Werkzeug (das Luna-Modul LUNA/M13.2) bleibt privat (Schutzhaltung vom 05.12.2026).

---

## Was die Prüfzahl ist

Ein Fingerabdruck für Worte: Aus einem Text (1 bis 20 Großbuchstaben) werden **acht Zahlen zwischen 0 und 25** gerechnet. Wer auch nur einen Buchstaben ändert, bekommt eine andere Prüfzahl. Damit lässt sich prüfen, ob ein Text noch derselbe ist wie beim letzten Mal.

Die Prüfzahl ist eine **Integritätsprüfung** — sie ist keine Verschlüsselung, kein Passwortschutz und keine Sicherheitsfreigabe. Sie sagt nur: „Das ist noch dasselbe." oder „Da wurde etwas gedreht."

## Der Weg in vier Schritten

**Schritt 1 — Deutsche Reihung.** Jeder Buchstabe bekommt seine Position im deutschen Alphabet: A = 1, B = 2, …, Z = 26. Keine Gematria, keine Sonderwerte. (Eine Gematria-Tabelle war in der ersten Fassung mitgekommen; sie wurde am 24.12.2026 auf Dennis' Bescheid entfernt — der Text heißt nur noch: Zahlen wie im Deutschen ausschreiben.)

**Schritt 2 — Zehn Runden.** Der Text wird als Kreis gelesen: Der letzte Buchstabe steht neben dem ersten. In jeder Runde bekommt jeder Platz eine neue Zahl — aus sich selbst, seinem Nachbarn links und seinem Nachbarn rechts, zusammen und wieder auf 0 bis 25 verengt. Dazu kommt als dritter Betrag die **Position des Platzes im Text** — dadurch wird die Reihenfolge der Buchstaben festgehalten. Das Ganze zehnmal.

**Schritt 3 — Treppen-Reduktion.** Die Werte wandern über zwei Ebenen in vier Töpfe (nach dem Rest bei 4). Jeder Topf zählt zweimal mit: die **Summe** seiner Werte UND die **Anzahl** seiner Werte. Alles wird wieder auf 0 bis 25 verengt, das Ende eines Topfes wird zum Anfang des nächsten gerechnet (Fahrradkette). Am Ende stehen acht Zahlen.

**Schritt 4 — Klarschrift.** Die acht Zahlen werden als deutsche Worte ausgeschrieben: „EINS IST 0, ZWEI IST 20 …". Die Wortform ist der Selbsttest: Wer das Ergebnis zurückliest und es falsch dreht, fällt auf — denn **EINUNDZWANZIG** und **ZWANZIGUNDEINS** ergeben verschiedene Prüfzahlen. Deutsch kennt die Drehung nicht, die Prüfzahl schon.

## Beispiel

```
Eingabe:  GROTECKHAUSTECHNIKS
Ausgabe:  0, 20, 12, 10, 19, 15, 0, 0
```

## Was sie leistet und was nicht

| Frage | Antwort |
|---|---|
| Zeigt sie veränderte Buchstaben? | Ja — ein anderer Buchstabe, eine andere Drehung oder ein anderes Wort ergibt eine andere Prüfzahl |
| Zeigt sie, **wo** geändert wurde? | Nein — sie sagt nur „anders", nicht „wo" |
| Kann man aus der Prüfzahl den Text zurückrechnen? | Nein — der Weg ist eine Einbahn |
| Ist das sicher wie ein Schloss? | Nein — Integrität, keine Verschlüsselung; keine Sicherheitsfreigabe |
| Ist sie bewiesen? | Es gibt nichts zu beweisen — sie ist ein Rechenweg, getestet (u. a. 2.000 Wortproben, 100 % Treffer bei Ein-Buchstaben-Änderungen), nicht formalisiert |

## Stand des Werkzeugs

- Als Modul **LUNA/M13.2** in Dennis' Luna (1.29) eingebaut und am 24.12.2026 gegen den echten Einbauweg geprüft (Steckbrief-Prüfung, Einschalten nur auf Freigabe, Sicherheitsregel „Datei geändert → Modul aus" bestätigt).
- Der Code liegt **nicht** in diesem öffentlichen Repository — nur diese Beschreibung.

## Ehrlichkeit

Eine Beschreibung kann nachgebaut werden — das ist bei jeder offenen Rechnung so, auch bei dieser. Die Beschreibung ist ehrlich; das fertige Werkzeug bleibt trotzdem draußen, weil es Dennis' Unternehmen dient und nicht der Auslage. Dennis' Motto gilt auch hier: so wenig wie nötig, so viel wie benötigt.
