29.12.2026 | Haltepunkt Modulketten | Dennis C. Großer | GroTeck Hausmeisterservice · KiBi Spezial | GT-MAT-M07-L

# Was in der Kette erhalten bleibt

[Auftrag und Register](README.md) · [Schriftliche Herleitung](Modulketten.md) · [Lean-Quelltext](../GroModulkette.lean) · [Prüflog mit Dateiprüfsummen](Lean-Protokoll.txt) · [ORCID](https://orcid.org/0009-0001-0727-9505)

**Freigegebener Forschungsstand.** Die mathematischen Quelltexte und Modellproben wurden aus der internen Prüfung für diese Veröffentlichung ausgewählt. Die Betriebs- und Werkstattunterlagen bleiben intern; die hier enthaltenen Beweise sind separat nachrechenbar.

**Öffentliche Basis** [GroTeckMathe 30b9971](https://github.com/dcgrosi/GroTeckMathe/tree/30b9971eef2d4ff8727dc4229a00294b5119c954) mit [U01 und R-04](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroRaetselAbnahme.lean) und [Modulbauplan](https://github.com/dcgrosi/GroTeckMathe/blob/30b9971eef2d4ff8727dc4229a00294b5119c954/GroModulbauplan.lean). Die früher gezählten 398 öffentlichen Deklarationen bleiben eine getrennte Bestandszahl.

## 1 · Technischer Nachweis

Lean 4.37.1 hat den unveränderten Modulbauplan als Abhängigkeit, die beiden Theoreme von GroSinn und sieben Theoreme von GroModulkette lokal geprüft. In einem zweiten leeren Prüfverzeichnis mit neuen Build-Dateien wiederholt. Beide Läufe erfolgreich. Keine Platzhalter, keine Meldung von sorryAx. Die angezeigten Standardaxiome, darunter klassische Auswahl, stehen im Protokoll. Die Existenz einer Antwortfunktion liefert nicht automatisch ein effizientes Programm.

| Satz | Aussage und Voraussetzung |
|---|---|
| GroFuenfBedingungen | Der definierte Filter akzeptiert genau bei fünf wahren Bool-Werten. |
| GroMinimumMitSinn | Bei wenigstens einem zulässigen Listeneintrag existiert ein zulässiges Minimum für natürliche Kosten. Das Sinnkriterium ist vorgegeben. |
| AntwortKriterium | Die Frage lässt sich auf erreichbaren Zuständen genau dann auslesen, wenn gleiche Zustände gleiche Antworten bedingen. |
| GleichBleibtGleich | Bei deterministischen Übergängen bleiben zusammengefallene Zustände zusammen. |
| Kettensatz | Auslesbarkeit am Ende ist äquivalent zur Erhaltung an jeder vorherigen Stufe, einschließlich Stufe null und Endstufe. Beliebige endliche Länge und wechselnde Zustandstypen. |
| VerlustBleibt | Ein Paar mit gleichem Zustand und verschiedenen Antworten schließt spätere Auslesbarkeit aus, solange keine zusätzliche Quelle eintritt. |
| AlleFragen | Die Auslesbarkeit aller Bool-Fragen ist äquivalent zur Injektivität der jeweiligen Darstellung. |
| ZweiKnoten | Das gemeinsame Zustandspaar reicht genau dann, wenn Übereinstimmung in beiden Komponenten die gleiche Antwort erzwingt. |
| KopieReichtNicht | Eine allein aus dem ersten Zustand berechnete Kopie kann eine bereits fehlende Unterscheidung nicht zurückbringen. |

**Reichweite.** P beschreibt für jede Eingabe den gesamten beobachtbaren Zustand; die Schrittgleichung ist eine Annahme. Der schriftliche Beweis zu den lokalen Lesefunktionen, die minimale Zustandszahl und der Algorithmus zum Auffinden der ersten Verluststelle sind hier nicht als eigene Lean-Sätze geprüft. Verfügbarkeit, Aktualität und Berechtigungen eines realen Netzwerks sind weitere Voraussetzungen.

## 2 · Gegenprobe mit zwei Knoten

Knoten A kennt den Zugang, Knoten B die Auftragsfreigabe. Für die Frage „Darf der Auftrag beginnen?“ genügt im Beispiel das logische Und. Beides muss zum selben Auftrag und Stand gehören. B kann eine fehlende Angabe liefern. Eine Kopie des Zugangs allein kann die Freigabe nicht ersetzen.

[ZweiKnoten.py](ZweiKnoten.py) prüft alle 16 × 16 × 16 Kombinationen aus zwei binären Knotentabellen und einer binären Frage auf vier Eingaben. Vergleich der Paarbedingung mit allen 16 möglichen Antwortfunktionen.

~~~text
4096 {'Ein Knoten genügt': 1352, 'Auch zusammen unzureichend': 2216, 'Erst gemeinsam': 528}
~~~

Die früheren Skripte Kettenprobe.py, Pruefen.py und Satzprobe.py liefen erneut erfolgreich. Die 157.464 Kettenfälle und die 4.096 Zweiknotenfälle haben verschiedene Grundgesamtheiten. Die Anteile sind keine Prognosen für reale Aufträge.

## 3 · Reproduktion

In einem leeren lokalen Ordner die oben verlinkten Dateien GroModulbauplan.lean, GroSinn.lean und GroModulkette.lean zusammen ablegen. Mit Lean 4.37.1 unter Linux:

~~~sh
set -e
export LEAN_PATH=.
lean --version
lean -o GroModulbauplan.olean GroModulbauplan.lean
lean GroSinn.lean
lean GroModulkette.lean
~~~

Die Ausgaben von #print axioms und die Quellen mit dem [Protokoll](Lean-Protokoll.txt) vergleichen. [Lean-Dokumentation zur Validierung](https://lean-lang.org/doc/reference/latest/ValidatingProofs/).

## 4 · Erste wissenschaftliche Einordnung

Verglichen wurden Aussagen und Voraussetzungen, nicht bloß Satznamen. Suchbegriffe am 29.12.2026 waren unter anderem „Function.FactorsThrough“, „universal property quotient constant on equivalence classes“ und „coding for computing side information“.

| Bezug | Befund | Abgrenzung |
|---|---|---|
| [Mathlib, Function.FactorsThrough](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Logic/Function/Basic.html#Function.FactorsThrough) | Die Bedingung gleicher Antworten bei gleichen Darstellungen ist bereits als allgemeiner Begriff vorhanden. Mathlib behandelt auch Injektivität und Faktorisierung. | Unser Decoder braucht nur auf tatsächlich erreichbaren Zuständen definiert zu sein. Diese Formulierung ist kein Neuheitsnachweis. |
| [Mathlib, Setoid.kerLift](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Order/Setoid/Basic.html#Setoid.kerLift) | Das Zusammenfassen von Eingaben gleicher Ausgabe entspricht der bekannten Quotientenkonstruktion. | Die Modellierung der benötigten Antwortfamilie konkretisiert den Anwendungsfall. |
| [Orlitsky und Roche, Coding for computing, 2001](https://doi.org/10.1109/18.915643) | Verwandte Literatur zu Funktionsberechnung mit Zusatzinformation. | Thematischer Literaturhinweis. Hier werden weder optimale Übertragungsraten noch Verteilungsannahmen untersucht. |

**Bewertung.** Die Grundrelation ist bekannte Mathematik. Kette und Kopiengrenze ergeben sich aus Funktionseigenschaften. Ein neuer mathematischer Satz wird nicht beansprucht. Als eigener Untersuchungsgegenstand bleibt die konkrete GroTeck-Prüfpraxis mit Originalbeleg, Frage je Übergang und ausgegebenem Verlustpaar. Für deren Bewertung wären ein Vergleich mit bestehender Datenflussprüfung, festgelegte Testdaten und unabhängige Wiederholung erforderlich. Der Literaturabgleich ist vorläufig und keine externe Begutachtung.

Forschungsimpuls und Anwendungsbezug Dennis C. Großer. Formulierung, Lean-Code und Prüfungen mit ChatGPT. Öffentliche Forschungsfassung nach ausdrücklicher Freigabe am 29.12.2026.

GT-MAT-M07-L | GroTeck Hausmeisterservice · KiBi Spezial | Dennis C. Großer | Lean lokal bestätigt, Neuheit offen | 29.12.2026
