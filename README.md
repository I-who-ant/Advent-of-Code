# Advent of Code

This repository contains solutions for Advent of Code challenges from 2015 onwards.

## Setup

### 1. Configure Session Cookie (Optional)

To automatically download your personal input files:

1. Login to [Advent of Code](https://adventofcode.com)
2. Open browser developer tools (F12)
3. Go to Application/Storage → Cookies → https://adventofcode.com
4. Copy the `session` cookie value
5. Save it to `session.cookie` file:

```bash
echo "your_session_cookie_here" > session.cookie
```

### 2. Initial Setup

The repository is already initialized with:
- Git repository
- `.gitignore` file
- Template directory with starter files
- Daily setup script

### 3. Start a New Day

For 2025:

```bash
python setup_day.py 1
```

This creates:
- `2025/day01/` directory
- Copies template files (main.py, example.txt, README.md)
- Downloads your personal input.txt (if session cookie is set)

### 4. Solve the Puzzle

```bash
cd 2025/day01

# Edit example.txt with the sample input from the problem
# Solve the puzzle in main.py
# Test your solution:
python main.py

# When ready, test with real input:
# (uncomment the lines in main.py)
```

### 5. Submit and Save

```bash
git add 2025/day01/
git commit -m "Day 01: Solved parts 1 and 2"
git push origin main
```

## Project Structure

```
Advent-of-Code/
├── .git/
├── .gitignore
├── README.md
├── setup_day.py
├── template/
│   ├── main.py          # Template solution file
│   ├── example.txt      # Sample input for testing
│   └── README.md        # Day documentation template
└── [year]/
    └── day[01-25]/
        ├── main.py
        ├── example.txt
        ├── README.md
        └── input.txt    # Personal input (downloaded)
```

## Tips

- Always test with `example.txt` first before using your real `input.txt`
- Keep each day's work in its own directory
- Commit regularly to track your progress
- The template includes both Part 1 and Part 2 functions
- Read the problem carefully - Part 2 usually builds on Part 1

## Previous Years

This repository contains solutions for:
- [2015](2015/)
- [2016](2016/)
- ...
- [2024](2024/)
- [2025](2025/) ← Current year
