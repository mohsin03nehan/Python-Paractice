# Python-Paractice

My daily Python practice repository. One new topic is added every day —
small, clean and tested programs that build up from the basics to
advanced Python, step by step.

## How to run

Run any day's program directly:

```bash
python day01_variables_and_data_types.py
```

Run all tests (Python's built-in `unittest`, no extra packages needed):

```bash
python -m unittest discover -s tests -v
```

## Topics covered

| Day | Topic | File |
|-----|-------|------|
| 1 | Variables and Data Types | `day01_variables_and_data_types.py` |
| 2 | Operators | `day02_operators.py` |
| 3 | Strings | `day03_strings.py` |
| 4 | Conditionals | `day04_conditionals.py` |
| 5 | Loops | `day05_loops.py` |
| 6 | Lists | `day06_lists.py` |
| 7 | Tuples and Sets | `day07_tuples_and_sets.py` |
| 8 | Dictionaries | `day08_dictionaries.py` |
| 9 | Functions | `day09_functions.py` |
| 10 | String Methods | `day10_string_methods.py` |
| 11 | List Comprehensions | `day11_list_comprehensions.py` |
| 12 | Error Handling (try/except) | `day12_error_handling.py` |
| 13 | File Handling | `day13_file_handling.py` |
| 14 | Modules and Imports | `day14_modules_and_imports.py` |
| 15 | Classes and Objects (OOP) | `day15_classes_and_objects.py` |
| 16 | Inheritance | `day16_inheritance.py` |
| 17 | Dunder Methods | `day17_dunder_methods.py` |
| 18 | Generators | `day18_generators.py` |
| 19 | Decorators | `day19_decorators.py` |
| 20 | Lambda and Built-in Functions | `day20_lambda_and_built_in_functions.py` |
| 21 | Regular Expressions | `day21_regular_expressions.py` |
| 22 | Dates and Time | `day22_dates_and_time.py` |

See [PROGRESS.md](PROGRESS.md) for the day-by-day log.

## Repository structure

```text
Python-Paractice/
├── day01_variables_and_data_types.py   # Day 1 program
├── day02_operators.py                  # Day 2 program
├── day03_strings.py                    # Day 3 program
├── day04_conditionals.py               # Day 4 program
├── day05_loops.py                        # Day 5 program
├── day06_lists.py                        # Day 6 program
├── day07_tuples_and_sets.py              # Day 7 program
├── day08_dictionaries.py                 # Day 8 program
├── day09_functions.py                    # Day 9 program
├── day10_string_methods.py               # Day 10 program
├── day11_list_comprehensions.py        # Day 11 program
├── day12_error_handling.py             # Day 12 program
├── day13_file_handling.py              # Day 13 program
├── day14_modules_and_imports.py        # Day 14 program
├── day15_classes_and_objects.py        # Day 15 program
├── day16_inheritance.py                # Day 16 program
├── day17_dunder_methods.py             # Day 17 program
├── day18_generators.py                 # Day 18 program
├── day19_decorators.py                 # Day 19 program
├── day20_lambda_and_built_in_functions.py  # Day 20 program
├── day21_regular_expressions.py        # Day 21 program
├── day22_dates_and_time.py             # Day 22 program
├── tests/                              # unittest test for every day
│   ├── test_day01_variables_and_data_types.py
│   ├── test_day02_operators.py
│   ├── test_day03_strings.py
│   ├── test_day04_conditionals.py
│   ├── test_day05_loops.py
│   ├── test_day06_lists.py
│   ├── test_day07_tuples_and_sets.py
│   ├── test_day08_dictionaries.py
│   ├── test_day09_functions.py
│   ├── test_day10_string_methods.py
│   ├── test_day11_list_comprehensions.py
│   ├── test_day12_error_handling.py
│   ├── test_day13_file_handling.py
│   ├── test_day14_modules_and_imports.py
│   ├── test_day15_classes_and_objects.py
│   ├── test_day16_inheritance.py
│   ├── test_day17_dunder_methods.py
│   ├── test_day18_generators.py
│   ├── test_day19_decorators.py
│   ├── test_day20_lambda_and_built_in_functions.py
│   ├── test_day21_regular_expressions.py
│   └── test_day22_dates_and_time.py
├── PROGRESS.md                         # Daily progress log
└── README.md
```

## Rules I follow here

- One topic per day, in a logical learning order
- Every program is tested before it is committed
- Only Python's standard library — no unnecessary dependencies
- No secrets or `.env` files are ever committed
