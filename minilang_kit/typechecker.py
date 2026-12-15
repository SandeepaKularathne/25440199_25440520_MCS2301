"""Type checker for MiniLang (Task 3).

Follows the attribute grammar:
  - Inherited attribute: `env` mapping variable/function names to types
  - Synthesised attribute: returned expression type (`int` or `bool`)
Raises TypeCheckError(message) on type errors.

Under dynamic scoping a function body's free variables are resolved in the
caller's environment, so the body is checked again at every call, under the
caller's env (see DynFun and the Call case).
"""
from dataclasses import dataclass

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

_INT_ARITH_OPS = frozenset({"+", "-", "*", "/", "^"})
_INT_CMP_OPS = frozenset({"<", "<=", "=="})
_BOOL_LOGIC_OPS = frozenset({"and", "or"})


@dataclass(frozen=True)
class DynFun:
    """Type of a function under dynamic scoping: int -> int, plus the
    parameter and body so the body can be checked at each call site."""
    param: str
    body: Node


def _is_fun(t) -> bool:
    return t == FUN or isinstance(t, DynFun)


def type_of(node: Node, env: dict, scope: str = "static",
            active: frozenset = frozenset()) -> str:
    """Synthesise the type of `node` under inherited environment `env`.

    `active` holds the functions whose bodies are being checked at a call,
    so a dynamic-scoping call cycle is reported instead of looping forever.
    """
    def sub(n: Node, e: dict) -> str:
        return type_of(n, e, scope, active)

    if isinstance(node, Num):
        return INT
    if isinstance(node, Bool):
        return BOOL
    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"undeclared variable '{node.name}'")
        if _is_fun(env[node.name]):
            raise TypeCheckError(f"function '{node.name}' cannot be used as a value")
        return env[node.name]
    if isinstance(node, Not):
        t = sub(node.expr, env)
        if t != BOOL:
            raise TypeCheckError(f"operator 'not' expects bool, got {t}")
        return BOOL
    if isinstance(node, BinOp):
        return _type_binop(node, env, sub)
    if isinstance(node, Let):
        t_val = sub(node.value, env)
        return sub(node.body, {**env, node.name: t_val})
    if isinstance(node, If):
        t_cond = sub(node.cond, env)
        if t_cond != BOOL:
            raise TypeCheckError(f"'if' condition must be bool, got {t_cond}")
        t_then = sub(node.then_branch, env)
        t_else = sub(node.else_branch, env)
        if t_then != t_else:
            raise TypeCheckError(
                f"'if' branches must have the same type, got {t_then} and {t_else}"
            )
        return t_then
    if isinstance(node, FunDef):
        # Functions take one int parameter, return int, and are not recursive.
        t_body = sub(node.body, {**env, node.param: INT})
        if t_body != INT:
            raise TypeCheckError(
                f"function '{node.name}' body must return int, got {t_body}"
            )
        if scope == "dynamic":
            # Free variables are bound at the call, so the body is checked
            # again there (Call case) under the caller's environment.
            return sub(node.rest, {**env, node.name: DynFun(node.param, node.body)})
        return sub(node.rest, {**env, node.name: FUN})
    if isinstance(node, Call):
        if node.name not in env:
            raise TypeCheckError(f"undeclared function '{node.name}'")
        fn = env[node.name]
        if not _is_fun(fn):
            raise TypeCheckError(f"'{node.name}' is not a function")
        t_arg = sub(node.arg, env)
        if t_arg != INT:
            raise TypeCheckError(
                f"function '{node.name}' expects int argument, got {t_arg}"
            )
        if isinstance(fn, DynFun):
            if node.name in active:
                raise TypeCheckError(
                    f"function '{node.name}' calls itself under dynamic scoping"
                )
            t_body = type_of(fn.body, {**env, fn.param: INT}, scope,
                             active | {node.name})
            if t_body != INT:
                raise TypeCheckError(
                    f"function '{node.name}' body must return int at this call"
                    f" under dynamic scoping, got {t_body}"
                )
        return INT
    if isinstance(node, Neg):
        t = sub(node.expr, env)
        if t != INT:
            raise TypeCheckError(f"unary '-' expects int, got {t}")
        return INT
    raise TypeCheckError(f"unsupported expression '{type(node).__name__}'")


def _type_binop(node: BinOp, env: dict, sub) -> str:
    lt = sub(node.left, env)
    rt = sub(node.right, env)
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


def check(node: Node, scope: str = "static") -> str:
    return type_of(node, {}, scope)
