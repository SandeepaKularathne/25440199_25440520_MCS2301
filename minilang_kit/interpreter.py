"""Interpreter for MiniLang (Task 4).

Evaluates type-correct ASTs under either static ('static') or dynamic
('dynamic') scoping. Raises RuntimeErrorML(message) for run-time errors
such as division by zero or a negative exponent in '^'.
"""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import RuntimeErrorML


@dataclass
class Closure:
    """Function value; captures defining `env` under static scoping."""
    param: str
    body: Node
    env: dict | None


def _div_toward_zero(a: int, b: int) -> int:
    if b == 0:
        raise RuntimeErrorML("division by zero")
    q = abs(a) // abs(b)
    return -q if (a < 0) ^ (b < 0) else q


def _pow_int(base: int, exp: int) -> int:
    if exp < 0:
        raise RuntimeErrorML("negative exponent in '^'")
    return base ** exp


_ARITH_CMP_OPS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": _div_toward_zero,
    "^": _pow_int,
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    "==": lambda a, b: type(a) is type(b) and a == b,
    "!=": lambda a, b: type(a) is not type(b) or a != b,
}


def evaluate(node: Node, env: dict, scope: str):
    """Evaluate `node` in `env` using `scope` ('static' or 'dynamic')."""
    if scope not in ("static", "dynamic"):
        raise RuntimeErrorML(f"invalid scoping mode '{scope}'")
    if isinstance(node, Num):
        return node.value
    if isinstance(node, Bool):
        return node.value
    if isinstance(node, Var):
        if node.name not in env:
            raise RuntimeErrorML(f"unbound variable '{node.name}'")
        return env[node.name]
    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)
    if isinstance(node, BinOp):
        return _eval_binop(node, env, scope)
    if isinstance(node, Let):
        val = evaluate(node.value, env, scope)
        return evaluate(node.body, {**env, node.name: val}, scope)
    if isinstance(node, If):
        cond = evaluate(node.cond, env, scope)
        branch = node.then_branch if cond else node.else_branch
        return evaluate(branch, env, scope)
    if isinstance(node, FunDef):
        fn = Closure(
            node.param,
            node.body,
            dict(env) if scope == "static" else None,
        )
        return evaluate(node.rest, {**env, node.name: fn}, scope)
    if isinstance(node, Call):
        fn = env.get(node.name)
        if not isinstance(fn, Closure):
            raise RuntimeErrorML(f"'{node.name}' is not a function")
        arg_val = evaluate(node.arg, env, scope)
        base_env = fn.env if scope == "static" else env
        return evaluate(fn.body, {**base_env, fn.param: arg_val}, scope)
    if isinstance(node, Neg):
        return -evaluate(node.expr, env, scope)
    raise RuntimeErrorML(f"unsupported AST node '{type(node).__name__}'")


def _eval_binop(node: BinOp, env: dict, scope: str):
    if node.op == "and":
        lv = evaluate(node.left, env, scope)
        return False if not lv else evaluate(node.right, env, scope)
    if node.op == "or":
        lv = evaluate(node.left, env, scope)
        return True if lv else evaluate(node.right, env, scope)
    fn = _ARITH_CMP_OPS.get(node.op)
    if fn is None:
        raise RuntimeErrorML(f"unknown operator '{node.op}'")
    lv = evaluate(node.left, env, scope)
    rv = evaluate(node.right, env, scope)
    return fn(lv, rv)


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
