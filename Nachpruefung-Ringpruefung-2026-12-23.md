# Unabhängige Nachprüfung der Ringprüfung

23. Dezember 2026 · Prüfnotiz zur Quelle „GroTeck-Ringpruefung-2026-12-14.pdf" (Ringprüfung vom 14. Dezember 2026, Wurzel: Dennis Christian Großer)

## Verfahren

Alle Zahlen wurden mit eigenem, neu geschriebenen Prüfprogramm unabhängig nachgerechnet. Nicht abgeschrieben, nicht aus der Quelle übernommen: jede Trefferliste, jede Zählung und jede Achse wurde aus den Regeln neu erzeugt und erst danach mit dem Original verglichen. Die wiederholte Quersumme Q(n) addiert die Ziffern so lange, bis eine einstellige Zahl übrig bleibt.

## Befund

| # | Behauptung der Quelle | Nachprüfung | Ergebnis |
|---|---|---|---|
| 1 | Der 24er-Ring (2 3 5 8 4 3 7 1 8 9 8 8 7 6 4 1 5 6 2 8 1 9 1 1) schließt sich: Q(Vorgänger + Vorvorheriger) = nächster Wert | alle 24 Plätze einzeln geprüft, einschließlich Übergang 24 → 1 → 2 | bestätigt, gilt an jedem Platz |
| 2 | Genau vier Paare (2/2, 3/6, 5/8, 9/9) haben bei Addition und Multiplikation dieselbe wiederholte Quersumme | alle 36 ungeordneten Paare aus 2 bis 9 geprüft; Gegenprobe mit (x−1)(y−1) ≡ 1 (mod 9) | bestätigt, genau diese vier |
| 3 | Die Dreh-Tabelle: 0° = 4 Treffer, 90° = 3, 120° = 4, 180° = 6, die fünfzehngradigen Versätze = 1, die restlichen = 0 | alle 24 Drehstellungen vollständig neu gezählt | bestätigt, alle 24 Werte identisch |
| 4 | Nur die Achsen 4/16 und 10/22 spiegeln lückenlos | alle 12 Durchmesser geprüft | bestätigt; beide Achsen liegen 90° auseinander und laufen in entgegengesetzter Phase (4/16 beginnt mit „+", 10/22 mit „=") |
| 5 | Schattenprobe der Doppelhelix: Treffer bei Schritt 1, 19, 25 und 43 | Kette (2,3) → (3,5) → … über 48 Schritte gerechnet, Bedingung Q(A+1) = Q(B−1) | bestätigt, genau diese vier Schritte |
| 6 | Schattenbewegung: 12.288 und 24.576 Linien, Quersummen 3 und 6, Winkelprodukt jeweils 360° | nachgerechnet (24 × 2⁹ und 24 × 2¹⁰) | bestätigt |

## Verlauf der Prüfung

Zwei vorläufige Fehlermeldungen des Prüfprogramms erwiesen sich als Fehler der Prüfung, nicht der Quelle: einmal ein vertauschter Platz beim Ringschluss, einmal die falsche Annahme, beide Spiegelachsen würden in derselben Phase laufen. Nach Korrektur beider Prüfstellen blieb keine Abweichung.

## Grenzen

Die Prüfung deckt die rechnerischen Aussagen der Ringprüfung ab. Nicht geprüft: die Luna-Berichte (benötigen die jeweiligen Gewichtsdateien) und die physikalischen Deutungen (Interpretationen, keine Rechenregeln).
