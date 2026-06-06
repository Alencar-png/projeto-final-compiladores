"""
Nos da Arvore Sintatica Abstrata (AST).

Cada classe representa um tipo de construcao da linguagem de entrada. O
analisador sintatico (parser) constroi uma arvore com essas classes, e o
gerador de codigo a percorre para produzir as quadruplas.
"""

from dataclasses import dataclass
from typing import Union


@dataclass
class Number:
    """Literal numerico, ex.: 42 ou 3.14."""
    value: str


@dataclass
class Var:
    """Referencia a uma variavel, ex.: x."""
    name: str


@dataclass
class BinOp:
    """Operacao binaria: left OP right (ex.: a + b)."""
    op: str            # "+", "-", "*", "/"
    left: "Node"
    right: "Node"


@dataclass
class UnaryOp:
    """Operacao unaria, ex.: -x."""
    op: str            # "-"
    operand: "Node"


@dataclass
class Assign:
    """Atribuicao: name = expr (ex.: total = a + b)."""
    name: str
    expr: "Node"


# Alias usado nas anotacoes de tipo dos nos.
Node = Union[Number, Var, BinOp, UnaryOp, Assign]
