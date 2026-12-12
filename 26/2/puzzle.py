KEYS = "roygbv"
MAP = {c: i+1 for i, c in enumerate(KEYS)}
LEN = 6


def calc_distance(position, next_position):
    delta = (next_position - position) % LEN
    if delta == 0:
        delta += 6
    return delta


def solve_part1(parsed_input):
    distance = 0
    position = 1

    for move in parsed_input:
        new_pos = MAP[move]
        delta = calc_distance(position, new_pos)
        position = new_pos
        distance += delta

    return distance


def get_occurence_count(data):
    counts = {}
    for i in data:
        if i not in counts:
            counts[i] = 1
        else:
            counts[i] += 1
    return counts


def solve_part2(parsed_input):
    available_keys = get_occurence_count(parsed_input)

    # Optimal key arrangement
    # Start with 0 to get distance 6 from the beginning
    # Same keys must be kept together to get distance 6 most of the time
    # Optimal value can be achieved by overflowing the distance when key changes (go from higher key to lower each time)
    key_seq = KEYS[0] + KEYS[:0:-1]

    key_arrangement = ""
    for key in key_seq:
        if key not in available_keys:
            continue
        key_arrangement += key * available_keys[key]
    return solve_part1(key_arrangement)


def loader(input_path):
    with open(input_path, 'r') as puzzle:
        data = puzzle.readline()

    return data.strip()


def solver(input_path, part):
    parsed_input = loader(input_path)

    if part == 1:
        result = solve_part1(parsed_input)
    else:
        result = solve_part2(parsed_input)

    return result


def run_examples():
    examples = (
        ('test_input', 1, 16),
        ('test_input_2', 2, 103),
    )

    for path, puzzle_type, expected in examples:
        result = solver(path, puzzle_type)
        assert result == expected, f'Example {path} {puzzle_type} failed: {result}'

    print("Examples passed")


def main():
    import time
    start_time = time.time()

    part1 = solver('input', 1)
    part2 = solver('input', 2)

    took = time.time() - start_time

    print('Puzzle 1 answer:', part1)
    print('Puzzle 2 answer:', part2)
    print(f'Solutions found in {took:.3f}s')  # <1ms

    # Regression test
    assert part1 == 3582
    assert part2 == 5695


if __name__ == '__main__':
    run_examples()
    main()
