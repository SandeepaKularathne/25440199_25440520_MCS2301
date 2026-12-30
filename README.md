# MiniLang - MCS2301 Group Assignment (`25440199_25440520_MCS2301`)

Implementation of **MiniLang** in Python 3 (standard library only).

## Group Members

| Index No. | Name | Email | Variant Digit | Lead Responsibility |
|---|---|---|---|---|
| `25440199` | B. M. S Kularathne | `malshansandeepa2000@gmail.com` | `d1 = 9` | Core grammar/parser/checker/interpreter, left-associative `^`, `<=` and `!=` |
| `25440520` | S. A. D. S. Sanjana | `sanjanasolangaarachchi@gmail.com` | `d2 = 0` | Unary minus `-e` (grammar, parser, type checker, interpreter, tests) |

## Variant Summary (`d1 = 9`, `d2 = 0`)

- **Rule 1 (`d1 = 9`, odd)**: `^` is **left-associative** (`2 ^ 3 ^ 2 = 64`).
- **Rule 2, Construct A (`d1 = 9`)**: Comparisons `<=` (`int × int -> bool`) and `!=` (`int × int -> bool` or `bool × bool -> bool`), same precedence as `<` and `==`, non-associative.
- **Rule 2, Construct B (`d2 = 0`)**: Unary minus `-e` (`int -> int`), binds tighter than `*` and `/` and looser than `^`.

## Video Demonstration

- YouTube (Unlisted): https://youtu.be/6XerjGYW5Gc?si=BHMWH_DPG6PCggOF

## Requirements

- Python 3.10 or later (standard library only; no build step required).

## CLI Usage

```sh
python minilang.py ast FILE
python minilang.py check FILE
python minilang.py run FILE --scope=static
python minilang.py run FILE --scope=dynamic
```

## Running Tests

Run the full test suite and regenerate `results.txt`:

```sh
python run_tests.py
```

Run individual public tests:

```sh
python minilang.py ast tests/public/01_arithmetic.ml
python minilang.py check tests/public/01_arithmetic.ml
python minilang.py run tests/public/01_arithmetic.ml --scope=static
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

python minilang.py ast tests/public/02_let_if.ml
python minilang.py check tests/public/02_let_if.ml
python minilang.py run tests/public/02_let_if.ml --scope=static
python minilang.py run tests/public/02_let_if.ml --scope=dynamic

python minilang.py ast tests/public/03_scoping.ml
python minilang.py check tests/public/03_scoping.ml
python minilang.py run tests/public/03_scoping.ml --scope=static
python minilang.py run tests/public/03_scoping.ml --scope=dynamic

python minilang.py ast tests/public/04_type_error.ml
python minilang.py check tests/public/04_type_error.ml

python minilang.py ast tests/public/05_parse_error.ml
```

Run individual group tests (`tests/06_*.ml` through `tests/16_*.ml`):

```sh
python minilang.py ast tests/06_pow_left_assoc.ml
python minilang.py check tests/06_pow_left_assoc.ml
python minilang.py run tests/06_pow_left_assoc.ml --scope=static
python minilang.py run tests/06_pow_left_assoc.ml --scope=dynamic

python minilang.py ast tests/07_cmp_le_neq.ml
python minilang.py check tests/07_cmp_le_neq.ml
python minilang.py run tests/07_cmp_le_neq.ml --scope=static
python minilang.py run tests/07_cmp_le_neq.ml --scope=dynamic

python minilang.py ast tests/08_scoping_threshold.ml
python minilang.py check tests/08_scoping_threshold.ml
python minilang.py run tests/08_scoping_threshold.ml --scope=static
python minilang.py run tests/08_scoping_threshold.ml --scope=dynamic

python minilang.py ast tests/09_type_error_neq_mix.ml
python minilang.py check tests/09_type_error_neq_mix.ml

python minilang.py ast tests/10_parse_error_cmp_assoc.ml

python minilang.py ast tests/11_unary_minus.ml
python minilang.py check tests/11_unary_minus.ml
python minilang.py run tests/11_unary_minus.ml --scope=static
python minilang.py run tests/11_unary_minus.ml --scope=dynamic

python minilang.py ast tests/12_scoping_multiplier.ml
python minilang.py check tests/12_scoping_multiplier.ml
python minilang.py run tests/12_scoping_multiplier.ml --scope=static
python minilang.py run tests/12_scoping_multiplier.ml --scope=dynamic

python minilang.py ast tests/13_runtime_div_zero.ml
python minilang.py check tests/13_runtime_div_zero.ml
python minilang.py run tests/13_runtime_div_zero.ml --scope=static
python minilang.py run tests/13_runtime_div_zero.ml --scope=dynamic

python minilang.py ast tests/14_type_error_neg_bool.ml
python minilang.py check tests/14_type_error_neg_bool.ml

python minilang.py ast tests/15_parse_error_fun_paren.ml

python minilang.py ast tests/16_type_error_dynamic_scope.ml
python minilang.py check tests/16_type_error_dynamic_scope.ml
python minilang.py run tests/16_type_error_dynamic_scope.ml --scope=static
python minilang.py run tests/16_type_error_dynamic_scope.ml --scope=dynamic
```
