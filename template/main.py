#!/usr/bin/env python3
"""
Day XX: [Title]
"""

def part1(data):
    """Part 1 solution"""
    return 0

def part2(data):
    """Part 2 solution"""
    return 0

def parse_input(file_path):
    """Parse input file and return data structure"""
    with open(file_path, 'r') as f:
        return f.read().strip()

if __name__ == "__main__":
    # Use example.txt for testing
    example_data = parse_input('example.txt')

    print("Part 1 (example):", part1(example_data))
    print("Part 2 (example):", part2(example_data))

    # Uncomment when ready to test with actual input
    # input_data = parse_input('input.txt')
    # print("Part 1:", part1(input_data))
    # print("Part 2:", part2(input_data))
