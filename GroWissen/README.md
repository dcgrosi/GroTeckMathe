GroTeck Hausmeisterservice · GroWissen · 29.12.2026 · Register und Gegenprobe

# Wie erkennt man eine Lücke trotz richtiger Anzahl?

Der am **01.09.2026** gegründete [GroTeck Hausmeisterservice](https://groteck.de/) ist betrieblicher Ursprung und Auftraggeber der eigenen GroTeck-Projekte. Aus dem Bedarf an einer passenden Bürosoftware entstand der Entwicklungsauftrag an KiBi Spezial. GroWissen dokumentiert die daraus entstandenen Forschungsfragen.

[GroTeck Hausmeisterservice](https://groteck.de/) · [Festpreise](https://groteck.de/#preise) · [Leistungspakete](https://groteck.de/#objektbetreuung)

[Prüfung 05 · Welche Leistungen sind von einem Fehler betroffen?](Fehlerumfang.md)

[Prüfung 04 · Zwei Auswahlmodule im Hausmeisterservice](Modulprobe.md)

[Prüfung 03 · Sieben Fehlerfälle und zwei zulässige Umordnungen](Selbstpruefung.md) · Für die vollständige Prüfung inklusive Zeilenzuordnung `python3 Selbstpruefung.py` ausführen.

[Alle Fachpaare](Fachpaare.csv) · [Prüfprogramm](pruefen.py) · [Wissenschaftskreuznetz](../Wissenschaftsraetsel.md) · [Forschungsregister](../Forschungsregister.md)

**351 Zeilen können ein unvollständiges Register verdecken.** Im Versuch ersetzen wir Informatik und Physik durch eine zweite Kopie von Informatik und Mathematik. Wer nur zählt, meldet weiter 351. Der Vergleich mit allen möglichen Paaren findet die Lücke.

| Prüfung | Zeilen | Verschiedene Paare | Fehlende Paare |
|---|---:|---:|---|
| Übertragenes Register | 351 | 351 | keine |
| Veränderte Kopie | 351 | 350 | Informatik und Physik |

## Selbst prüfen

Beide Dateien in denselben Ordner legen und dort `python3 pruefen.py` ausführen. Die Gegenprobe verändert nur eine Kopie im Arbeitsspeicher. Sie greift die Frage aus Zeile 19 auf, was ein erfolgreicher Softwaretest tatsächlich zeigt.

27 Fachkennungen ergeben 27 × 26 ÷ 2 = 351 ungeordnete Paare. Das Programm bildet die Sollmenge aus den vorgefundenen Kennungen. Es prüft die Abdeckung innerhalb dieser Auswahl. Ob die Auswahl der Fächer sinnvoll ist oder zwei Fächer einen gemeinsamen Wirkmechanismus haben, bleibt offen.

## Herkunft und Grenzen

Grundlage ist der GroWissen-Buchnachtrag vom 09.12.2026. Die Spalte Zeile verweist auf das ursprüngliche Paarregister. Das Suchfeld enthält 26 verschiedene Formulierungen. 31 Paare sind ausdrücklich als offene Querfragen erfasst. Auch die übrigen Suchbezüge sind keine bestätigten Wirkungen.

Projekt und Fragestellung von [Dennis C. Großer](https://orcid.org/0009-0001-0727-9505) · Übertragung und Gegenprobe mit ChatGPT.

Register und Gegenprobe · 29.12.2026 · GroWissen · GroTeck Hausmeisterservice


## Fachbezogener Einstieg

[Alle 27 historischen Wissenschaften mit ihren 351 Paarbezügen](Fachregister.md) · [34 mathematische Teilgebiete](../Millennium/Fachgebiete-34.md). 31 ausdrücklich offene Querfragen; keine fachliche Gesamtbestätigung.


## Rätsel in einer gemeinsamen Grundsprache

[Grundsprache und Lösungswege](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroTeckRaetsel/Grundsprache-und-Loesungswege.md) · [351 Fachpaarfragen](https://github.com/dcgrosi/GroTeckMathe/blob/main/GroWissen/Raetsel-Grundsprache.csv). Gesucht, gegeben, Bezug, Prüfung, Ergebnis und Rückweg. 19 vorhandene Arbeitskennungen und acht weitere Prüfdokumente übersetzt. Begrenzte Antworten und geprüfte Sätze sind mit ihren Originalen verknüpft; offene Fragen bleiben offen. Keine vollständige Einzelinventur der historischen Kataloge und kein neuer Millennium-Beweis.
