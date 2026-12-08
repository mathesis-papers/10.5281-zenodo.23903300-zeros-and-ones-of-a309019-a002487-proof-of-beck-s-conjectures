import json
from math import isqrt
from pathlib import Path

from verify_extended import auxiliary_sequences, formula


def product_values(limit, parameters):
    coefficients = [1] + [0] * limit
    power = 1
    while power <= limit:
        previous = coefficients
        coefficients = [0] * (limit + 1)
        for exponent, multiplier in zip(
            [0, power, 2 * power, 4 * power], [1] + list(parameters)
        ):
            for index in range(exponent, limit + 1):
                coefficients[index] += multiplier * previous[index - exponent]
        power *= 2
    return [0] + coefficients[:limit]


def recurrence_values(limit, parameters):
    alpha, beta, gamma = parameters
    values = [0] * (limit + 1)
    values[1] = 1
    for index in range(2, limit + 1):
        half = index // 2
        if index % 2 == 0:
            values[index] = alpha * values[half]
        else:
            values[index] = values[half + 1] + beta * values[half] + gamma * values[half - 1]
    return values


def run():
    limit = 262144
    larger, stern = auxiliary_sequences(limit)
    difference = [larger[index] - stern[index] for index in range(limit + 1)]
    zeros = {0}
    ones = set()
    power = 1
    while power <= limit:
        for odd in [1, 3]:
            if odd * power <= limit:
                zeros.add(odd * power)
        for odd in [5, 7]:
            if odd * power <= limit:
                ones.add(odd * power)
        power *= 2
    assert min(difference) == 0
    assert {index for index, value in enumerate(difference) if value == 0} == zeros
    assert {index for index, value in enumerate(difference) if value == 1} == ones
    assert {index for index, value in enumerate(larger[:limit + 1]) if value == 4} == ones
    assert {index for index, value in enumerate(stern[:limit + 1]) if value == 3} == ones
    for previous in range(8, 1001):
        successors = []
        for factor in range(3, isqrt(2 * previous) + 1):
            if 2 * previous % factor == 0:
                partner = 2 * previous // factor
                successor = (factor - 1) * (partner - 1)
                assert successor > previous
                assert successor & (successor - 1)
                assert (factor - 1) + (partner - 1) == 2 * previous - successor - 1
                successors.append(successor)
        composite = any(previous % factor == 0 for factor in range(2, isqrt(previous) + 1))
        if composite:
            assert successors
    for successor in range(4, 1001):
        factors = [factor for factor in range(2, successor)
                   if successor % factor == 0]
        predecessors = [((factor + 1) * (successor // factor + 1)) // 2
                        for factor in factors
                        if (factor + 1) * (successor // factor + 1) % 2 == 0]
        assert bool(predecessors) == (bool(factors) and bool(successor & (successor - 1)))
        assert (successor in predecessors) == (successor == 6)
    maximum_branch = [8]
    for expected in [9, 10, 12, 15, 20, 28, 42, 66, 110, 190, 342, 630, 1190,
                     2278, 4422, 8646, 17030, 33670, 66822, 132900, 264758,
                     528034, 1053990, 2105077, 4205820, 8405840, 16803405,
                     33595212, 67173930, 134324628, 268616475, 537185908,
                     1074305622, 2148516546]:
        previous = maximum_branch[-1]
        successor = max((factor - 1) * (2 * previous // factor - 1)
                        for factor in range(3, isqrt(2 * previous) + 1)
                        if 2 * previous % factor == 0)
        assert successor == expected
        maximum_branch.append(successor)
    positive_zeros = sorted(zeros - {0})
    for index in range(1, len(positive_zeros)):
        assert positive_zeros[index] + 1 == formula(index, 3)
    zero_positions = [index + 1 for index, value in enumerate(difference[2:]) if value == 0]
    assert zero_positions == [formula(index, 3) - 2 for index in range(1, len(zero_positions) + 1)]
    one_positions = [index + 1 for index, value in enumerate(difference[2:]) if value == 1]
    assert one_positions == [value - 1 for value in sorted(ones)]
    prefixes = json.loads((Path(__file__).parent / 'data/product-prefixes.json').read_text())
    parameters = [(1, 1, 1), (1, 1, -1), (1, -1, -1), (-1, -1, -1), (2, -3, 4), (0, 0, 0)]
    for triple in parameters:
        assert product_values(1024, triple) == recurrence_values(1024, triple)
    for identifier, triple in zip(['A309019', 'A309020', 'A309021', 'A309022'], parameters):
        prefix = prefixes[identifier]['values']
        assert recurrence_values(len(prefix) - 1, triple) == prefix
    prefix = prefixes['A070875']['values']
    assert prefix == [(5 if index % 2 == 0 else 7) * 2 ** (index // 2) for index in range(len(prefix))]
    for index, value in enumerate(prefixes['A153972']['values']):
        assert value == 2 ** index + 6
        if index >= 1:
            assert value == formula(2 * index - 1, 6)
    assert 2 ** 2 + 6 == 10 and formula(1, 6) == 8
    for index in range(1, 211):
        assert 2 ** index + 6 == formula(2 * index - 1, 6)
    return {
        'status': 'PASS',
        'arithmetic': 'exact integers',
        'difference_nonnegative_indices': [0, limit],
        'difference_zero_set_indices': [0, limit],
        'difference_one_set_indices': [0, limit],
        'A309019_value_four_indices': [0, limit],
        'A002487_value_three_indices': [0, limit],
        'admissible_successor_previous_values': [8, 1000],
        'predecessor_characterization_values': [4, 1000],
        'unique_stationary_value_in_range': 6,
        'A338026_source': 'https://oeis.org/A338026/internal, revision 32, April 12, 2025',
        'A338026_maximum_branch_prefix': maximum_branch,
        'zero_positions_convention': 'L_j=A309019(j+2)-A002487(j+2), j>=0; positions start at one; p_n=T(n,2)-2, n>=1',
        'one_positions_convention': 'For the same L, p_(r+1)=A070875(r)-1, r>=0',
        'product_coefficient_indices': [0, 1024],
        'product_parameter_triples': parameters,
        'source_prefix_lengths': {identifier: len(entry['values']) for identifier, entry in prefixes.items()},
        'corrected_bisection_indices': [1, 210],
        'source_bisection_counterexample': {'n': 1, 'A153972(n+1)': 10, 'A209724(2*n-1)': 8},
        'universal_scope': 'Written proofs in note.tex establish the full index sets, product recurrences and corrected bisection; these computations check finite instances.',
    }


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
