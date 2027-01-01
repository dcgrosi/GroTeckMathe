"""GroTeck | GT-BOX-WEGE-0101 | Dennis Christian Großer
Python 3.9+. Run with python3 GroBoxWege.py (no dependencies).
"""
from itertools import combinations

LEVELS = (3, 9, 27, 81, 243, 729)


def step(p, m):
    x, y = p[1], sum(p) % m
    switch = x % 3 == 2 and (2*y - 3*x) % m == 0
    return ((4*x % m, 4*y % m) if switch else (x, y)), switch


def start(m):
    return 2, 3 % m


def project(p, m):
    return p[0] % m, p[1] % m


def length(m):
    return 8 * (m//3)**2


def check_paths(m, j, h):
    p, q, r = start(h), start(j), start(m)
    a = b = c = 0
    for i in range(length(h)):
        p, u = step(p, h)
        q, v = step(q, j)
        r, w = step(r, m)
        assert u <= v <= w, (m,j,h,i)
        a += w and not v
        b += v and not u
        c += w and not u
        assert c == a+b, (m,j,h,i)
        factor = pow(4, c % (m//3), m)
        assert (p[0]*factor % m, p[1]*factor % m) == r, (m,j,h,i)
    return length(h)


def check_tag(m, h):
    p, q = start(h), start(m)
    pairs, labels = {}, {}
    bound = min(h//m, m//3)
    for t in range(length(h)):
        z = project(p, m)
        tag = t // (8*(m//3)) % bound
        assert labels.setdefault((z, tag), q) == q, (m,h,t)
        pairs.setdefault(z, set()).add(q)
        p, q = step(p, h)[0], step(q, m)[0]
    assert len(pairs) == length(m)
    assert all(len(options) == bound for options in pairs.values())


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled")
    print("Transitions:", sum(check_paths(*t) for t in combinations(LEVELS, 3)))
    for m, h in combinations(LEVELS, 2):
        check_tag(m, h)
    print("PASS: 20 triples and 15 pairs")
