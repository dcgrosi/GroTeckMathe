"""Beziehungsnetzwerk: fachliche Anschlussprobe Mathematik <-> Chemie.
Nur synthetische Testdaten in einer temporaeren SQLite-Datei.
Originalspeicher und Originalmodule bleiben unveraendert.
Ausfuehren: python3 Beziehungsnetzwerk-Chemie-Anschlussprobe.py
"""
from pathlib import Path
import tempfile

from GroDenKiBeziehungsSuchkern import Suchkern


MATHEMATIK = "MATHEMATIK"
CHEMIE = "CHEMIE"
BEZIEHUNG = "REL-MAT-CHEM-STOICHIOMETRIE"

QUELLEN = (
    "Royal Society of Chemistry, Answering the Big Questions: "
    "https://www.rsc.org/getContentAsset/0896fa7e-877d-46a4-98e5-4a97719a2c96/"
    "f4c91d86-ac3e-4675-bdf3-f8325ded9710/Answering-the-Big-Questions-our-chemistry-curriculum-in-detail.pdf"
    " | OpenStax Chemistry 2e, 4.3 Reaction Stoichiometry: "
    "https://openstax.org/books/chemistry/pages/4-3-reaction-stoichiometry"
)


def main():
    with tempfile.TemporaryDirectory() as temp:
        speicher = Path(temp) / "chemie-anschlussprobe.sqlite"
        netz = Suchkern(speicher)

        def pruefe(name, bedingung):
            if not bedingung:
                raise AssertionError(name)
            print("PASS | " + name)

        # Vor dem Fachbezug besteht nur der gemeinsame Wurzelbezug.
        netz.punkt(MATHEMATIK, "Mathematik", "Quantitative Methoden und Modelle", "Testknoten; keine Aussage ueber Dennis' persoenliche Fachzuordnung", "bestätigt")
        netz.punkt(CHEMIE, "Chemie", "Stoffe, Reaktionen und ihre Eigenschaften", "Testknoten; keine Aussage ueber Dennis' persoenliche Fachzuordnung", "bestätigt")
        pruefe("Gemeinsame Wurzel ist noch kein fachlicher Zusammenhang",
               netz.weg(MATHEMATIK, CHEMIE, fachlich=True) == [])
        pruefe("Ein fachlicher Querbezug kann als Kandidat vorgeschlagen werden",
               netz.querkandidat(MATHEMATIK, CHEMIE))

        # Eng gefasster, extern belegter Zusammenhang: Mathematik wird in der
        # Chemie fuer quantitative Modelle, Stoffmengenverhaeltnisse und
        # Vorhersagen eingesetzt. Keine Behauptung, beide Disziplinen seien
        # identisch oder jede mathematische Aussage sei chemisch relevant.
        netz.beziehung(
            BEZIEHUNG,
            MATHEMATIK,
            CHEMIE,
            "Quantitative mathematische Methoden in der Chemie",
            "Chemie nutzt mathematische Modelle und quantitative Beziehungen",
            "Belegt ist der Einsatz von Mathematik in der Chemie, unter anderem "
            "bei Stoffmengenverhaeltnissen (Stoechiometrie), Auswertung von Daten "
            "und Vorhersagen. Die Verbindung ist fachlich gerichtet beschreibbar; "
            "der Suchkern behandelt den Weg technisch in beide Richtungen. "
            "Die fachliche Aussage bleibt auf diesen Umfang begrenzt.",
            QUELLEN,
            "bestätigt",
        )

        vorwaerts = netz.weg(MATHEMATIK, CHEMIE, fachlich=True, nur_bestaetigt=True)
        rueckwaerts = netz.weg(CHEMIE, MATHEMATIK, fachlich=True, nur_bestaetigt=True)
        pruefe("Fachlicher Weg Mathematik -> Beziehung -> Chemie",
               vorwaerts == [MATHEMATIK, BEZIEHUNG, CHEMIE])
        pruefe("Netz-Navigation in Gegenrichtung ist moeglich (keine Umkehrung der Sachbehauptung)",
               rueckwaerts == [CHEMIE, BEZIEHUNG, MATHEMATIK])
        pruefe("Beziehung besitzt Quelle und bestaetigten Status",
               netz.objekt(BEZIEHUNG)["quelle"] == QUELLEN
               and netz.objekt(BEZIEHUNG)["status"] == "bestätigt")
        pruefe("Beziehung ist ueber ihren Inhalt auffindbar",
               any(x["kennung"] == BEZIEHUNG for x in netz.suche("Stoechiometrie")))
        pruefe("Vorhandener Querbezug wird nicht doppelt vorgeschlagen",
               not netz.querkandidat(MATHEMATIK, CHEMIE))
        pruefe("Alle Objekte bleiben ueber die Wurzel erreichbar", netz.pruefe())

        netz.schliessen()
        print("ERGEBNIS | 8/8 Gegenproben bestanden")
        print("GRENZE | Nur dieser eng gefasste Fachbezug ist belegt; keine allgemeine Gleichsetzung von Mathematik und Chemie.")
        print("SCHUTZ | Ausschliesslich temporaere Testdaten; kein DenKi- oder Luna-Originalspeicher veraendert.")


if __name__ == "__main__":
    main()
