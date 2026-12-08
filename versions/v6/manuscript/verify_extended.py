import hashlib
import itertools
import json
from pathlib import Path


def distinct_square(top_left, top_right, bottom_left, bottom_right):
    differences = (
        top_right - top_left,
        bottom_right - top_right,
        bottom_left - bottom_right,
        top_left - bottom_left,
    )
    return len(set(differences)) == 4


def compatible(top, bottom):
    return all(
        distinct_square(top[index], top[index + 1], bottom[index], bottom[index + 1])
        for index in range(len(top) - 1)
    )


def star_count(length):
    if length % 2:
        return 2 ** ((length + 1) // 2)
    return 3 * 2 ** (length // 2 - 1)


def formula(length, width):
    return star_count(length) + star_count(width - 1) - 2


def column_graph():
    columns = list(itertools.product(range(3), repeat=2))
    return {
        first: [second for second in columns if distinct_square(first[0], second[0], first[1], second[1])]
        for first in columns
    }


def row_graph(width, graph):
    paths = [(column,) for column in graph]
    for index in range(width - 1):
        paths = [path + (neighbor,) for path in paths for neighbor in graph[path[-1]]]
    edges = {}
    for path in paths:
        top = tuple(column[0] for column in path)
        bottom = tuple(column[1] for column in path)
        edges.setdefault(top, set()).add(bottom)
    return edges


def components(graph):
    unseen = set(graph)
    counts = {}
    while unseen:
        pending = [unseen.pop()]
        component = set(pending)
        while pending:
            for neighbor in graph[pending.pop()]:
                if neighbor not in component:
                    component.add(neighbor)
                    unseen.remove(neighbor)
                    pending.append(neighbor)
        degrees = tuple(sorted(len(graph[vertex]) for vertex in component))
        counts[degrees] = counts.get(degrees, 0) + 1
    return counts


def walk_counts(graph, limit):
    counts = {row: 1 for row in graph}
    result = []
    for length in range(1, limit + 1):
        counts = {row: sum(counts[neighbor] for neighbor in neighbors) for row, neighbors in graph.items()}
        total = sum(counts.values())
        assert total % 4 == 0
        result.append(total // 4)
    return result


def direct_count(length, width):
    count = 0
    for entries in itertools.product(range(3), repeat=(length + 1) * width):
        rows = [entries[offset:offset + width] for offset in range(0, len(entries), width)]
        if all(compatible(rows[index], rows[index + 1]) for index in range(length)):
            count += 1
    return count


def read_table(path):
    pairs = []
    for line in path.read_text().splitlines():
        if line.strip() and not line.lstrip().startswith('#'):
            index, value = line.split()
            pairs.append((int(index), int(value)))
    assert [index for index, value in pairs] == list(range(1, 211))
    return pairs


def auxiliary_sequences(limit):
    larger = [0] * (limit + 2)
    stern = [0] * (limit + 2)
    larger[1] = stern[1] = 1
    for index in range(2, limit + 2):
        half = index // 2
        if index % 2 == 0:
            larger[index] = larger[half]
            stern[index] = stern[half]
        else:
            larger[index] = larger[half - 1] + larger[half] + larger[half + 1]
            stern[index] = stern[half] + stern[half + 1]
    return larger, stern


def product_coefficients(limit):
    coefficients = [1] + [0] * limit
    power = 1
    while power <= limit:
        previous = coefficients
        coefficients = [0] * (limit + 1)
        for exponent in [0, power, 2 * power, 4 * power]:
            for index in range(exponent, limit + 1):
                coefficients[index] += previous[index - exponent]
        power *= 2
    return [0] + coefficients[:limit]


def run():
    base = Path(__file__).resolve().parent
    graph = column_graph()
    expected = {
        ((0, 2), (1, 0)), ((0, 2), (2, 1)),
        ((2, 0), (0, 1)), ((2, 0), (1, 2)),
    }
    expected |= {(second, first) for first, second in expected.copy()}
    assert {(first, second) for first in graph for second in graph[first]} == expected
    assert components({vertex: neighbors for vertex, neighbors in graph.items() if neighbors}) == {(1, 1, 2): 2}
    summary = []
    for width in range(2, 13):
        rows = row_graph(width, graph)
        if width <= 5:
            all_rows = list(itertools.product(range(3), repeat=width))
            exhaustive = {(top, bottom) for top in all_rows for bottom in all_rows if compatible(top, bottom)}
            assert exhaustive == {(top, bottom) for top in rows for bottom in rows[top]}
        expected_components = {(1, 1, 2): 2}
        pair_count = 2 * star_count(width - 1) - 4
        if pair_count:
            expected_components[(1, 1)] = pair_count
        assert components(rows) == expected_components
        counts = walk_counts(rows, 210)
        assert counts == [formula(length, width) for length in range(1, 211)]
        offset = star_count(width - 1) - 2
        coefficients = [0] + counts
        for index in range(211):
            convolution = sum(
                multiplier * coefficients[index - lag]
                for lag, multiplier in enumerate([1, -1, -2, 2])
                if index >= lag
            )
            assert convolution == {1: offset + 2, 2: 1, 3: -(2 * offset + 3)}.get(index, 0)
        for length in range(3, 211):
            assert counts[length - 1] == 2 * counts[length - 3] - offset
        for length in range(4, 211):
            assert counts[length - 1] == counts[length - 2] + 2 * counts[length - 3] - 2 * counts[length - 4]
        summary.append({'width': width, 'nonisolated_rows': len(rows), 'stars': 2, 'isolated_edges': pair_count, 'checked_lengths': [1, 210]})
    table_checks = []
    for identifier, width in [('A209721', 3), ('A209723', 5)]:
        table = base / 'data' / ('b' + identifier[1:] + '.txt')
        for index, value in read_table(table):
            assert value == formula(index, width)
        table_checks.append({'sequence': identifier, 'indices': [1, 210], 'sha256': hashlib.sha256(table.read_bytes()).hexdigest()})
    brute_force = []
    for length, width in [(1, 2), (1, 3), (1, 4), (2, 2), (2, 3), (3, 2)]:
        raw = direct_count(length, width)
        assert raw == 4 * formula(length, width)
        brute_force.append({'row_gaps': length, 'columns': width, 'raw_count': raw})
    larger, stern = auxiliary_sequences(16384)
    expected_zeros = {0}
    power = 1
    while power <= 16384:
        expected_zeros.add(power)
        if 3 * power <= 16384:
            expected_zeros.add(3 * power)
        power *= 2
    assert {index for index in range(16385) if larger[index] == stern[index]} == expected_zeros
    assert larger[:513] == product_coefficients(512)
    zero_indices = sorted(expected_zeros - {0})
    assert all(formula(index, 3) == zero_indices[index] + 1 for index in range(1, len(zero_indices)))
    triangles = []
    for index in range(3, 21):
        longer = formula(index - 1, 3)
        shorter = formula(index - 2, 3)
        count = sum(longer - shorter < third < longer + shorter for third in range(1, longer + shorter + 1))
        assert count == formula(index, 3)
        triangles.append(count)
    for index in range(2, 211):
        previous = formula(index - 1, 6)
        numerator = 2 * previous
        least = 3 if numerator % 3 == 0 else 4
        assert numerator % least == 0 and numerator // least >= least
        minimum = (least - 1) * (numerator // least - 1)
        assert minimum == formula(index, 6)
        if index <= 16:
            found = None
            for candidate in range(1, minimum + 1):
                for divisor in range(2, candidate // 2 + 1):
                    if candidate % divisor == 0 and 2 * divisor * previous == (candidate + divisor) * (divisor + 1):
                        found = candidate
                        break
                if found is not None:
                    break
            assert found == minimum
    return {
        'status': 'PASS',
        'arithmetic': 'exact integers',
        'scope': 'Finite checks of the local classification, rectangle formula, series coefficients, source data, triangle counts, zero-set formulas and divisor minimality; the all-length statements have written proofs in note.tex.',
        'square_assignments': 81,
        'admissible_squares': 8,
        'exhaustive_row_pair_widths': [2, 5],
        'graphs': summary,
        'source_tables': table_checks,
        'direct_array_enumerations': brute_force,
        'auxiliary_product_coefficients': [0, 512],
        'auxiliary_zero_set_indices': [0, 16384],
        'triangle_indices': [3, 20],
        'divisor_formula_indices': [2, 210],
        'divisor_direct_minimum_indices': [2, 16],
    }


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
