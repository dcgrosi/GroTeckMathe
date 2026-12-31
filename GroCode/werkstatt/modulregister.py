"""GroTeck Modulwerkstatt: lesendes Register fuer Repo-Module.
Nur Python-Standardbibliothek. Kein Netz, keine Ausfuehrung von Modulen,
keine automatische Freigabe. Der bisherige Testkern werkstatt.py bleibt erhalten.
Aufruf ab Hauptordner: python3 -B GroCode/werkstatt/modulregister.py
"""
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit
import argparse
import json
import os
import posixpath
import re
import subprocess

WURZEL = Path(__file__).resolve().parents[2]
REGISTER = "GroCode/werkstatt/Modulregister.json"
WORKFLOW = ".github/workflows/lean-gegenpruefung.yml"
ANLEITUNG = "Nachpruefen.md"
TEXTFELDER = ("Kennung", "Art", "Datei", "Projekt", "Herkunft", "Zweck",
              "Ergebnis", "Freigabe", "Rueckweg")
ARTEN = {"Lean": (".lean",), "Python": (".py",), "GroCode": (".gro",),
         "JavaScript": (".js", ".mjs", ".cjs")}
LEAN_KERN = {"Lean", "Std", "Init"}
PRIVAT = re.compile(
    r"https?://(?:(?:www\.)?github\.com/dcgrosi/Module(?![\w.-])"
    r"|raw\.githubusercontent\.com/dcgrosi/Module(?![\w.-])"
    r"|gitlab\.com/groteck-group(?![\w.-])"
    r"|(?:docs|drive)\.google\.com(?=[:/\s]|$)"
    r"|(?:app\.notion\.com|(?:www\.)?notion\.so)(?=[:/\s]|$))"
    r"[^\s)>\]\"'<>]*", re.I)
UEBERSPRINGEN = {".git", ".lake", "__pycache__", "node_modules"}


def ohne_doppel(paare):
    daten = {}
    for k, v in paare:
        if k in daten:
            raise ValueError("Doppeltes Feld: " + k)
        daten[k] = v
    return daten


def laden(wurzel):
    return json.loads((Path(wurzel) / REGISTER).read_text(encoding="utf-8"),
                      object_pairs_hook=ohne_doppel)


def dateien(wurzel):
    wurzel = Path(wurzel)
    gefunden = []
    for ordner, unter, namen in os.walk(wurzel):
        unter[:] = sorted(d for d in unter if d not in UEBERSPRINGEN)
        for n in sorted(namen):
            gefunden.append((Path(ordner) / n).relative_to(wurzel).as_posix())
    return sorted(gefunden)


def lokaler_pfad(wurzel, pfad):
    if not isinstance(pfad, str) or not pfad or "\\" in pfad:
        return None
    p = PurePosixPath(pfad)
    if p.is_absolute() or ".." in p.parts or p.as_posix() != pfad:
        return None
    ziel = Path(wurzel) / pfad
    try:
        ziel.resolve().relative_to(Path(wurzel).resolve())
    except ValueError:
        return None
    return ziel


def lean_code(text):
    """Kommentare (auch verschachtelt) und Zeichenketten entfernen."""
    aus = []
    i = tiefe = 0
    while i < len(text):
        teil = text[i:i + 2]
        if teil == "/-":
            tiefe += 1
            i += 2
        elif tiefe and teil == "-/":
            tiefe -= 1
            i += 2
            if not tiefe:
                aus.append(" ")
        elif tiefe:
            if text[i] == "\n":
                aus.append("\n")
            i += 1
        elif teil == "--":
            ende = text.find("\n", i)
            i = len(text) if ende < 0 else ende
        elif text[i] == '"':
            aus.append('""')
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == '"':
                    i += 1
                    break
                if text[i] == "\n":
                    aus.append("\n")
                i += 1
        else:
            aus.append(text[i])
            i += 1
    return "".join(aus)


def importe(text):
    ergebnis = []
    muster = re.compile(
        r"^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([^\n]+)", re.M)
    for m in muster.finditer(lean_code(text)):
        ergebnis.extend(m.group(1).split())
    return ergebnis


def lean_name(pfad):
    return pfad[:-5].replace("/", ".")


def baulisten(text):
    """Beide handgefuehrten Listen lesen: Basisbau und Ueberspringen."""
    basis, ueberspringen = [], []
    m = re.search(r"\bbasis_module=\(([^)]*)\)", text)
    if m:
        basis = m.group(1).split()
    for m in re.finditer(r"^[ \t]*([^\s#()]+(?:\|[^\s#()]+)*)\)[ \t]*(?:\r?\n[ \t]*)?continue\b", text, re.M):
        if m.group(1).endswith(".lean"):
            ueberspringen = m.group(1).split("|")
            break
    return basis, ueberspringen


def pruefen(wurzel, daten=None):
    wurzel = Path(wurzel).resolve()
    fehler, hinweise = [], []

    def melde(code, text):
        fehler.append(code + ": " + text)

    if daten is None:
        daten = laden(wurzel)
    if not isinstance(daten, dict) or not isinstance(daten.get("Module"), list):
        return {"Fehler": ["REGISTER: Modulregister braucht eine Liste Module."],
                "Hinweise": [], "Bauordnung": [], "Module": 0}

    alle = dateien(wurzel)
    lean = {f for f in alle if f.endswith(".lean")}
    module, nach_datei = {}, {}

    for nr, m in enumerate(daten["Module"], 1):
        if not isinstance(m, dict):
            melde("REGISTER", f"Eintrag {nr} ist kein Modulzettel.")
            continue
        k = m.get("Kennung", f"Eintrag {nr}")
        fehlend = [f for f in TEXTFELDER
                   if not isinstance(m.get(f), str) or not m[f].strip()]
        vor = m.get("Voraussetzungen")
        if not isinstance(vor, list) or any(not isinstance(v, str) for v in vor):
            fehlend.append("Voraussetzungen")
        if fehlend:
            melde("PFLICHTFELD", f"{k}: fehlt oder ungueltig: " + ", ".join(fehlend))
            continue
        if k in module:
            melde("DOPPELT", f"Kennung {k}")
            continue
        if m["Datei"] in nach_datei:
            melde("DOPPELT", f"Datei {m['Datei']}")
            continue
        module[k] = m
        nach_datei[m["Datei"]] = m

    def pruefe_link(ziel, k):
        if re.match(r"https?://", ziel):
            if PRIVAT.match(ziel):
                hinweise.append(f"PRIVATLINK: {k} enthält einen internen Verweis")
            return
        pfad = unquote(urlsplit(ziel).path)
        lokal = lokaler_pfad(wurzel, pfad)
        if lokal is None or not lokal.exists():
            melde("PFAD", f"{k}: {ziel} fehlt oder liegt ausserhalb des Repos.")

    for k, m in module.items():
        f = m["Datei"]
        lokal = lokaler_pfad(wurzel, f)
        if lokal is None or not lokal.is_file():
            melde("FEHLT", f"{k}: registrierte Datei {f} fehlt oder ist ungueltig.")
        art = m["Art"]
        if art not in ARTEN or not f.endswith(ARTEN[art]):
            melde("ART", f"{k}: Art {art} passt nicht zu {f}.")
        pruefe_link(m["Rueckweg"], k)
        quellen = m.get("Quellen", [])
        if not isinstance(quellen, list) or any(not isinstance(q, str) for q in quellen):
            melde("QUELLE", f"{k}: Quellen muss eine Liste von Verweisen sein.")
        else:
            for q in quellen:
                pruefe_link(q, k)
        for feld in ("Herkunft", "Zweck", "Ergebnis", "Freigabe"):
            for treffer in PRIVAT.findall(m[feld]):
                hinweise.append(f"PRIVATLINK: {k} ({feld}) enthält einen internen Verweis")
        vor = m["Voraussetzungen"]
        if len(vor) != len(set(vor)):
            melde("DOPPELT", f"{k}: Voraussetzung mehrfach eingetragen.")
        for v in vor:
            if v not in module:
                melde("ANSCHLUSS", f"{k}: Voraussetzung {v} ist nicht registriert.")

    for f in sorted(lean - set(nach_datei)):
        melde("NICHT REGISTRIERT", f)

    # Die GitHub-Pruefung sieht nur von Git erfasste Dateien.
    if (wurzel / ".git").exists():
        try:
            out = subprocess.check_output(
                ["git", "-C", str(wurzel), "ls-files", "-z"], stderr=subprocess.DEVNULL)
            erfasst = set(out.decode("utf-8").split(chr(0))) - {""}
            for f in sorted(lean - erfasst):
                melde("GIT", f"{f} ist noch nicht in Git erfasst (git add).")
        except (OSError, subprocess.CalledProcessError):
            hinweise.append("GIT: Git-Bestand konnte nicht gelesen werden.")

    namen = {lean_name(f): f for f in lean}
    graph = {f: set() for f in lean}
    for f in sorted(lean):
        tats = set()
        for imp in importe((wurzel / f).read_text(encoding="utf-8")):
            if imp in namen:
                tats.add(namen[imp])
            elif imp.split(".")[0] not in LEAN_KERN:
                melde("IMPORT", f"{f}: Import {imp} hat keine Lean-Datei im Repo.")
        graph[f] = tats
        m = nach_datei.get(f)
        if m:
            soll = {module[v]["Datei"] for v in m["Voraussetzungen"] if v in module}
            if soll != tats:
                melde("IMPORT", f"{f}: im Register fehlen {sorted(tats - soll)}; "
                      f"ohne entsprechenden Import eingetragen {sorted(soll - tats)}.")

    ordnung, besucht, aktiv = [], set(), set()
    gebraucht = set().union(*graph.values()) if graph else set()

    def besuchen(f):
        if f in aktiv:
            melde("KREIS", f"Kreisimport bei {f}.")
            return
        if f in besucht:
            return
        aktiv.add(f)
        for d in sorted(graph.get(f, ())):
            besuchen(d)
        aktiv.remove(f)
        besucht.add(f)
        if f in gebraucht:
            ordnung.append(f)

    for f in sorted(gebraucht):
        besuchen(f)

    fertig = set()

    def kette(k, weg):
        if k in weg:
            melde("KREIS", " -> ".join(weg + [k]))
            return
        if k in fertig or k not in module:
            return
        for v in module[k]["Voraussetzungen"]:
            kette(v, weg + [k])
        fertig.add(k)

    for k, m in module.items():
        if m["Art"] != "Lean":
            kette(k, [])

    for quelle in (WORKFLOW, ANLEITUNG):
        p = wurzel / quelle
        if not p.is_file():
            melde("BAUORDNUNG", f"{quelle} fehlt.")
            continue
        basis, skip = baulisten(p.read_text(encoding="utf-8"))
        if not basis:
            melde("BAUORDNUNG", f"{quelle}: keine Basisdateien gefunden.")
        for f in sorted(gebraucht - set(basis)):
            melde("BAUORDNUNG", f"{quelle}: {f} fehlt bei den Basisdateien.")
        for f, n in Counter(basis).items():
            if n > 1:
                melde("BAUORDNUNG", f"{quelle}: {f} steht doppelt.")
            if f not in lean:
                melde("BAUORDNUNG", f"{quelle}: Basisdatei {f} fehlt im Repo.")
            if "/" in f:
                melde("BAUORDNUNG", f"{quelle}: {f} liegt in einem Unterordner; "
                      "der bisherige Prüfablauf speichert olean-Dateien nur flach.")
        if Counter(basis) != Counter(skip):
            melde("BAUORDNUNG",
                  f"{quelle}: Basisdateien und übersprungene Dateien unterscheiden sich.")
        for i, f in enumerate(basis):
            for d in sorted(graph.get(f, ())):
                if d in basis and basis.index(d) > i:
                    melde("BAUORDNUNG", f"{quelle}: {f} steht vor seiner Voraussetzung {d}.")

    lean_module = {k: m for k, m in module.items() if m["Art"] == "Lean"}
    projekte = sorted(p.parent.name for p in (wurzel / "Projekte").glob("[0-9][0-9]-*/README.md"))
    for k, m in lean_module.items():
        if m["Projekt"] not in projekte:
            melde("PROJEKT", f"{k}: unbekanntes Projekt {m['Projekt']}.")

    uebersicht = wurzel / "Projekte/README.md"
    zahlen, gesamt = {}, None
    if not uebersicht.is_file():
        melde("PROJEKT", "Projekte/README.md fehlt.")
    else:
        for zeile in uebersicht.read_text(encoding="utf-8").splitlines():
            t = re.match(r"\|.*\]\(([^)]+)/README\.md\).*?\|\s*(\d+)\s*\|\s*$", zeile)
            if t:
                if t.group(1) in zahlen:
                    melde("PROJEKT", f"Projekt {t.group(1)} steht doppelt in der Übersicht.")
                zahlen[t.group(1)] = int(t.group(2))
            g = re.match(r"\|\s*\*\*Gesamt\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*$", zeile)
            if g:
                gesamt = int(g.group(1))

    for projekt in projekte:
        rel = f"Projekte/{projekt}/README.md"
        text = (wurzel / rel).read_text(encoding="utf-8")
        zeilen = [z for z in text.splitlines() if z.startswith("**Quellmodule (")]
        soll = {m["Datei"] for m in lean_module.values() if m["Projekt"] == projekt}
        if len(zeilen) != 1:
            melde("PROJEKT", f"{rel}: Quellmodule-Zeile fehlt oder ist mehrfach.")
            continue
        t = re.match(r"\*\*Quellmodule \((\d+) Lean-Dateien?(?:[,;][^*]*)?\):\*\*", zeilen[0])
        links = set()
        for link in re.findall(r"\]\(([^)]+)\)", zeilen[0]):
            if re.match(r"https?://", link):
                melde("PROJEKT", f"{rel}: Quellmodul ist kein lokaler Verweis: {link}")
                continue
            links.add(posixpath.normpath(posixpath.join(f"Projekte/{projekt}", unquote(link))))
        if not t or int(t.group(1)) != len(soll):
            melde("PROJEKT", f"{rel}: angegebene Anzahl passt nicht zu {len(soll)} registrierten Modulen.")
        if links != soll:
            melde("PROJEKT", f"{rel}: Verweise weichen vom Register ab; "
                  f"fehlen {sorted(soll-links)}, zusätzlich {sorted(links-soll)}.")
        if zahlen.get(projekt) != len(soll):
            melde("PROJEKT", f"Projekte/README.md: {projekt} zeigt "
                  f"{zahlen.get(projekt)}, registriert sind {len(soll)}.")
    for projekt in sorted(set(zahlen) - set(projekte)):
        melde("PROJEKT", f"Projekte/README.md: Projektseite {projekt} fehlt.")
    if gesamt != len(lean_module):
        melde("PROJEKT", f"Projekte/README.md: Gesamt zeigt {gesamt}, "
              f"registriert sind {len(lean_module)} Lean-Module.")

    # Nur Startseiten und die beiden direkt betroffenen Bereiche lesen.
    seiten = [f for f in alle if f == "README.md" or
              (f.startswith(("Projekte/", "GroCode/")) and f.endswith(".md"))]
    for f in seiten:
        zaun = None
        for nr, zeile in enumerate((wurzel / f).read_text(encoding="utf-8").splitlines(), 1):
            z = zeile.lstrip()
            if z.startswith((chr(96) * 3, "~~~")):
                marke = z[:3]
                if zaun is None:
                    zaun = marke
                elif zaun == marke:
                    zaun = None
                continue
            if zaun:
                continue
            for treffer in PRIVAT.findall(zeile):
                hinweise.append(f"PRIVATLINK: {f}:{nr} enthält einen internen Verweis")
            for link in re.findall(r"\]\((<[^>]+>|[^\s)]+)\)", zeile):
                u = urlsplit(link.strip("<>"))
                if u.scheme or u.netloc or not u.path:
                    continue
                ziel = posixpath.normpath(posixpath.join(posixpath.dirname(f), unquote(u.path)))
                lokal = lokaler_pfad(wurzel, ziel)
                if lokal is None or not lokal.exists():
                    melde("LINK", f"{f}:{nr}: {link} fehlt.")

    return {"Fehler": list(dict.fromkeys(fehler)),
            "Hinweise": list(dict.fromkeys(hinweise)),
            "Bauordnung": ordnung, "Module": len(module)}



def main():
    p = argparse.ArgumentParser(description="GroTeck-Modulregister lesen und prüfen.")
    p.add_argument("--modul", help="Einen Modulzettel und seine Rückanschlüsse zeigen.")
    p.add_argument("--wurzel", type=Path, default=WURZEL, help=argparse.SUPPRESS)
    a = p.parse_args()
    try:
        daten = laden(a.wurzel)
        if a.modul:
            module = daten["Module"]
            treffer = [m for m in module if m.get("Kennung") == a.modul]
            if not treffer:
                print("LUECKE: Modul nicht registriert: " + a.modul)
                return 1
            print(json.dumps(treffer[0], ensure_ascii=False, indent=2))
            benutzt = [m["Kennung"] for m in module
                       if a.modul in m.get("Voraussetzungen", [])]
            print("Wird gebraucht von: " + (", ".join(benutzt) if benutzt else "keinem registrierten Modul"))
            return 0
        b = pruefen(a.wurzel, daten)
    except (OSError, ValueError, TypeError, KeyError) as e:
        print("FEHLER: " + str(e))
        return 1
    print(f"Modulregister: {b['Module']} Module")
    print("Benötigte Basisdateien in Bauordnung:")
    for i, f in enumerate(b["Bauordnung"], 1):
        print(f"  {i}. {f}")
    for h in b["Hinweise"]:
        print("HINWEIS | " + h)
    for f in b["Fehler"]:
        print("FEHLER | " + f)
    print(f"{len(b['Fehler'])} Fehler, {len(b['Hinweise'])} Hinweise. "
          "Keine automatische Freigabe.")
    return 1 if b["Fehler"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
