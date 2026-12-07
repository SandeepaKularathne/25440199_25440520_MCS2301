# MiniLang — MCS2301 Group Assignment (`25440199_25440520_MCS2301`)

Implementation of **MiniLang** in Python 3 (standard library only).

## Group Members

| Index No. | Name | Email | Variant Digit | Lead Responsibility |
|---|---|---|---|---|
| `25440199` | BMS Kularathne | `malshansandeepa2000@gmail.com` | `d1 = 9` | Core grammar/parser/checker/interpreter, left-associative `^`, `<=` and `!=` |
| `25440520` | Sanjana Solanga arachchi | _TBD_ | `d2 = 0` | Unary minus `-e` (grammar, parser, type checker, interpreter, tests) |

## Variant Summary (`d1 = 9`, `d2 = 0`)

- **Rule 1 (`d1 = 9`, odd)**: `^` is **left-associative** (`2 ^ 3 ^ 2 = 64`).
- **Rule 2, Construct A (`d1 = 9`)**: Comparisons `<=` (`int × int -> bool`) and `!=` (`int × int -> bool` or `bool × bool -> bool`), same precedence as `<` and `==`, non-associative.
- **Rule 2, Construct B (`d2 = 0`)**: Unary minus `-e` (`int -> int`), binds tighter than `*` and `/` and looser than `^`. _(Pending partner commits)_

## Video Demonstration

- YouTube (Unlisted): _TBD (to be added before `final` tag)_

## Requirements

- Python 3.10 or later (standard library only; no build step required).

## CLI Usage

```sh
python3 minilang.py ast FILE
python3 minilang.py check FILE
python3 minilang.py run FILE --scope=static
python3 minilang.py run FILE --scope=dynamic
```

## Running Tests

Run the full test suite and regenerate `results.txt`:

```sh
python3 run_tests.py
```

Run individual public tests:

```sh
python3 minilang.py ast tests/public/01_arithmetic.ml
python3 minilang.py check tests/public/01_arithmetic.ml
python3 minilang.py run tests/public/01_arithmetic.ml --scope=static
python3 minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

python3 minilang.py ast tests/public/02_let_if.ml
python3 minilang.py check tests/public/02_let_if.ml
python3 minilang.py run tests/public/02_let_if.ml --scope=static
python3 minilang.py run tests/public/02_let_if.ml --scope=dynamic

python3 minilang.py ast tests/public/03_scoping.ml
python3 minilang.py check tests/public/03_scoping.ml
python3 minilang.py run tests/public/03_scoping.ml --scope=static
python3 minilang.py run tests/public/03_scoping.ml --scope=dynamic

python3 minilang.py ast tests/public/04_type_error.ml
python3 minilang.py check tests/public/04_type_error.ml

python3 minilang.py ast tests/public/05_parse_error.ml
```
