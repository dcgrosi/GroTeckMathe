"""GroTeck | GT-BOX-DREI | Dennis Christian Großer
Adjacent levels 3*m -> m, start (2,3) at step 0. No external storage.
Run: python3 GroDrei.py 9 2 3 1
"""
import argparse


def pruefe(m, paar):
    if type(m) is not int or m < 9:
        raise ValueError("Untere Ebene ab 9 erforderlich")
    n = m
    while n % 3 == 0:
        n //= 3
    if n != 1:
        raise ValueError("Dreierpotenz erforderlich")
    x, y = paar
    if any(type(a) is not int or not 0 <= a < m for a in paar):
        raise ValueError("Reduzierte ganzzahlige Reste erforderlich")
    if x % 3 == y % 3 == 0:
        raise ValueError("Paar liegt außerhalb der Startbahn")


def senden(m, oben, schritt):
    """Caller supplies synchronized upper state and zero-based step."""
    pruefe(3*m, oben)
    if type(schritt) is not int or schritt < 0:
        raise ValueError("Schritt muss eine nichtnegative ganze Zahl sein")
    paar = tuple(a % m for a in oben)
    pruefe(m, paar)
    return {"m": m, "paar": paar, "phase": (schritt // (8*(m//3))) % 3}


def empfangen(m, paar, phase):
    """Decode a reduced pair and one ternary tag without a position lookup."""
    pruefe(m, paar)
    if type(phase) is not int or phase not in (0, 1, 2):
        raise ValueError("Phase 0, 1 oder 2 erforderlich")
    x, y = paar
    d = x*x + x*y - y*y
    faktor = (d if d % 3 == 1 else -d) * (4**phase)
    return x*faktor % m, y*faktor % m


def werkstatt_modul():
    from werkstatt import mod
    return mod("GT-BOX-DREI", ["m", "paar", "phase"], "unteres_paar",
               "Nachbarebene ab (2,3) rekonstruieren", lambda daten: empfangen(**daten))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("m", "x", "y", "phase"):
        cli.add_argument(name, type=int)
    args = cli.parse_args()
    print(empfangen(args.m, (args.x, args.y), args.phase))
