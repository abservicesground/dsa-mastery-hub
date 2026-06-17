<p align="center">
  <h1 align="center">DSA Mastery Hub</h1>
  <p align="center">
    <strong>224 LeetCode problems. Multiple solutions each. The interview prep repo that actually explains <em>why</em>.</strong>
  </p>
  <p align="center">
    <a href="by-pattern/README.md"><img src="https://img.shields.io/badge/Problems-224-blue?style=for-the-badge" alt="224 Problems"></a>
    <a href="by-pattern/README.md"><img src="https://img.shields.io/badge/Patterns-17-green?style=for-the-badge" alt="17 Patterns"></a>
    <a href="#"><img src="https://img.shields.io/badge/Language-Python-yellow?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-red?style=for-the-badge" alt="MIT License"></a>
  </p>
  <p align="center">
    <a href="by-pattern/README.md">Browse by Pattern</a> · <a href="CONTRIBUTING.md">Contribute</a> · <a href="CREDITS.md">Credits</a>
  </p>
</p>

---

Most LeetCode repos give you one solution and move on. This one gives you **2–4 approaches per problem** with full breakdowns: intuition, step-by-step algorithm, clean commented code, complexity proofs, and concrete guidance on **when to use each approach** based on input constraints. Built for engineers who want to understand trade-offs, not just memorize patterns.

## What's Inside

**224 fully analyzed problems** covering Blind 75, NeetCode 150, and beyond — organized across 17 DSA patterns. Every problem includes:

| What You Get | Why It Matters |
|---|---|
| 2–4 solution approaches | See how brute force evolves into optimal |
| Complexity proofs | Not just "O(n)" but *why* it's O(n) |
| "When to use" guidance | Know which approach fits which constraints |
| Approach comparison tables | Side-by-side trade-off analysis |
| Key takeaways | The pattern insight that generalizes to other problems |
| Related problems | Build connections across the problem set |

## Quick Start

```
dsa-mastery-hub/
├── problems/           # 224 problem folders
│   └── two-sum/
│       ├── README.md   # Full write-up with multiple approaches
│       └── solutions.py # All solutions in one file
├── by-pattern/         # Problems grouped by DSA pattern
├── CREDITS.md          # Attribution
└── CONTRIBUTING.md     # How to contribute
```

**Pick your path:**

**Learning a pattern →** Start with the [pattern index](by-pattern/README.md). Pick a category (e.g., Sliding Window), work through problems in order, and read the "Key Takeaway" section of each.

**Interview prep →** Focus on the Blind 75 problems first (marked with **(B75)** in the pattern index). Pay special attention to comparison tables and "When to use" sections — interviewers love hearing you articulate trade-offs.

**Quick reference →** Navigate to `problems/[problem-name]/` for the full write-up, or check `solutions.py` for just the code.

## Patterns Covered

| Pattern | Count | | Pattern | Count |
|---------|-------|-|---------|-------|
| Arrays & Hashing | 35 | | Heap / Priority Queue | 6 |
| Two Pointers | 19 | | Backtracking | 10 |
| Sliding Window | 9 | | Graphs (BFS/DFS) | 24 |
| Stack & Monotonic Stack | 14 | | Dynamic Programming (1D) | 17 |
| Binary Search | 11 | | Dynamic Programming (2D) | 7 |
| Linked List | 19 | | Greedy | 4 |
| Trees & BST | 27 | | Intervals | 7 |
| Tries | 3 | | Bit Manipulation | 7 |
| Math & Number Theory | 4 | | Design | 1 |

**[Browse all patterns →](by-pattern/README.md)**

## Sample Problem Write-Up

Every problem follows this structure (here's a condensed example):

```
# Two Sum (LeetCode #1)

## Problem Statement
Given an array of integers and a target, return indices of two numbers that add up to target.

## Solutions

### Approach 1 — Brute Force
**Intuition:** Check every pair.
**Complexity:** Time O(n²), Space O(1)
**When to use:** Only for n < 1000 or as a warm-up explanation.

### Approach 2 — Hash Map (Optimal)
**Intuition:** For each number, check if (target - num) was already seen.
**Complexity:** Time O(n), Space O(n)
**When to use:** Default choice. Handles unsorted input in one pass.

## Approach Comparison Table
| Approach    | Time  | Space | Best For                    |
|-------------|-------|-------|-----------------------------|
| Brute Force | O(n²) | O(1)  | Tiny inputs, interview warm-up |
| Hash Map    | O(n)  | O(n)  | General case, unsorted input   |

## Key Takeaway
The "complement lookup" pattern — checking if (target - current) exists — is the
foundation for dozens of sum/pair problems.
```

## Credits

This repository builds on the foundational work of **Gregory Hogg** ([@gahogg](https://github.com/gahogg)). The original solutions can be found at [gahogg/Leetcode-Solutions](https://github.com/gahogg/Leetcode-Solutions). Gregory publishes educational DSA content on YouTube, Instagram, and TikTok — we encourage you to follow his work directly.

Our contribution is the additional solutions, trade-off analysis, complexity proofs, and decision guidance added on top of that baseline.

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on adding problems or improving existing write-ups.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <strong>If this repo helped your interview prep, consider giving it a ⭐</strong><br>
  It helps others find it too.
</p>
