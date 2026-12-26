"""Exact small-square check of (1) and (2) with the Python standard library."""

from fractions import Fraction
from itertools import product


def join(parts, a, b):
    """Sets are shared within a component."""
    if parts[a] is parts[b]:
        return
    merged = parts[a] | parts[b]
    for v in merged:
        parts[v] = merged


def square(m):
    vertices = list(product(range(m + 1), repeat=2))
    faces = list(product(range(m), repeat=2))
    # A missing dual face is represented by None, the single exterior vertex.
    bonds = []
    for x, y in vertices:
        if x < m and y > 0:  # the horizontal bottom row is fixed
            bonds.append(((x, y), (x + 1, y), (x, y), (x, y - 1)))
        if y < m:
            bonds.append(((x, y), (x, y + 1), (x, y), (x - 1, y)))

    sides = [(x, y) for x in (0, m) for y in range(1, m + 1)]
    contacts = sides + [(x, m) for x in range(m + 1)]
    total = sum_x = sum_y = sum_z = 0

    for bits in product((False, True), repeat=len(bonds)):
        primal = {v: {v} for v in vertices}
        dual = {v: {v} for v in faces + [None]}
        for x in range(m):
            join(primal, (x, 0), (x + 1, 0))
        for bit, (a, b, u, v) in zip(bits, bonds):
            if bit:
                join(primal, a, b)
            else:
                join(dual, u if u in dual else None, v if v in dual else None)

        wired = primal[(0, 0)]
        exterior = dual[None]
        weight = 2 ** sum(bits) * 4 ** len({frozenset(c) for c in primal.values()})
        total += weight
        sum_x += weight * sum(v in wired for v in contacts)
        sum_y += weight * sum((x, 0) in exterior for x in range(m))
        sum_z += weight * sum(v in wired for v in contacts if v[1] > m // 2)

    if sum_x - sum_y != total or sum_z < total:
        raise ArithmeticError(f"contact check failed for m={m}")
    print(f"m={m}  states={2**len(bonds)}  E(X-Y)=1  E(Z)={Fraction(sum_z,total)}")


if __name__ == "__main__":
    for side in (1, 2):
        square(side)
