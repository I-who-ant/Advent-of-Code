#!/usr/bin/env python3
"""
Advent of Code Daily Setup Script

This script creates a new day directory and copies the solution template.
The solution filename must contain the year (2015+) and day (1-25) so that
aocd can automatically detect which puzzle to load.
"""

import os
import sys
import shutil
from pathlib import Path


def setup_day(day_num, year=2025):
    """
    Setup a new day directory with solution template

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
        # Create solution.py with the year/day in filename for aocd detection
        solution_file = day_dir / f"solution_{year}_{day_str}.py"
        test_file = day_dir / "test_solution.py"
        readme_file = day_dir / "README.md"

        # Copy and rename solution template
        solution_template = template_dir / "solution.py"
        if solution_template.exists():
            shutil.copy2(solution_template, solution_file)

            # Update the filename comment to reflect actual filename
            with open(solution_file, 'r') as f:
                content = f.read()

            content = content.replace("Day XX: [Title]", f"Day {day_num}: [Title]")
            with open(solution_file, 'w') as f:
                f.write(content)

            print(f"✓ Created {day_str}/solution_{year}_{day_str}.py")

        # Copy test template
        test_template = template_dir / "test_solution.py"
        if test_template.exists():
            shutil.copy2(test_template, test_file)
            print(f"✓ Created {day_str}/test_solution.py")

        # Create README
        readme_content = f"""# Day {day_num}: [Title]

## Problem Statement

[Copy the problem statement here]

## Part 1

**Solution:**
```python
```

## Part 2

**Solution:**
```python
```

## Notes

-
"""
        readme_file.write_text(readme_content)
        print(f"✓ Created {day_str}/README.md")

    else:
        print("✗ Template directory not found!")
        return False

    print(f"\n✓ Day {day_num} setup complete!")
    print(f"\nDirectory structure:")
    print(f"  {day_dir}/")
    print(f"  ├── solution_{year}_{day_str}.py  (main solution file)")
    print(f"  ├── test_solution.py              (testing utilities)")
    print(f"  └── README.md                     (problem notes)")
    print(f"\nNext steps:")
    print(f"  cd {day_dir}")
    print(f"  # Edit solution_{year}_{day_str}.py")
    print(f"  # Run: python solution_{year}_{day_str}.py")

    return True


def show_filename_tips():
    """Display information about aocd filename detection"""
    print("\n" + "="*70)
    print("IMPORTANT: aocd自动检测年份和日期")
    print("="*70)
    print("文件名必须包含年份（2015+）和日期（1-25）")
    print("\n✓ 有效文件名:")
    print("  - solution_2025_day01.py")
    print("  - day01_2025.py")
    print("  - 2025/day01/solution.py")
    print("  - 2015/day25_part1.py")
    print("\n✗ 无效文件名:")
    print("  - solution.py")
    print("  - day_one.py")
    print("\n当前脚本创建的文件名包含年份和日期，符合要求！")
    print("="*70)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python setup_day.py <day_number> [year]")
        print("\nExample:")
        print("  python setup_day.py 1")
        print("  python setup_day.py 15 2024")
        sys.exit(1)

    day_num = int(sys.argv[1])
    year = int(sys.argv[2]) if len(sys.argv) > 2 else 2025

    if day_num < 1 or day_num > 25:
        print("Error: Day number must be between 1 and 25")
        sys.exit(1)

    if year < 2015:
        print("Error: AoC started in 2015, year must be >= 2015")
        sys.exit(1)

    setup_day(day_num, year)
    show_filename_tips()
