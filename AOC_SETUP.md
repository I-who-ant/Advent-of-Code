# Advent of Code 设置指南

## 1. 配置 Session Token

为了获取你的个人输入数据，你需要设置AoC session token。有三种方法：

### 方法一：环境变量（推荐）

```bash
# 在 ~/.bashrc 或 ~/.zshrc 中添加
export AOC_SESSION=你的_session_token

# 或者临时设置
export AOC_SESSION=你的_session_token
```

### 方法二：文件存储

```bash
# 创建目录
mkdir -p ~/.config/aocd

# 保存token到文件
echo "你的_session_token" > ~/.config/aocd/token
```

### 方法三：自动获取（需要额外依赖）

```bash
# 安装browser-cookie3
pip install browser-cookie3

# 自动从浏览器抓取token（实验性功能）
aocd-token > ~/.config/aocd/token
```

## 如何获取 Session Token

1. 在浏览器中登录 [AoC官网](https://adventofcode.com)
2. 按 `F12` 打开开发者工具
3. 转到 **Application** (Chrome) 或 **Storage** (Firefox)
4. 在左侧找到 **Cookies** → `https://adventofcode.com`
5. 找到名为 `session` 的cookie，复制其值

## 2. 使用 aocd 库

### 基本用法

```python
from aocd import data, get_data, submit, puzzle

# 自动获取今天的输入
data

# 或者指定日期
input_data = get_data(day=1, year=2025)

# 获取puzzle对象（包含更多信息）
puzzle = Puzzle(year=2025, day=1)
input_data = puzzle.input_data

# 提交答案
submit(answer, part="a")  # 自动检测日期和部分
# 或者
submit(answer, day=1, year=2025, part="a")
```

### 运行你的解决方案

```python
# 你的解决方案文件
# 例如: 2025/day01/solution.py

# aocd会自动从文件名检测年份和日期！
# 文件名应该包含年份（2015+）和日期（1-25）
```

## 3. 每日工作流程

1. 创建新目录：`mkdir -p 2025/day01`
2. 在该目录中编写解决方案
3. 文件名应包含年份和日期，如 `day01_solution.py`
4. 运行：`python day01_solution.py`
5. 提交答案（可选，使用submit函数）
