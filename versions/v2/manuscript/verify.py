"""Check all orientations of the labelled trees on one to five vertices."""

from collections import Counter
from itertools import combinations, permutations, product


def labelled_trees(order):
    if order == 1:
        yield ()
        return
    for sequence in product(range(order), repeat=order - 2):
        degrees = [1 + sequence.count(vertex) for vertex in range(order)]
        edges = []
        for target in sequence:
            leaf = degrees.index(1)
            edges.append((leaf, target))
            degrees[leaf] -= 1
            degrees[target] -= 1
        edges.append(tuple(vertex for vertex, degree in enumerate(degrees) if degree == 1))
        yield tuple(edges)


def unrooted_code(order, edges):
    neighbors = [[] for _ in range(order)]
    for first, second in edges:
        neighbors[first].append(second)
        neighbors[second].append(first)

    def rooted_code(vertex, parent):
        return '(' + ''.join(sorted(rooted_code(child, vertex)
                                    for child in neighbors[vertex] if child != parent)) + ')'

    return min(rooted_code(root, -1) for root in range(order))


def signature(order, edges, color_data):
    proper = [(colors, profile) for colors, profile in color_data
              if all(colors[first] != colors[second] for first, second in edges)]
    strict_multiset = Counter()
    full_multiset = Counter()
    for directions in product((False, True), repeat=len(edges)):
        arcs = tuple((second, first) if reverse else (first, second)
                     for (first, second), reverse in zip(edges, directions))
        sources = order - len({target for _, target in arcs})
        full = Counter()
        for colors, profile in proper:
            ascents = sum(colors[tail] < colors[head] for tail, head in arcs)
            full[ascents, profile] += 1
        strict = tuple(sorted((profile, count) for (ascents, profile), count in full.items()
                              if ascents == len(edges)))
        assert strict and max(profile[0] for profile, _ in strict) == sources
        if sources == 1:
            strict_multiset[strict] += 1
        full_multiset[tuple(sorted(full.items()))] += 1
    assert len(strict_multiset) > 0
    return frozenset(full_multiset.items()), frozenset(strict_multiset.items())


def main():
    total_orientations = 0
    for order in range(1, 6):
        color_data = [(colors, tuple(colors.count(color) for color in range(order)))
                      for colors in product(range(order), repeat=order)]
        by_shape, by_full, by_strict = {}, {}, {}
        labelled_count = 0
        for edges in labelled_trees(order):
            shape = unrooted_code(order, edges)
            full, strict = signature(order, edges, color_data)
            assert by_shape.setdefault(shape, (full, strict)) == (full, strict)
            assert by_full.setdefault(full, shape) == shape
            assert by_strict.setdefault(strict, shape) == shape
            labelled_count += 1
        assert labelled_count == (1 if order == 1 else order ** (order - 2))
        assert len(by_shape) == (1, 1, 1, 2, 3)[order - 1]
        orientation_count = labelled_count * 2 ** (order - 1)
        total_orientations += orientation_count
        print(f'n={order}: {labelled_count} labelled trees, {len(by_shape)} shapes, '
              f'{orientation_count} orientations; no collisions')
    print(f'All {total_orientations} orientations satisfy the source-exponent identity.')


def directed_code(order, arcs):
    return min(tuple(sorted((labels[tail], labels[head]) for tail, head in arcs))
               for labels in permutations(range(order)))


def check_graphs():
    for order in range(1, 5):
        pairs = tuple(combinations(range(order), 2))
        color_data = [(colors, tuple(colors.count(color) for color in range(order)))
                      for colors in product(range(order), repeat=order)]
        signatures = {}
        outward_signatures = {}
        count = 0
        for states in product((0, 1, 2), repeat=len(pairs)):
            arcs = tuple(pair if state == 1 else pair[::-1]
                         for pair, state in zip(pairs, states) if state)
            components = [{vertex} for vertex in range(order)]
            for tail, head in arcs:
                left = next(group for group in components if tail in group)
                right = next(group for group in components if head in group)
                if left is not right:
                    components.remove(left)
                    components.remove(right)
                    components.append(left | right)
            sources = order - len({head for _, head in arcs})
            outward = (len(arcs) == order - len(components)
                       and sources == len(components))
            counts = Counter()
            for colors, profile in color_data:
                if all(colors[tail] != colors[head] for tail, head in arcs):
                    ascents = sum(colors[tail] < colors[head] for tail, head in arcs)
                    counts[ascents, profile] += 1
            key = tuple(sorted(counts.items()))
            code = directed_code(order, arcs)
            signatures.setdefault(key, set()).add(code)
            if outward:
                outward_signatures.setdefault(key, set()).add(code)
            count += 1
        for key, codes in outward_signatures.items():
            assert len(codes) == 1 and signatures[key] == codes
        print(f'n={order}: {count} oriented simple graphs; '
              f'{len(outward_signatures)} outward forest types uniquely recognized')


if __name__ == '__main__':
    main()
    check_graphs()
