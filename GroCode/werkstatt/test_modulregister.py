"""Gegenproben zum Modulregister. Alle Änderungen nur in temporären Kopien.
Aufruf ab Hauptordner: python3 -B GroCode/werkstatt/test_modulregister.py
"""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile
import unittest

import modulregister as mr

WURZEL = Path(__file__).resolve().parents[2]


class ModulregisterProbe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.basis = tempfile.TemporaryDirectory()
        cls.vorlage = Path(cls.basis.name) / "repo"
        for f in mr.dateien(WURZEL):
            if (f.endswith(".lean") or f == "README.md" or
                    f.startswith(("Projekte/", "GroCode/")) and f.endswith(".md") or
                    f in (mr.REGISTER, mr.WORKFLOW, mr.ANLEITUNG)):
                ziel = cls.vorlage / f
                ziel.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(WURZEL / f, ziel)
        # Auf Quellen und Rückwege der Registereinträge abgestellte Ergänzung.
        for m in mr.laden(WURZEL)["Module"]:
            for q in [m["Rueckweg"]] + m.get("Quellen", []):
                if not q.startswith(("http://", "https://")):
                    quelle, ziel = WURZEL / q, cls.vorlage / q
                    if quelle.is_file() and not ziel.exists():
                        ziel.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(quelle, ziel)
        # Bestehende README-Verweise koennen auf andere Dateien und Ordner zeigen.
        import re, posixpath
        from urllib.parse import unquote, urlsplit
        for p in list(cls.vorlage.rglob("*.md")):
            rel = p.relative_to(cls.vorlage).as_posix()
            for link in re.findall(r"\]\((<[^>]+>|[^\s)]+)\)", p.read_text(encoding="utf-8")):
                u = urlsplit(link.strip("<>"))
                if u.scheme or u.netloc or not u.path:
                    continue
                ziel = posixpath.normpath(posixpath.join(posixpath.dirname(rel), unquote(u.path)))
                quelle = WURZEL / ziel
                kopie = cls.vorlage / ziel
                if ziel == ".." or ziel.startswith("../"):
                    continue
                if quelle.is_dir():
                    kopie.mkdir(parents=True, exist_ok=True)
                elif quelle.is_file() and not kopie.exists():
                    kopie.parent.mkdir(parents=True, exist_ok=True)
                    kopie.write_bytes(b"")

    @classmethod
    def tearDownClass(cls):
        cls.basis.cleanup()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.r = Path(self.tmp.name) / "repo"
        shutil.copytree(self.vorlage, self.r)
        self.d = mr.laden(self.r)

    def tearDown(self):
        self.tmp.cleanup()

    def m(self, k):
        return next(m for m in self.d["Module"] if m["Kennung"] == k)

    def bericht(self):
        return mr.pruefen(self.r, self.d)

    def fehler(self, code, teil=""):
        b = self.bericht()
        self.assertTrue(any(f.startswith(code + ":") and teil in f for f in b["Fehler"]),
                        b["Fehler"])

    def ersetzen(self, f, alt, neu):
        p = self.r / f
        t = p.read_text(encoding="utf-8")
        self.assertIn(alt, t)
        p.write_text(t.replace(alt, neu, 1), encoding="utf-8")

    def test_01_aktueller_bestand(self):
        self.assertEqual(self.bericht()["Fehler"], [])

    def test_02_drei_neue_module(self):
        paar = ["GroMengenerhaltung", "GroUniversalSelbstpruefung"]
        self.assertEqual(set(self.m("GroMillM02Auswahl")["Voraussetzungen"]), set(paar))
        self.assertEqual(set(self.m("GroMillDreiModelle")["Voraussetzungen"]), set(paar))
        self.assertEqual(self.m("GroMillVierGrenzen")["Voraussetzungen"], ["GroMengenerhaltung"])
        self.assertEqual(self.m("GroUniversalSelbstpruefung")["Voraussetzungen"], ["GroModulbauplan"])

    def test_03_neue_datei_nicht_registriert(self):
        (self.r / "GroNeu.lean").write_text("-- neu\n", encoding="utf-8")
        self.fehler("NICHT REGISTRIERT", "GroNeu.lean")

    def test_04_registrierte_datei_fehlt(self):
        (self.r / "GroMillVierGrenzen.lean").unlink()
        self.fehler("FEHLT", "GroMillVierGrenzen")

    def test_05_doppelte_kennung(self):
        self.d["Module"].append(dict(self.m("GroMillM02Auswahl")))
        self.fehler("DOPPELT", "GroMillM02Auswahl")

    def test_06_pflichtfeld(self):
        self.m("GroMillM02Auswahl")["Freigabe"] = ""
        self.fehler("PFLICHTFELD", "Freigabe")

    def test_07_import_weicht_ab(self):
        self.m("GroMillVierGrenzen")["Voraussetzungen"] = []
        self.fehler("IMPORT", "GroMillVierGrenzen")

    def test_08_unbekannte_voraussetzung(self):
        self.m("GroMillVierGrenzen")["Voraussetzungen"].append("GibtEsNicht")
        self.fehler("ANSCHLUSS", "GibtEsNicht")

    def test_09_kommentare_und_mehrzeilige_importe(self):
        t = '/- import Falsch /- import AuchFalsch -/ -/\n-- import Nein\npublic import Eins\nimport Zwei Drei -- Hinweis\ndef s := "\\nimport Vier"\n'
        self.assertEqual(mr.importe(t), ["Eins", "Zwei", "Drei"])

    def test_10_basisdatei_fehlt_im_workflow(self):
        p = self.r / mr.WORKFLOW
        t = p.read_text(encoding="utf-8")
        t = t.replace(" GroUniversalSelbstpruefung.lean)", ")")
        t = t.replace("|GroUniversalSelbstpruefung.lean)", ")")
        p.write_text(t, encoding="utf-8")
        self.fehler("BAUORDNUNG", "GroUniversalSelbstpruefung.lean fehlt")

    def test_11_bauordnung(self):
        b = self.bericht()["Bauordnung"]
        self.assertLess(b.index("GroModulbauplan.lean"), b.index("GroUniversalSelbstpruefung.lean"))
        self.ersetzen(mr.WORKFLOW, "GroModulbauplan.lean ", "")
        self.ersetzen(mr.WORKFLOW, "GroUniversalSelbstpruefung.lean)",
                      "GroUniversalSelbstpruefung.lean GroModulbauplan.lean)")
        self.fehler("BAUORDNUNG", "steht vor seiner Voraussetzung")

    def test_12_listen_unterschiedlich(self):
        self.ersetzen(mr.ANLEITUNG, "|GroUniversalSelbstpruefung.lean)", ")")
        self.fehler("BAUORDNUNG", mr.ANLEITUNG)

    def test_13_kreisimport(self):
        p = self.r / "GroModulbauplan.lean"
        p.write_text("import GroUniversalSelbstpruefung\n" + p.read_text(encoding="utf-8"),
                     encoding="utf-8")
        self.m("GroModulbauplan")["Voraussetzungen"] = ["GroUniversalSelbstpruefung"]
        self.fehler("KREIS")

    def test_14_projektzahl(self):
        n = sum(1 for m in self.d["Module"] if m["Art"] == "Lean")
        self.ersetzen("Projekte/README.md", f"| **Gesamt** | **{n}** |", f"| **Gesamt** | **{n + 1}** |")
        self.fehler("PROJEKT", "Gesamt")

    def test_15_projektverweis_bei_gleicher_zahl(self):
        self.m("GroMillVierGrenzen")["Projekt"] = "04-Zahlentheorie"
        self.m("GroCollatz")["Projekt"] = "05-Millennium"
        self.fehler("PROJEKT", "Verweise weichen")

    def test_16_rueckweg_ausserhalb(self):
        self.m("GroMillM02Auswahl")["Rueckweg"] = "../ausserhalb.md"
        self.fehler("PFAD", "GroMillM02Auswahl")

    def test_17_private_links_nur_hinweis(self):
        p = self.r / "Projekte/README.md"
        with p.open("a", encoding="utf-8") as f:
            f.write("\n[Privat](https://drive.google.com/file/d/TEST-NUR-PLATZHALTER/view)\n")
            f.write("[Ähnlicher Name](https://github.com/example/ModuleOeffentlich)\n")
        b = self.bericht()
        self.assertEqual(b["Fehler"], [])
        treffer = [h for h in b["Hinweise"] if "Projekte/README.md" in h]
        self.assertEqual(len(treffer), 1, treffer)

    def test_18_kaputter_readme_link(self):
        with (self.r / "Projekte/README.md").open("a", encoding="utf-8") as f:
            f.write("\n[Fehlt](gibt-es-nicht.md)\n")
        self.fehler("LINK", "gibt-es-nicht.md")

    def test_19_git_erfassung(self):
        subprocess.run(["git", "init", "-q", str(self.r)], check=True)
        self.fehler("GIT", "GroMillM02Auswahl.lean")
        subprocess.run(["git", "-C", str(self.r), "add", "-A"], check=True)
        self.assertEqual(self.bericht()["Fehler"], [])

    def test_20_doppeltes_json_feld(self):
        p = self.r / mr.REGISTER
        p.write_text('{"Module": [], "Module": []}', encoding="utf-8")
        with self.assertRaises(ValueError):
            mr.laden(self.r)

    def test_21_andere_modulart(self):
        (self.r / "GroCode/ProbeNeu.gro").write_text("", encoding="utf-8")
        m = dict(self.m("GroMengenerhaltung"))
        m.update({"Kennung": "ProbeNeu", "Art": "GroCode", "Datei": "GroCode/ProbeNeu.gro",
                  "Voraussetzungen": [], "Quellen": []})
        self.d["Module"].append(m)
        self.assertEqual(self.bericht()["Fehler"], [])
        m["Art"] = "Python"
        self.fehler("ART", "ProbeNeu")


if __name__ == "__main__":
    unittest.main(verbosity=2)
