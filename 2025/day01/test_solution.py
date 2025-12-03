#!/usr/bin/env python3
"""
Test script for Day XX

This script tests your solution against:
1. Example data (if available)
2. Multiple user inputs (if you have multiple session tokens)
"""

from aocd import get_data, submit
from aocd.models import Puzzle

def test_with_example():
    """Test solution with example data"""
    try:
        # Get example data for current puzzle
        puzzle = Puzzle(year=2025, day=1)

        if hasattr(puzzle, 'example_data'):
            print("Testing with example data:")
            print(puzzle.example_data)

            # Your solution functions here
            # answer = part1(puzzle.example_data)
            # print(f"Example answer: {answer}")
        else:
            print("No example data available for this puzzle")
    except Exception as e:
        print(f"Error testing with example: {e}")


def test_multiple_inputs():
    """Test solution with multiple user inputs (requires multiple tokens)"""
    print("\nTesting with multiple user inputs:")
    print("(This requires setting up multiple session tokens in ~/.config/aocd/tokens.json)")

    try:
        # This will test your code against all available datasets
        from aocd.runner import main as aoc_runner

        # Run the aoc runner to test all inputs
        # This requires your solution to be an entry-point registered in setup.py
        print("Use 'aoc' command in terminal to test all inputs")
        print("See README for more details on entry-points")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    test_with_example()
    test_multiple_inputs()
