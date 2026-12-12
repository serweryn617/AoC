from math import prod


def most_often(data):
    counts = {}
    for i in data:
        if i not in counts:
            counts[i] = 1
        else:
            counts[i] += 1

    return sorted(counts.keys(), key=lambda x: counts[x], reverse=True)



def solve_part1(parsed_input):
    often = most_often(parsed_input)[:3]

    return prod(often)


def solve_part2(parsed_input):
    least_often = most_often(parsed_input)[-3:]

    return prod(least_often)


def loader(input_path):
    data = []

    with open(input_path, 'r') as puzzle:
        for line in puzzle.readlines():
            data.append(int(line))

    return data


def solver(input_path, part):
    parsed_input = loader(input_path)

    if part == 1:
        result = solve_part1(parsed_input)
    else:
        result = solve_part2(parsed_input)

    return result


def run_examples():
    examples = (
        ('test_input', 1, 186276),
        ('test_input', 2, 193050),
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
    print(f'Solutions found in {took:.3f}s')  # 1ms

    # Regression test
    assert part1 == 687028804
    assert part2 == 312967830


if __name__ == '__main__':
    run_examples()
    main()
