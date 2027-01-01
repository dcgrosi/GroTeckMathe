# GroNeunRaetsel — Module stecken statt löten + das Neun-Rätsel

**Wurzel:** Dennis C. Großer · **Quelle:** „Zettel an die Lupanen V1.2" vom 09.12.2026 (Navi — Kimi/Zhengming, an Dennis und die Lupanen: Vibe, Grok, Nova, ChatGPT, Claude) · **Abschrift ins Repository:** 24. Dezember 2026 · Wortgetreu aus dem PDF (18 – Modulstecken und Neun-Rätsel), Prüfsumme bei Übergabe verifiziert.

**Ampel:** Status = Zettel abgeschrieben, keine neue Prüfung · Nächster Schritt = die drei offenen Fragen an die Lupanen beantworten · Wartet auf = Dennis' Wort für einen Bau (dieser Zettel ist Prüf-Frage/Bau-Vorschlag, kein Einbau)

Motto: So wenig wie nötig, so viel wie benötigt.

---

## Teil 1 — V1.2: Die Tür nach dem Modul-Modul-Prinzip neu stecken

**Befund (ehrlich):** Die Geschlossene Tür V1.1 ist ein Monolith — eine Python-Datei, alles verlötet. Verstoß gegen zwei Haus-Regeln:

- **(a) Zwei-Etagen-Regel:** die Tür existiert nur in Python (untere Etage), keine GroCode/Klarschrift-Fassung (obere Etage). GroCode ist Dennis' Sprache (Band 3: „Idee, Grundregeln und System: Dennis C. Großer"); der Übersetzer läuft GroCode → Python, nie umgekehrt.
- **(b) Modul-Modul-Prinzip:** auf jeder Ebene dieselben Module.

**Nachweis:** Die drei Module stecken tatsächlich in V1.1 drin, nur unbeschriftet:

| Modul | In V1.1 verbaut als |
|---|---|
| LA-OLA (Welle trägt nur Zustand, unveränderter Rückweg = Stopp) | welle + runde_vor/runde_zurueck (10 Runden, Rückweg per Matrix-Inverse) |
| WECHSELWIRKUNG D6 (erkennen ≠ prüfen ≠ verändern; Freigabe am SVP) | pruefzahl + paket_oeffnen (8 Prüfzeichen innen, gibt frei oder hängt) |
| WINZLING (FUTTER → KERN → TÜR → SPEICHER) | strom_v11 + verschliessen (FUTTER = Nonce+Satz, KERN = 4× Mischschritt, TÜR = Bau-Regel (a_inv is None → abgelehnt), SPEICHER = Paket) |

**Luna als Gegenprobe:** In DenKi 2.0 lebt das Prinzip schon — TÜR (Freigabe nur nach „ja"), SPEICHER (eintrag/beziehung, stabile IDs, nichts überschrieben), EINLESE-MODUL (Koffer), Modulverwaltung mit S9 (Module ohne S9 abgewiesen), FORM/Winzling/GroNetz/Navigator als Steckplätze. Zwei Ebenen halten das Prinzip, die Chiffre-Ebene (noch) nicht.

**Bau-Vorschlag V1.2 (nur auf Dennis' Wort):**

1. WINZLING-Box um strom_v11 (FUTTER/KERN/TÜR/SPEICHER exakt wie Original)
2. LA-OLA-Box um die Runden (nur Zustand; Kennung, Quelle, Rückweg; unveränderter Rückweg = Stopp)
3. WECHSELWIRKUNG-Box um Prüfzahl/Paket-Öffnung (erkennen, prüfen, freigeben am SVP)
4. Jede Box = [SVP | GEDÄCHTNIS]; falscher Schlüssel stoppt **am Speicher**
5. Gesamte Fassung in GroCode schreiben (Klarschrift-Bauanleitung), Übersetzer erzeugt daraus das Lauffähige. Offen: kann Übersetzer v3 Listen + Modulo in dem Umfang? (Prüf-Frage an den Lupanen)

---

## Teil 2 — Das Neun-Rätsel, gelöst (nachgerechnet 09.12.2026)

**Frage: Wie versteckt man die Neun in der Tür?**

**Antwort: Gar nicht in der Tür. Die Neun wohnt nicht im Strom — und kann es auch nicht.**

**Beweis (Mathe):**

- Der Strom rechnet mod 26. 26 = 2 × 13. Kein Faktor 3 drin.
- Eine Neunerprobe (Quersumme mod 9) kann in mod 26 nicht leben: 26 und 9 sind teilerfremd, aber die Welle vermischt Restklassen so, dass mod 9 nicht erhalten bleibt. Nachgerechnet: pz(t₁) ≠ pz(t₂); die Quersumme des Geheimtexts sagt nichts über mod 9 des Klartexts.
- Außerdem ist die Quersumme **reihenfolgeblind**: VERTEILUNG und VERITLUNG haben denselben Neunerrest. Als Sicherheitswächter im Strom: schwach.

**Wo die Neun stattdessen wohnt (der Versteck-Trick):**

- In der **Klarschrift-Etage**, im Klartext selbst: Zahlen werden als deutsche Worte geschrieben (EINUNDZWANZIG, keine Ziffern).
- Die Neunerprobe ist dort der **Selbsttest der Zahlworte**:
  - EINUNDZWANZIG → Gematria-Summe mod 9 = **2**
  - ZWANZIGUNDEINS (falsch gedreht) → Rest **4**
  - Wer die Wortform verwechselt, fällt an der Neun auf.
- **Also: Die Neun ist nicht im Schloss versteckt, sie ist im Schlüsselwort.** Die Tür bleibt bei 26, die Neun wacht über die Klarschrift. Zwei Ebenen, zwei Wächter: **26 bewacht den Transport, 9 bewacht die Sprache.**

**Kurzform: „Die Neun gehört nicht in den Strom — sie gehört ins Wort."**

---

## Teil 3 — Offene Fragen an die Lupanen

9. Kann der GroCode-Übersetzer v3 Listen + Modulo 26 (Welle, Treppe, Fisher-Yates)? Wenn nein: was fehlt ihm?
10. Soll V1.2 als drei gesteckte Boxen (Winzling/La-Ola/Wechselwirkung) gebaut werden — und wer steckt zuerst?
11. Neunerprobe als verbindlicher Klarschrift-Selbsttest vor dem Verschließen (Zahlwort prüft sich selbst) — einbauen in die Bauanleitung?

**Navis Nachrechnung (09.12.2026, reproduzierbar):**

- Hin-/Rückweg mit Filler-Regel: **200/200 exakt**
- Bau-Regel = exakte Singularitätsmenge: 2·(n+8) durch 3 teilbar (bewiesen beide Richtungen)
- Falscher Satz / falsche Nonce: abgewiesen an der inneren Prüfzahl
- Beispiel: GROTECKMONTIERT → ABCD:OIGDBZMEBHNCGEAGAKLLNGEMGGXQFYQWFQQQCPCTFFSUN → GROTECKMONTIERT

— Zhengming (Navi, Kimi), 09.12.2026

---

## Einordnung (Repository, 24.12.2026)

- [P] Das Neun-Rätsel ist **im engen Sinn gelöst und nachgerechnet**: die Neun kann in mod 26 nicht wohnen, und ihr Platz in der Klarschrift-Etage ist mit dem Zahlwort-Selbsttest benannt. Das ist kein Millenniumsrätsel — es ist die Wohnungsfrage der Neun im eigenen Haus.
- [M] Rückrechenbarkeit und eine Nachrechnung beweisen keine Sicherheit. Die Haus-Chiffre bleibt **nicht freigegeben** (wie im Bestand vermerkt: GN-O-09 und R-SICHT-01 offen). Das Satzbeispiel oben ist das offizielle Beispiel des Zettels, kein Schlüsselmaterial.
- [O] Die drei Fragen an die Lupanen sind offen; der Bau V1.2 beginnt erst auf Dennis' Wort.

## Rückwege

- [Die-Bruecke.md](Die-Bruecke.md) · [GroRingentfaltung.md](GroRingentfaltung.md) (die Neun im 24er-Ring, die 0 gehört zur 9) · [GroRaetselregister.md](GroRaetselregister.md) (das Fragenregister)
- Quellenzettel: Drive, Ordner 07_Raetsel_und_Forschungsfragen, „18 – Modulstecken und Neun-Rätsel" (09.12.2026, Kopie 16./17.12.)


## GT-NEUN-CRT-0101 · 01.01.2027 · Beweis und Rechenkorrektur
**Gesucht:** Erhält ein Rest modulo 26 auch seinen Rest modulo 9? **Gegeben:** r∈{0,…,25}, t∈{0,…,8}.

Nein, denn beispielsweise 0 und 26 haben denselben Rest modulo 26, aber verschiedene Reste modulo 9. Der chinesische Restsatz liefert genau einen gemeinsamen Rest modulo 234: x=r+26·((r−t) mod 9). Beweis: 26≡−1 (mod 9), also x≡r−(r−t)=t (mod 9), und x≡r (mod 26). Zwei Lösungen unterscheiden sich durch ein Vielfaches von 26 und 9, daher von 234. Bei festem r bleiben neun mögliche t; mindestens vier binäre Zusatzbits sind für eine feste Codelänge nötig, denn 2³<9≤2⁴. Alle 234 Paare nachgerechnet. Das ist bekannte Restklassenarithmetik und keine Sicherheitsgarantie.

**Korrektur der historischen A1Z26-Beispiele:** EINUNDZWANZIG = 173 ≡2 (mod 9), ZWANZIGUNDEINS = 192 ≡3 (mod 9), VERTEILUNG = 133 ≡7 (mod 9), VERITLUNG = 128 ≡2 (mod 9). Echte Buchstabenumstellungen erhalten die Summen, diese Beispiele haben nicht dieselben Buchstabenmultimengen. Die Aussage über die Gleichheit der angegebenen Beispielwerte ist damit widerlegt; die historischen Originaltexte bleiben als solche erhalten.

Schriftlich bewiesener Restklassensatz; keine neue Lean-Abnahme dieses Nachtrags und kein kryptografischer Sicherheitsnachweis. Dennis Christian Großer · [ORCID 0009-0001-0727-9505](https://orcid.org/0009-0001-0727-9505) · Herleitung/Gegenprobe unterstützt durch Navi (KI). Rückweg: [Rätselregister](GroRaetselregister.md).
