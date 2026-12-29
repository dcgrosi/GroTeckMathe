"""Gegenprobe fuer die einfache Textsuche im BeziehungsSuchkern.
Nur synthetische Eintraege in einer temporaeren SQLite-Datei.
Start im Ordner GroCode/werkstatt:
    python3 Suchkern-Pruefung.py
"""
from pathlib import Path
import tempfile
from GroDenKiBeziehungsSuchkern import Suchkern


def check(name, bedingung):
    if not bedingung:
        raise AssertionError(name)
    print("PASS | " + name)


def main():
    with tempfile.TemporaryDirectory() as ordner:
        kern = Suchkern(Path(ordner) / "suchprobe.sqlite")
        quelle = "Synthetische Suchprobe"
        kern.punkt("A1", "Müller-Modul", "Werkstatt für Bedingungen", quelle, "bestätigt")
        kern.punkt("B2", "Konditionalsatz", "Wenn und falls; Bedingung bleibt erhalten",
                   quelle, "offen")
        kern.punkt("C3", "Archivnotiz", "Konditionalsatz", quelle, "abgehakt")
        kern.punkt("D4", "Bezug", "Bezug im Text", quelle, "bestätigt")

        check("Leere Anfrage bleibt leer", kern.suche("") == [])
        check("Gross-/Kleinschreibung wird normalisiert",
              any(x["kennung"] == "A1" for x in kern.suche("MÜLLER")))
        check("Umlaut und ae-Schreibweise werden normalisiert",
              any(x["kennung"] == "A1" for x in kern.suche("Mueller")))
        check("Teilwort im Namen findet Eintrag",
              any(x["kennung"] == "B2" for x in kern.suche("Kondition")))
        texttreffer = kern.suche("Bedingung")
        check("Beschreibung liefert einen Texttreffer",
              any(x["treffer"] == "Sinn (Texttreffer)" for x in texttreffer))
        check("Abgehakte Eintraege werden ausgeschlossen",
              not any(x["kennung"] == "C3" for x in kern.suche("Konditionalsatz")))
        check("Nicht vorhandener Synonymbegriff bleibt leer",
              kern.suche("Voraussetzung") == [])
        bezug = next(x for x in kern.suche("Bezug") if x["kennung"] == "D4")
        check("Namensfund hat Vorrang vor Textfund", bezug["treffer"] == "Name")

        kern.schliessen()
    print("8/8 Suchkern-Gegenproben bestanden.")


if __name__ == "__main__":
    main()

# CI-Trigger: Luna-v4-Modulkern wird im selben Lauf separat gegengeprüft.
