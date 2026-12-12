<div align="center">

# Wading Pool

**Twelve days of Python, from the first `print()` to a playable Hangman game: my solutions to Epitech's introductory Python pool.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Shell](https://img.shields.io/badge/Shell-Bash-4EAA25?logo=gnubash&logoColor=white)
![pygame](https://img.shields.io/badge/pygame-graphics-2E8B57)
![NumPy](https://img.shields.io/badge/NumPy-used%20once-013243?logo=numpy&logoColor=white)
![Epitech](https://img.shields.io/badge/Epitech-Bachelor%202028-0075C9)

</div>

---

## Overview

The *wading pool* is the first Python pool of the first year at Epitech. Over about two weeks, each day covers one topic with a short series of exercises (`taskX.Y`) and ends with a **challenge**. It starts with the basics (shell, variables, strings), goes through control flow, data structures, functions, built-ins and file I/O, and finishes with a small project: a **Hangman game**, first in the terminal and then with `pygame`.

This repository has one folder per day. Each folder holds the Python solutions and, for the theory questions, plain-text answers (written in French).

## Features

- **Day-by-day solutions** for Day 1 to Day 12 (Day 1 is shell work, the rest is Python).
- **Small algorithms**: GCD/LCM, FizzBuzz, palindromes with recursion, Caesar cipher encode/decode, a Scrabble scorer, numbers written out in English words, word frequency counts.
- **File handling** with `try`/`except` for `FileNotFoundError` and `PermissionError`.
- **Turtle graphics**: squares, polygons, spirals and a filled Batman logo.
- **Hangman in the terminal** (Day 10) with `argparse` options for the number of penalties, the word length and a time limit.
- **Hangman with pygame** (Day 11 to 12), started on a wild-west background with a step-by-step gallows drawing.

## Curriculum at a glance

| Day | Topic | Highlights | Challenge |
|-----|-------|------------|-----------|
| [Day 1](Day1) | Shell and file system | `ls -p \| sort \| paste -sd,`, building a music library folder tree | - |
| [Day 2](Day2) | Numbers and operators | `/` vs `//`, division by zero | Smallest number divisible by every integer from 1 to *n* (LCM of 1..n) for 20, 200 and 2000 |
| [Day 3](Day3) | Strings and input | Indexing, slicing, `lower`, `replace`, `find`, f-strings, acronyms, letter frequencies | Count `cat`/`garden`/`mice`, read forwards and backwards |
| [Day 4](Day4) | Conditions and loops | Odd/even, FizzBuzz (-30 to 30), *99 Bottles of Beer*, multiples, **Caesar cipher** encode and decode | Branch on an integer and on whether a string has vowels |
| [Day 5](Day5) | Lists | Indexing, `append`, `pop`, `insert`, slicing, comprehensions, deduplication, a guest list and a meeting planner | Time how long it takes to sort 1,000,000 random integers with NumPy |
| [Day 6](Day6) | Dictionaries and booleans | Pokemon types, nested superhero records, `max` over values, truth tables | **Scrabble** word scorer |
| [Day 7](Day7) | Functions and recursion | Burger built from functions, recursive sum, palindrome check, recursive directory listing, password rules | Time `pow(42, 84)` and `pow(42, 168)` with `perf_counter` |
| [Day 8](Day8) | Built-ins and lambdas | `abs`, `min`, `max`, `pow`, `any`, `sum`, `sorted(key=...)`, `filter`, `map`, `zip`, `enumerate` | Written feedback on the week |
| [Day 9](Day9) | Arguments and files | `*args`/`**kwargs`, default arguments, error handling, reading, writing and appending files, longest word, `Counter` | Count the letters needed to write 1 to 1000 in English words |
| [Day 10](Day10) | Mini project | Terminal Hangman with `argparse` and a threaded countdown | - |
| [Day 11](Day11) | Modules | `pyjokes`, `turtle` shapes and spirals, first `pygame` stick figure | Batman logo in `turtle` |
| [Day 12](Day12) | Pygame Hangman | Word list loading, gallows drawn in stages, game loop | - |

## Tech stack

| Tool | Used for |
|------|----------|
| **Python 3** | Every exercise from Day 2 on |
| **Bash / coreutils** | Day 1 exercises |
| **`turtle`** (standard library, needs Tk) | Day 11 drawings |
| **`pygame`** | Day 11 and 12 graphical Hangman |
| **`english-words`** (1.x) | Day 10 word list (`english_words_lower_set`) |
| **`pyjokes`** | Day 11, task 1.1 |
| **`numpy`** | Day 5 challenge |

## Project structure

```text
wading-pool/
├── Day1/            # Shell: listing files, music library tree (task2.4/)
├── Day2/            # Numbers and operators + LCM challenge
├── Day3/            # Strings, slicing, input
├── Day4/            # Conditions, loops, Caesar cipher
├── Day5/            # Lists + NumPy sorting benchmark
├── Day6/            # Dictionaries, booleans, Scrabble scorer
├── Day7/            # Functions and recursion
├── Day8/            # Built-ins, lambda, map/filter/zip
├── Day9/            # *args/**kwargs, file I/O (primes.txt, zen.txt, toto.txt)
├── Day10/
│   └── game.py      # Terminal Hangman
├── Day11/
│   ├── challenge.py # Turtle Batman logo
│   └── hangman/     # First pygame sketch + background image
└── Day12/
    ├── wordlist.txt # Comma-separated word list
    └── hangman/     # Pygame Hangman (main.py + images/bg.jpg)
```

Files are named after the subject: `taskX.Y.py` is the code for exercise X.Y. A file with the same name and no extension holds the written answer to a question.

## Getting started

### Prerequisites

- Python 3
- `pip`, only for the days that use third-party packages

```bash
git clone https://github.com/mathis091/wading-pool.git
cd wading-pool
```

### Install the optional dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install "english-words<2" pygame pyjokes numpy
```

> `Day10/game.py` imports `english_words_lower_set`, which exists only in the 1.x releases of `english-words`. That is why the version is pinned.

### Run an exercise

Every exercise is a standalone script:

```bash
python3 Day2/challenge.py          # LCM of 1..20, 1..200 and 1..2000
python3 Day6/challenge.py          # Scrabble score of a word you type
python3 Day4/task3.1.py            # Caesar cipher: encrypt a message
python3 Day9/challenge.py          # Numbers 1 to 1000 written in English
python3 Day11/challenge.py         # Opens a turtle window with the Batman logo
```

## Usage

### Terminal Hangman (Day 10)

```bash
python3 Day10/game.py [--maxp N] [--lenght N] [--time SECONDS]
```

| Option | Default | Description |
|--------|---------|-------------|
| `--maxp` | `12` | Maximum number of penalties before you lose |
| `--lenght` | random | Length of the word to guess (the flag is spelled this way in the code) |
| `--time` | none | Time limit in seconds. The game ends when it runs out |

Guess one letter at a time, or the whole word. A wrong letter costs 1 penalty and a wrong word costs 5.

```bash
python3 Day10/game.py --lenght 5 --time 60
```

### Pygame Hangman (Day 11 and 12)

The scripts load their background with a relative path, so start them from the right folder:

```bash
cd Day11 && python3 hangman/main.py          # stick figure on the background
cd Day12/hangman && python3 main.py          # gallows and game window
```

## Screenshots

<p align="center">
  <img src="docs/assets/cli-hangman.png" alt="Terminal Hangman: a full game won with 10 of 12 penalties used" width="900"><br>
  <em>Day 10: a full game of the terminal Hangman (<code>--lenght 5</code>)</em>
</p>

<p align="center">
  <img src="docs/assets/turtle-challenge.png" alt="Batman logo drawn with Python turtle" width="420"><br>
  <em>Day 11 challenge: the Batman logo drawn with <code>turtle</code></em>
</p>

## Known limitations

- Several Day 9 scripts and `Day12/hangman/main.py` open files through absolute paths from the original Linux machine (`/home/admin/Documents/...`). Change the path to your local copy of `Day9/*.txt` or `Day12/wordlist.txt` before you run them.
- The Day 12 pygame Hangman is a work in progress. The window, the word selection and the staged gallows drawing are in place, but keyboard guessing is not wired up yet.
- `Day11/task3.1.py` is empty.

## Author

| | |
|---|---|
| **mathis091** | [@mathis091](https://github.com/mathis091) |

Timeline: 25 commits, from 29 September to 8 October 2025.

## Context

This is a student project from **Epitech Montpellier** (Bachelor, class of 2028), made during the introductory Python "wading pool". The exercises follow the official Epitech subjects. The repository is published for learning and portfolio purposes.
