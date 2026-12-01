"""Independent finite checks of matched timestamp-jitter recovery."""
from cmath import phase
from itertools import combinations
from math import cos, hypot, isclose, pi, sin, sqrt, tau

from check_receiver import dot, phasor


def add_weight(records, key, weight):
    records[key] = records.get(key, 0j) + weight


def merge_equal_directions(weights):
    """Co-directed records may use the same label in an optimal decoder."""
    angles = sorted(
        (phase(weight) % tau, index, weight)
        for index, weight in enumerate(weights)
        if abs(weight) > 1e-14
    )
    groups = []
    for angle, _, weight in angles:
        if groups and angle - groups[-1][0] < 1e-11:
            direction, total = groups[-1]
            groups[-1] = direction, total + weight
        else:
            groups.append((angle, weight))

    if len(groups) > 1 and groups[0][0] + tau - groups[-1][0] < 1e-11:
        _, last = groups.pop()
        direction, first = groups[0]
        groups[0] = direction, first + last
    return [weight for _, weight in groups]


def optimal_phase_score(records, labels):
    """Enumerate all consecutive circular groups, optimizing each label."""
    weights = merge_equal_directions(records.values())
    count = len(weights)
    if count <= labels:
        return sum(map(abs, weights))

    partial_sums = [0j]
    for weight in weights * 2:
        partial_sums.append(partial_sums[-1] + weight)

    best = 0.0
    for starts in combinations(range(count), labels):
        ends = starts[1:] + (starts[0] + count,)
        score = sum(
            abs(partial_sums[end] - partial_sums[start])
            for start, end in zip(starts, ends)
        )
        best = max(best, score)
    return best


def analyzer_coefficients(eta, overlap, basis):
    """Apply the dephased two-mode effects to the source waveforms."""
    u = (1 / sqrt(2), 1 / sqrt(2))
    v = (phasor(-eta) / sqrt(2), phasor(eta) / sqrt(2))
    coefficients = []
    for effect_weight, vector in basis:
        early, late = vector
        cross = overlap * early * late.conjugate()
        output = (
            abs(early) ** 2 * v[0] + cross * v[1],
            cross.conjugate() * v[0] + abs(late) ** 2 * v[1],
        )
        coefficients.append(effect_weight * dot(u, output))
    return coefficients


def receiver_records(blocks, jitter, coefficients):
    """Propagate each source block and jitter shift before optimization."""
    delta = pi / blocks
    eta = delta / 2
    slots = 2 * blocks
    direct, routed, coherent = {}, {}, {}

    for block in range(blocks):
        angle = 2 * block * delta
        for shift, probability in jitter.items():
            aligned = (2 * block + 1 + shift) % slots
            for route in (0, 1):
                weight = probability * phasor(angle + (2 * route - 1) * eta) / slots
                unaligned = (2 * block + route + shift) % slots
                add_weight(direct, unaligned, weight)
                add_weight(routed, (aligned, route), weight)

            for outcome, coefficient in enumerate(coefficients):
                weight = probability * coefficient * phasor(angle) / blocks
                add_weight(coherent, (aligned, outcome), weight)
    return direct, routed, coherent


def predicted_scores(blocks, jitter, overlap):
    delta = pi / blocks
    eta = delta / 2
    weights = [
        sum(probability * cos(delta * shift) for shift, probability in jitter.items()
            if shift % 2 == parity)
        for parity in (0, 1)
    ]
    total = abs(weights[0]) + abs(weights[1])
    difference = abs(weights[0]) - abs(weights[1])
    routed = total * cos(eta)
    ceiling = hypot(routed, difference * sin(eta))
    direct = abs(sum(weights)) * cos(eta)
    return direct, routed, max(cos(eta), overlap) * ceiling, ceiling


def nearest_slot_jitter(probability):
    return {-1: probability / 2, 0: 1 - probability, 1: probability / 2}


def jitter_and_optimized_alphabets():
    checks = 0
    for blocks in (2, 4, 6, 8):
        delta = pi / blocks
        eta = delta / 2
        equality_probability = 1 / (1 + cos(delta))
        laws = [
            nearest_slot_jitter(probability)
            for probability in (0, 0.2, 0.5, equality_probability, 0.8, 1)
        ]
        laws.extend([
            {0: 0.05, blocks - 1: 0.475, 1 - blocks: 0.475},
            {0: 0.05, blocks: 0.95},
        ])
        plus = (phasor(-eta / 2) / sqrt(2), phasor(eta / 2) / sqrt(2))
        minus = (-plus[1].conjugate(), plus[0].conjugate())
        analyzer = [(1, plus), (1, minus)]
        for law in laws:
            for overlap in (0, 0.97, 1):
                coefficients = analyzer_coefficients(eta, overlap, analyzer)
                records = receiver_records(blocks, law, coefficients)
                actual = [optimal_phase_score(entry, blocks) for entry in records]
                expected = predicted_scores(blocks, law, overlap)
                for result, prediction in zip(actual, expected):
                    assert isclose(result, prediction, abs_tol=1e-11)
                assert all(abs(sum(entry.values())) < 1e-11 for entry in records)
                if law == nearest_slot_jitter(equality_probability):
                    assert isclose(actual[0], expected[3], abs_tol=1e-11)
                    assert isclose(actual[1], expected[3], abs_tol=1e-11)
                checks += 1
    return checks


def mixed_basis_ceiling():
    """Use a four-outcome POVM with phase axes unlike the standard analyzer."""
    blocks = 4
    eta = pi / (2 * blocks)
    basis = []
    for weight, angle, azimuth in ((0.4, 0.37, 0.9), (0.6, 1.04, -0.4)):
        first = cos(angle), phasor(azimuth) * sin(angle)
        second = -first[1].conjugate(), first[0].conjugate()
        basis.extend([(weight, first), (weight, second)])

    equality_probability = 1 / (1 + cos(pi / blocks))
    for probability in (0.2, equality_probability):
        law = nearest_slot_jitter(probability)
        for overlap in (0, 0.83, 1):
            coefficients = analyzer_coefficients(eta, overlap, basis)
            _, _, records = receiver_records(blocks, law, coefficients)
            result = optimal_phase_score(records, blocks)
            _, _, _, ceiling = predicted_scores(blocks, law, overlap)
            assert result <= ceiling * sum(map(abs, coefficients)) + 1e-11
            assert sum(map(abs, coefficients)) <= 1 + 1e-11


if __name__ == "__main__":
    cases = jitter_and_optimized_alphabets()
    print(f"Matched jitter and optimized phase alphabets: passed {cases} cases")
    mixed_basis_ceiling()
    print("Block-independent four-outcome POVM ceiling: passed 6 cases")
