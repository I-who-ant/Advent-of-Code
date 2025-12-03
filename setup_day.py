#!/usr/bin/env python3
"""
Advent of Code Daily Setup Script
Automatically creates day directory, copies template, and downloads input
"""

import os
import sys
import shutil
import requests
from pathlib import Path

def setup_day(day_num, year=2025):
    """
    Setup a new day directory with template files and download input

    Args:
        day_num: Day number (1-25)
        year: AoC year (default: 2025)
    """
    day_str = f"day{day_num:02d}"
    year_dir = Path(str(year))
    day_dir = year_dir / day_str

    # Create year directory if it doesn't exist
    year_dir.mkdir(exist_ok=True)

    # Create day directory
    day_dir.mkdir(exist_ok=True)

    # Copy template files
    template_dir = Path("template")
    if template_dir.exists():
        for file in template_dir.glob("*"):
            if file.is_file():
                dest = day_dir / file.name
                shutil.copy2(file, dest)
                print(f"✓ Copied {file.name} to {day_str}/")
    else:
        print("✗ Template directory not found!")
        return False

    # Download input file
    input_file = day_dir / "input.txt"
    session_file = Path("session.cookie")

    if session_file.exists():
        with open(session_file, 'r') as f:
            session_cookie = f.read().strip()

        url = f"https://adventofcode.com/{year}/day/{day_num}/input"
        headers = {
            'Cookie': f'session={session_cookie}',
            'User-Agent': 'AoC setup script'
        }

        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 200:
                input_file.write_text(response.text)
                print(f"✓ Downloaded input to {day_str}/input.txt")
            else:
                print(f"✗ Failed to download input (status {response.status_code})")
                print(f"  URL: {url}")
        except Exception as e:
            print(f"✗ Error downloading input: {e}")
    else:
        print("⚠ session.cookie not found - skipping input download")
        print("  Create session.cookie with your AoC session token")

    # Initialize git if not already done
    try:
        os.chdir(day_dir)
        if not Path(".git").exists():
            os.system("git init")
            print(f"✓ Initialized git in {day_str}/")
    except Exception as e:
        print(f"⚠ Error with git: {e}")

    print(f"\n✓ Day {day_num} setup complete!")
    print(f"  Directory: {day_dir}")
    print(f"  Next steps:")
    print(f"    cd {year_dir}/{day_str}")
    print(f"    # Edit example.txt with sample input")
    print(f"    # Solve the puzzle in main.py")
    print(f"    # Test with 'python main.py'")
    return True

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python setup_day.py <day_number> [year]")
        print("Example: python setup_day.py 1")
        print("         python setup_day.py 15 2024")
        sys.exit(1)

    day_num = int(sys.argv[1])
    year = int(sys.argv[2]) if len(sys.argv) > 2 else 2025

    if day_num < 1 or day_num > 25:
        print("Error: Day number must be between 1 and 25")
        sys.exit(1)

    setup_day(day_num, year)
