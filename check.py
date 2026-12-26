"""Exact contact checks for (1), (2) and (P1) with the standard library."""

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


def pivots(m):
    """Free m by m square, all nonempty sets of boundary terminals."""
    vertices = list(product(range(m + 1), repeat=2))
    boundary = [(x, y) for x, y in vertices if x in (0, m) or y in (0, m)]
    bonds = [(a, b) for a in vertices for b in vertices
             if b > a and sum(abs(x - y) for x, y in zip(a, b)) == 1]

    def clusters(mask):
        components = {v: {v} for v in vertices}
        for i, (a, b) in enumerate(bonds):
            if mask & (1 << i):
                join(components, a, b)
        count = len({frozenset(c) for c in components.values()})
        return count, [sum(1 << j for j, b in enumerate(boundary)
                           if b in components[v]) for v in boundary]

    # Sum unnormalized weights so that every comparison is exact.
    stats = [[0, 0, 0] for _ in range(1 << len(boundary))]
    table = [clusters(mask) for mask in range(1 << len(bonds))]
    for mask, (count, blocks) in enumerate(table):
        weight = 2 ** mask.bit_count() * 4 ** count
        deleted = [table[mask ^ (1 << i)][1] for i in range(len(bonds))
                   if mask & (1 << i)]
        for block in set(blocks):
            contacts = sum((x in (0, m)) + (y in (0, m))
                           for i, (x, y) in enumerate(boundary) if block & (1 << i))
            terminals = block
            while terminals:
                root = (terminals & -terminals).bit_length() - 1
                pivotal = sum(bool(terminals & ~parts[root]) for parts in deleted)
                sums = stats[terminals]
                sums[0] += weight
                sums[1] += weight * contacts
                sums[2] += weight * pivotal
                terminals = (terminals - 1) & block

    for terminals, (mass, hits, cuts) in enumerate(stats[1:], start=1):
        if not mass or hits != 4 * mass + 2 * cuts:
            raise ArithmeticError(f"pivotal check failed for m={m}, set={terminals}")
    a = boundary.index((m // 2, 0))
    b = boundary.index((m // 2, m))
    mass, hits, cuts = stats[(1 << a) | (1 << b)]
    print(f"m={m}  states={len(table)}  sets={len(stats)-1}  "
          f"E(X|T)={Fraction(hits,mass)}  E(K|T)={Fraction(cuts,mass)}")


if __name__ == "__main__":
    for side in (1, 2):
        square(side)
        pivots(side)
