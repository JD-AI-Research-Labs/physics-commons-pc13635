"""Exact finite checks for PC-13635, using only the Python standard library."""

from collections import Counter
from itertools import combinations, product
from math import comb


def check_variables():
    p, r = 3, 5
    for visible in combinations(range(r), r - 1):
        frequencies = Counter((sum(x) % p, tuple(x[i] for i in visible))
                              for x in product(range(p), repeat=r))
        assert len(frequencies) == p**r and set(frequencies.values()) == {1}
    print("Variables: every four of five ternary entries are uniform at each total.")


def check_flows(p, m):
    """Count all flows, classified by their divergences and the two observed vertices."""
    edges = list(combinations(range(m), 2))
    table = Counter()
    for values in product(range(p), repeat=len(edges)):
        sums = [0] * m
        for (u, v), x in zip(edges, values):
            sums[u] += x
            sums[v] -= x
        demands = tuple(x % p for x in sums)
        for u, v in edges:
            view = tuple(x for e, x in zip(edges, values) if u in e or v in e)
            table[demands, u, v, view] += 1
    # m-1 free demands. 2m-3 observed edges minus two observed divergences.
    assert len(table) == p**(m - 1) * comb(m, 2) * p**(2*m - 5)
    multiplicity = p**(comb(m - 2, 2) - (m - 3))
    assert set(table.values()) == {multiplicity}
    print(f"Flows over F_{p} on K_{m}: {len(table)} views with demands, "
          f"{multiplicity} completions each.")


def check_arrows():
    """Exhaust the short-step equalities for M=7 and two letters per phase."""
    m = 7
    symbols = list(product(range(m), range(m), range(2)))
    offsets = {a: 100*m*10**i for i, a in enumerate(symbols, 1)}

    def arrows(i, j):
        result = {}
        for a in symbols:
            x, y, _ = a
            for z in range(2):
                b = ((x + i) % m, (y + j) % m, z)
                diff = offsets[b] - offsets[a]
                assert diff not in result
                result[diff] = a, b
        return result

    east, north = arrows(1, 0), arrows(0, 1)
    two, three = arrows(2, 0), arrows(3, 0)
    up, down = arrows(1, 1), arrows(1, -1)
    centers = {}
    for d, e in product(east, repeat=2):
        a, b = east[d]
        c, f = east[e]
        assert (d + e in two) == (b == c or f == a)
        if d + e in two:
            assert (b == c) != (f == a)
            centers[d, e] = (b == c, b if b == c else a)

    triples = matches = 0
    for (d, e), (direct, center) in centers.items():
        for f in east:
            if (e, f) in centers:
                ok = direct == centers[e, f][0]
                assert (d + e + f in three) == ok
                triples += 1
        for h, (u, v) in north.items():
            lower = d + h in up and e - h in down
            upper = e + h in up and d - h in down
            assert lower == (center == (u if direct else v))
            assert upper == (center == (v if direct else u))
            matches += 1
    print(f"Arrows: {len(centers)} horizontal joints, {triples} triple tests, "
          f"{matches} vertical tests at both endpoints.")


def check_diagonal():
    for n in range(1, 24):
        for phase in range(n):
            # One periodic diagonal with relative phase fixed.
            partial = [0]
            for i in range(n):
                partial.append(partial[-1] + (i == 0) - (i == phase))
            assert partial[-1] == 0 and max(partial) - min(partial) <= 1
    print("Binary antiderivatives: all relative phases for periods 1 through 23.")


def check_spacing_rule():
    """Exhaust small cyclic templates with two replacement periods."""
    tested = 0
    for n in (1, 3, 5):
        h = 4
        size = 2*n*h
        for word in product((0, 1), repeat=n):
            for changes in product((0, 1), repeat=4):
                bits = (list(word) + [1 - x for x in word]) * (2*h)
                bits[0], bits[n], bits[size], bits[size+n] = changes
                for origin in range(0, 2*size, size):
                    expected = n*h - 1 + bits[origin] + bits[origin+n]
                    assert sum(bits[origin:origin+size]) == expected
                doubled = bits + bits
                for k in range(1, h - 1):
                    assert all(abs(sum(doubled[i:i+2*k*n]) - k*n) <= 2
                               for i in range(len(bits)))
                tested += 1
    print(f"Spacing rule: {tested} cyclic templates with replacements.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so assertions are active.")
    check_variables()
    check_flows(3, 4)
    check_flows(2, 5)
    check_arrows()
    check_diagonal()
    check_spacing_rule()
