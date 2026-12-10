"""Recursive-descent parser for MiniLang (Task 2).

Implements one parse method per nonterminal of grammar.ebnf.
Left-recursive rules (OrExpr, AndExpr, AddExpr, MulExpr, PowExpr) are
rewritten as iterative loops to enforce left-associativity without
infinite recursion.
"""
from collections.abc import Callable

from .ast_nodes import BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Not, Num, Var
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    def _parse_left_binop(
        self,
        kind: str,
        ops: tuple[str, ...],
        sub_rule: Callable[[], Node],
    ) -> Node:
        """Parse a left-associative binary operator chain via iteration."""
        node = sub_rule()
        while any(self.check(kind, op) for op in ops):
            op = self.advance().value
            node = BinOp(op, node, sub_rule())
        return node

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        if self.match("KEYWORD", "let"):
            if self.match("KEYWORD", "fun"):
                name = self.expect("IDENT").value
                self.expect("OP", "(")
                param = self.expect("IDENT").value
                self.expect("OP", ")")
                self.expect("OP", "=")
                body = self.parse_expr()
                self.expect("KEYWORD", "in")
                rest = self.parse_expr()
                return FunDef(name, param, body, rest)
            name = self.expect("IDENT").value
            self.expect("OP", "=")
            value = self.parse_expr()
            self.expect("KEYWORD", "in")
            body = self.parse_expr()
            return Let(name, value, body)
        if self.match("KEYWORD", "if"):
            cond = self.parse_expr()
            self.expect("KEYWORD", "then")
            then_branch = self.parse_expr()
            self.expect("KEYWORD", "else")
            else_branch = self.parse_expr()
            return If(cond, then_branch, else_branch)
        return self.parse_or()

    def parse_or(self) -> Node:
        return self._parse_left_binop("KEYWORD", ("or",), self.parse_and)

    def parse_and(self) -> Node:
        return self._parse_left_binop("KEYWORD", ("and",), self.parse_not)

    def parse_not(self) -> Node:
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_cmp()

    def parse_cmp(self) -> Node:
        node = self.parse_add()
        for op in ("<", "==", "<=", "!="):
            if self.match("OP", op):
                return BinOp(op, node, self.parse_add())
        return node

    def parse_add(self) -> Node:
        return self._parse_left_binop("OP", ("+", "-"), self.parse_mul)

    def parse_mul(self) -> Node:
        return self._parse_left_binop("OP", ("*", "/"), self.parse_neg)

    def parse_neg(self) -> Node:
        if self.match("OP", "-"):
            return Neg(self.parse_neg())
        return self.parse_pow()

    def parse_pow(self) -> Node:
        # Variant d1=9 (odd): '^' is left-associative.
        return self._parse_left_binop("OP", ("^",), self.parse_primary)

    def parse_primary(self) -> Node:
        if self.check("INT"):
            return Num(int(self.advance().value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.check("IDENT"):
            name = self.advance().value
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(name, arg)
            return Var(name)
        if self.match("OP", "("):
            expr = self.parse_expr()
            self.expect("OP", ")")
            return expr
        tok = self.peek()
        raise ParseError(tok.line, tok.col, "expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
