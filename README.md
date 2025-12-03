# Advent of Code

使用 `advent-of-code-data` 库进行AoC挑战的解决方案仓库（2015年至今）。

## 快速开始

### 1. 设置 Session Token

详细步骤请参考 [AOC_SETUP.md](AOC_SETUP.md)。

```bash
# 方法一：环境变量（推荐）
export AOC_SESSION=your_session_token_here

# 方法二：文件存储
mkdir -p ~/.config/aocd
echo "your_session_token_here" > ~/.config/aocd/token
```

### 2. 创建一个新的解题文件

```bash
# 创建目录
mkdir -p 2025/day01

# 或者使用我们的setup脚本
python setup_day.py 1
```

### 3. 编写解决方案

在 `2025/day01/solution.py` 中：

```python
#!/usr/bin/env python3
from aocd import data, submit

def part1(puzzle_data):
    # 解析数据并解决Part 1
    return answer

def part2(puzzle_data):
    # 解析数据并解决Part 2
    return answer

if __name__ == "__main__":
    answer1 = part1(data)
    print(f"Part 1: {answer1}")
    submit(answer1, part="a")  # 可选：自动提交

    answer2 = part2(data)
    print(f"Part 2: {answer2}")
    submit(answer2, part="b")  # 可选：自动提交
```

### 4. 运行解决方案

```bash
cd 2025/day01
python solution.py
```

**重要提示：** `aocd` 库会自动从你的文件名中检测年份和日期。因此，你的文件名必须包含年份（2015或更高）和日期（1-25）。

有效的文件名示例：
- `2015/day01/solution.py`
- `2025/day01_part1.py`
- `day01_2025.py`

无效的文件名：
- `solution.py`
- `day_one.py`

## 项目结构

```
Advent-of-Code/
├── .git/
├── .gitignore
├── README.md
├── AOC_SETUP.md              # 详细设置指南
├── setup_day.py              # 每日setup脚本
├── advent-of-code-data-main/ # aocd库源码
└── [年份]/
    └── day[01-25]/
        ├── solution.py        # 你的解决方案
        ├── test_solution.py   # 测试脚本（可选）
        └── README.md          # 每日记录（可选）
```

## 高级功能

### 自动提交答案

```python
from aocd import submit

# aocd会自动检测年份、日期和部分
submit(answer, part="a")
```

### 获取示例数据

```python
from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=1)
if hasattr(puzzle, 'example_data'):
    # 使用示例数据测试
    test_answer = solve(puzzle.example_data)
```

### 测试多个输入

如果你有多个AoC账户（github/google/reddit/twitter），你可以设置多个session token来验证你的代码在不同数据集上的正确性。

详见：[aocd runner documentation](https://github.com/wimglenn/advent-of-code-data)

### 创建自己的Entry Point

你可以将自己的解决方案注册为一个entry point，这样就可以使用 `aoc` 命令测试所有输入：

在 `setup.py` 或 `pyproject.toml` 中：

```python
# setup.py
from setuptools import setup

setup(
    name="your-aoc-solutions",
    entry_points={
        "adventofcode.user": [
            "your_name = your_module:solve",
        ],
    },
)
```

然后运行：

```bash
aoc  # 测试所有输入
```

## aocd 库提供的工具

- `from aocd import data` - 自动获取当前日期的数据
- `from aocd import get_data(day=1, year=2025)` - 指定日期获取数据
- `from aocd import submit` - 提交答案
- `from aocd.models import Puzzle` - Puzzle对象（包含输入、答案等）
- `from aocd.examples import get_examples` - 获取示例数据
- `aocd-token` - 自动从浏览器抓取session token
- `aoc` - 测试所有输入的工具

## 每日工作流程

1. **获取题目**：访问 [AoC官网](https://adventofcode.com/2025)
2. **创建目录**：`mkdir -p 2025/day01`
3. **编写解决方案**：在 `solution.py` 中实现算法
4. **测试**：使用示例数据验证逻辑
5. **运行**：获取真实输入并计算答案
6. **提交**：复制答案到AoC网站（或使用`submit()`）
7. **保存**：`git add . && git commit -m "Day 01: Solve parts 1 and 2"`

## 有用的命令

```bash
# 设置session token
aocd-token > ~/.config/aocd/token

# 获取特定日期的数据
aocd 1 2025 > input.txt

# 获取示例数据
aocd 1 2025 --example

# 测试所有输入（需要entry point）
aoc
```

## 其他年份

此仓库包含以下年份的解决方案：
- [2025](2025/) ← 当前年份

每年都是独立的，可以根据需要继续添加年份。

## 相关资源

- [Advent of Code 官网](https://adventofcode.com/)
- [aocd 文档](https://github.com/wimglenn/advent-of-code-data)
- [AoC subreddit](https://www.reddit.com/r/adventofcode/)
