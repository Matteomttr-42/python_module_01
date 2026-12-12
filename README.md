*This project has been created as part of the curriculum by `mamatter`.*

# Code Cultivation

**Object-Oriented Garden Systems**

## Description

Code Cultivation is a Python project (version 3.2). It builds on the
fundamentals learned in *Growing Code* and introduces Object-Oriented
Programming (OOP). The goal is to build a digital garden management system,
step by step. Each exercise improves the work of the previous one.

The project is made of seven exercises (0 to 6). It starts with the basic
structure of a Python program. Then it moves to classes, constructors,
encapsulation, inheritance, and nested classes.

## Requirements

- Python 3.10 or higher
- `flake8` (code style linter)
- `mypy` (static type checker, required for all exercises)

Install the tools with:

```bash
pip install flake8 mypy
```

## Project Structure

```
.
├── README.md
├── ex0/
│   └── ft_garden_intro.py
├── ex1/
│   └── ft_garden_data.py
├── ex2/
│   └── ft_plant_growth.py
├── ex3/
│   └── ft_plant_factory.py
├── ex4/
│   └── ft_garden_security.py
├── ex5/
│   └── ft_plant_types.py
└── ex6/
    └── ft_garden_analytics.py
```

## Exercises Overview

| Ex. | File | Concept Practiced | Authorized |
|-----|------|-------------------|------------|
| 0 | `ft_garden_intro.py` | Program entry point (`if __name__ == "__main__":`), variables, shebang line | `print()` |
| 1 | `ft_garden_data.py` | Classes, instances, attributes, methods (`show()`) | `print()` |
| 2 | `ft_plant_growth.py` | Methods that change an object's state (`grow()`, `age()`) | `print()`, `range()`, `round()` |
| 3 | `ft_plant_factory.py` | Constructors (`__init__`), creating objects with initial values | `print()`, `range()`, `round()` |
| 4 | `ft_garden_security.py` | Encapsulation, protected attributes, getters and setters, validation | `print()`, `range()`, `round()` |
| 5 | `ft_plant_types.py` | Inheritance, method overriding, `super()` | `super()`, `print()`, `range()`, `round()` |
| 6 | `ft_garden_analytics.py` | Static methods, class methods, nested classes, inheritance chains | `super()`, `print()`, `range()`, `round()`, `staticmethod()`, `classmethod()` |

## Usage

Run each exercise from its own directory. For example:

```bash
cd ex0
python3 ft_garden_intro.py
```

Some exercises reuse the `Plant` class from the previous one. Each file must
still work on its own.

## Coding Standards

- Python 3.10+ only.
- The code must respect the `flake8` standards.
- All functions and methods must have type hints, checked with `mypy`.
- Each exercise is in its own file and its own directory.
- Naming conventions: classes in `PascalCase`, functions and variables in
  `snake_case`.
- `if __name__ == "__main__":` blocks are allowed for testing.
- No input validation is required unless the subject says so (exercise 4).
- The programs must always run without errors.

## Checking Your Work

Run the linter on all files:

```bash
flake8 .
```

Run the type checker on all files:

```bash
mypy --strict .
```

## Resources

- [Python tutorial: Classes](https://docs.python.org/3/tutorial/classes.html)
- [Python data model](https://docs.python.org/3/reference/datamodel.html)
- [`__main__` — top-level code environment](https://docs.python.org/3/library/__main__.html)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 484 – Type Hints](https://peps.python.org/pep-0484/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI was used as a learning assistant only, for explanations and examples of
concepts. All code was written, tested, and reviewed by the author, who is
able to explain every line during the evaluation.

## Author

[Matteomttr](github.com/Matteomttr) – `mamatter`
