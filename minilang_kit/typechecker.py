"""Type checker for MiniLang (Task 3).

Follows the attribute grammar:
  - Inherited attribute: `env` mapping variable/function names to types
  - Synthesised attribute: returned expression type (`int` or `bool`)
Raises TypeCheckError(message) on type errors.
"""
from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

_INT_ARITH_OPS = frozenset({"+", "-", "*", "/", "^"})
_INT_CMP_OPS = frozenset({"<", "<=", "=="})
_BOOL_LOGIC_OPS = frozenset({"and", "or"})


def type_of(node: Node, env: dict[str, str]) -> str:
    """Synthesise the type of `node` under inherited environment `env`."""
    if isinstance(node, Num):
        return INT
    if isinstance(node, Bool):
        return BOOL
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        if env[node.name] == FUN:
            raise TypeCheckError(f"function '{node.name}' cannot be used as a value")
        return env[node.name]
    if isinstance(node, Not):
        t = type_of(node.expr, env)
        if t != BOOL:
            raise TypeCheckError(f"operator 'not' expects bool, got {t}")
        return BOOL
    if isinstance(node, BinOp):
        return _type_binop(node, env)
    if isinstance(node, Let):
        t_val = type_of(node.value, env)
        return type_of(node.body, {**env, node.name: t_val})
    if isinstance(node, If):
        t_cond = type_of(node.cond, env)
        if t_cond != BOOL:
            raise TypeCheckError(f"'if' condition must be bool, got {t_cond}")
        t_then = type_of(node.then_branch, env)
        t_else = type_of(node.else_branch, env)
        if t_then != t_else:
            raise TypeCheckError(
                f"'if' branches must have the same type, got {t_then} and {t_else}"
            )
        return t_then
    if isinstance(node, FunDef):
        # Functions take one int parameter, return int, and are not recursive.
        t_body = type_of(node.body, {**env, node.param: INT})
        if t_body != INT:
            raise TypeCheckError(
                f"function '{node.name}' body must return int, got {t_body}"
            )
        return type_of(node.rest, {**env, node.name: FUN})
    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        if env[node.name] != FUN:
            raise TypeCheckError(f"'{node.name}' is not a function")
        t_arg = type_of(node.arg, env)
        if t_arg != INT:
            raise TypeCheckError(
                f"function '{node.name}' expects int argument, got {t_arg}"
            )
        return INT
    if isinstance(node, Neg):
        t = type_of(node.expr, env)
        if t != INT:
            raise TypeCheckError(f"unary '-' expects int, got {t}")
        return INT
    raise TypeCheckError(f"unsupported expression '{type(node).__name__}'")


def _type_binop(node: BinOp, env: dict[str, str]) -> str:
    lt = type_of(node.left, env)
    rt = type_of(node.right, env)
    op = node.op
    if op in _INT_ARITH_OPS:
        if lt != INT or rt != INT:
            raise TypeCheckError(
                f"operator '{op}' expects int and int, got {lt} and {rt}"
            )
        return INT
    if op in _INT_CMP_OPS:
        if lt != INT or rt != INT:
            raise TypeCheckError(
                f"operator '{op}' expects int and int, got {lt} and {rt}"
            )
        return BOOL
    if op == "!=":
        # Variant d1=9: != takes two ints or two bools -> bool.
        if lt not in (INT, BOOL) or lt != rt:
            raise TypeCheckError(
                f"operator '!=' expects two ints or two bools, got {lt} and {rt}"
            )
        return BOOL
    if op in _BOOL_LOGIC_OPS:
        if lt != BOOL or rt != BOOL:
            raise TypeCheckError(
                f"operator '{op}' expects bool and bool, got {lt} and {rt}"
            )
        return BOOL
    raise TypeCheckError(f"unknown operator '{op}'")


def check(node: Node) -> str:
    return type_of(node, {})
