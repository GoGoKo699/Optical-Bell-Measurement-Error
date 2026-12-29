"""Small optical instances. Python 3.10+, standard library only."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import cos, fsum, pi, sin, sqrt


def check(value, expected):
    if abs(value - expected) > 1e-10:
        raise AssertionError((value, expected))


def optics(m):
    """Enumerate amplitudes via normalized Fock creation, including bunching."""
    M = 1 << m
    n = 2 * M
    rows = range(n)
    walsh = [[(-1)**((i & j).bit_count()) / sqrt(n) for j in rows] for i in rows]
    groups, shifts = [set()], [0]
    for _ in range(1, M):
        g = min(set(range(1, M)) - groups[-1])
        shifts.append(g)
        groups.append({x ^ g for x in groups[-1] | {0}})

    @lru_cache(None)
    def output(columns):
        state = {(0,) * n: 1.0}
        for j in columns:
            amplitudes = defaultdict(float)
            for record, value in state.items():
                for i in rows:
                    new = record[:i] + (record[i] + 1,) + record[i+1:]
                    amplitudes[new] += sqrt(record[i] + 1) * value * walsh[i][j]
            state = {r: v for r, v in amplitudes.items() if abs(v) > 1e-14}
        check(fsum(a*a for a in state.values()), 1.0)
        return state

    def distribution(profile, odd, minus):
        amplitudes = defaultdict(float)
        for pairs, weight in zip(groups, profile):
            for branch in (0, 1):
                signal = [branch] if odd else ([0, 1] if branch == 0 else [])
                other = [2*x + b for x in pairs for b in (0, 1)]
                h = tuple(sorted(signal + other))
                v = tuple(i for i in rows if i not in h)
                scale = weight * (-1)**(minus * branch) / sqrt(2)
                for (r, a), (s, b) in product(output(h).items(), output(v).items()):
                    amplitudes[r, s] += scale * a * b
        law = {r: a*a for r, a in amplitudes.items() if abs(a) > 1e-12}
        check(fsum(law.values()), 1.0)
        return law

    def decode(h, v):
        count = sum(h)
        if count == 0 or count == n:
            return 0
        odd = count % 2
        mask = 1 if odd else shifts[count // 2] << 1
        parity = sum((i & mask).bit_count() * (h[i] + v[i]) for i in rows) % 2
        return 2 * odd + parity

    errors = []
    for tapered in (False, True):
        if tapered:
            weights = [sqrt(2/(M+1))*sin((j+1)*pi/(M+1)) for j in range(M)]
            predicted = (1 - cos(pi/(M+1))) / 4
        else:
            weights, predicted = [1/sqrt(M)] * M, 1/(4*M)
        laws = [distribution(weights, odd, minus)
                for odd, minus in product((0, 1), repeat=2)]
        records = set().union(*laws)
        best = fsum(max(law.get(r, 0.0) for law in laws) for r in records) / 4
        decoded = fsum(laws[decode(*r)].get(r, 0.0) for r in records) / 4
        check(best, decoded)
        check(1 - best, predicted)
        errors.append(1 - best)
    print(f"N={n-2} flat={errors[0]:.12f} sine={errors[1]:.12f}")


def witness():
    """Use a complex unitary that mixes all signal and auxiliary modes."""
    n = 7
    fourier = [[complex(cos(2*pi*i*j/n), sin(2*pi*i*j/n))/sqrt(n)
                for j in range(n)] for i in range(n)]
    # Each list encodes Bell coefficients on pairs of occupied signal rails.
    labels = [[(0, 2, 1), (1, 3, sign)] for sign in (1, -1)]
    labels += [[(0, 3, 1), (1, 2, sign)] for sign in (1, -1)]

    def element(row, s, t):
        return sum(a*b*((j == l)*row[i].conjugate()*row[k]
                        + (i == k)*row[j].conjugate()*row[l])
                   for i, j, a in labels[s] for k, l, b in labels[t])/2

    largest = 0
    for s, t in combinations(range(4), 2):
        terms = [element(row, s, t) for row in fourier]
        # Exhaust signs rather than choosing a Pauli component.
        largest = max(largest, max(abs(sum(x*y for x, y in zip(w, terms)))
                                   for w in product((-1, 1), repeat=n)))
    if largest < 1/3 - 1e-10:
        raise AssertionError(largest)

    # Two photons, one in each input. Directly compute the imbalance variance.
    u = [[1/sqrt(2), 1/sqrt(2)], [1/sqrt(2), -1/sqrt(2)]]
    bunch = [2*abs(row[0]*row[1])**2 for row in u]
    variance = 4*sum(bunch) - (2*(bunch[0]-bunch[1]))**2
    check(variance, 4)
    print(f"largest signed element={largest:.12f}  imbalance variance={variance:.0f}")


def loss():
    # Pull back the transmitted witness and the lost-port correction.
    for eta in (0, .31, .5, .95):
        q = 1 - eta
        u, v = (sqrt(eta), sqrt(q)), (sqrt(q), -sqrt(eta))
        h = [[u[i]*u[j] - eta/q*v[i]*v[j] for j in range(2)] for i in range(2)]
        check(h[0][0], 0)
        check(h[0][1], sqrt(eta/q))
        check(h[1][1], q - eta**2/q)
    print("loss block identities passed")


if __name__ == "__main__":
    for size in range(3):
        optics(size)
    witness()
    loss()
