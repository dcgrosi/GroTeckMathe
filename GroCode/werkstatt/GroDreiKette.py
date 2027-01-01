"""GT-DREI-KETTE | GroTeck – GroDrei für aufeinanderfolgende Ebenen."""
from GroDrei import senden, empfangen, pruefe


def stufen(ober, ziel):
    for m in (ober, ziel):
        pruefe(m, (2, 3))
    if ober <= ziel:
        raise ValueError("Mindestens eine absteigende Grenze erforderlich")
    while ober > ziel:
        ober //= 3
        yield ober


def referenz(paar, m):
    """Unabhängiger normaler Bahnschritt, ohne Phasenformel."""
    a, b = paar
    x, y = b, (a+b) % m
    if x % 3 == 2 and (2*y-3*x) % m == 0:
        return 4*x % m, 4*y % m
    return x, y


def kette(ober, ziel, paar, t, *, soll=None, fehler=None, lesen=None):
    """soll kommt aus getrenntem Takt. fehler dient nur der gezielten Testeinspeisung."""
    weg = []
    for m in stufen(ober, ziel):
        paket = senden(m, paar, t)
        if fehler is not None:
            paket["phase"] = fehler(m, paket["phase"])
        if lesen:
            lesen(m, "vor", paket["paar"])
        paar = empfangen(**paket)
        if lesen:
            lesen(m, "nach", paar)
        weg.append((m, paket["phase"], paar))
        if soll is not None:
            if m not in soll:
                return "OFFEN", weg
            if paar != soll[m]:
                return "STOPP", weg
    return ("UNGEPRUEFT" if soll is None else "GEPRUEFT"), weg


def lauf(ober, ziel=9, mutieren=False):
    ebenen = list(stufen(ober, ziel))
    bahn = {m: (2, 3) for m in [ober]+ebenen}
    anzahl = 8*(ober//3)**2
    statistik = {m: [0,0,0] for m in ebenen}
    for t in range(anzahl):
        status, weg = kette(ober, ziel, bahn[ober], t, soll=bahn)
        assert status == "GEPRUEFT" and len(weg) == len(ebenen)
        if mutieren:
            for m in ebenen:
                for delta in (1, 2):
                    def falsch(z, q):
                        return (q+delta)%3 if z == m else q
                    s, roh = kette(ober, ziel, bahn[ober], t, fehler=falsch)
                    assert s == "UNGEPRUEFT"
                    s, gepr = kette(ober, ziel, bahn[ober], t, fehler=falsch, soll=bahn)
                    assert s == "STOPP" and gepr[-1][0] == m
                    statistik[m][0] += 1
                    statistik[m][1] += int(roh[-1][2] == bahn[ziel])
                    statistik[m][2] += 1
        bahn = {m: referenz(p,m) for m,p in bahn.items()}
    assert set(bahn.values()) == {(2,3)}
    print(ober, anzahl, "Uebergaben", anzahl*len(ebenen))
    if mutieren:
        print("Zielebene: [falsche Phasen, am Ende unsichtbar, lokal gestoppt]", statistik)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ohne -O starten")
    assert kette(27,9,(2,3),0,soll={})[0] == "OFFEN"
    lauf(243,mutieren=True)
    lauf(729)
