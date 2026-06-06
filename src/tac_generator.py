"""
Gerador de Codigo de Tres Enderecos (TAC) na forma de Quadruplas.

Percorre a AST (Padrao Visitor) e, para cada subexpressao, emite uma
quadrupla no formato:

        (operador, argumento1, argumento2, resultado)

Variaveis temporarias (t1, t2, ...) sao criadas para guardar resultados
intermediarios. Por exemplo, a expressao:

        a = b + c * d

gera:

        (*, c, d, t1)
        (+, b, t1, t2)
        (=, t2, _, a)
"""

from dataclasses import dataclass

from parser import Parser
from ast_nodes import Number, Var, BinOp, UnaryOp, Assign


@dataclass
class Quadruple:
    """Uma instrucao de tres enderecos: op arg1 arg2 -> result."""
    op: str
    arg1: str
    arg2: str
    result: str

    def as_tac(self):
        """Converte a quadrupla para a notacao textual de TAC."""
        if self.op == "=":
            return f"{self.result} = {self.arg1}"
        if self.op == "uminus":
            return f"{self.result} = -{self.arg1}"
        return f"{self.result} = {self.arg1} {self.op} {self.arg2}"


class TACGenerator:
    """
    Implementa o Padrao Visitor sobre a AST para gerar as quadruplas.

    Atributos:
        quads: lista (acumulador) de Quadruple geradas.
        temp_count: contador para nomear temporarios (t1, t2, ...).
    """

    def __init__(self):
        self.quads = []
        self.temp_count = 0

    def _new_temp(self):
        """Cria e devolve o nome de um novo temporario."""
        self.temp_count += 1
        return f"t{self.temp_count}"

    def _emit(self, op, arg1, arg2, result):
        """Adiciona uma quadrupla ao acumulador."""
        self.quads.append(Quadruple(op, arg1, arg2, result))

    # ------------------------------------------------------------- visitor
    def generate(self, statements):
        """Gera quadruplas para uma lista de statements (AST)."""
        for stmt in statements:
            self._visit(stmt)
        return self.quads

    def _visit(self, node):
        """Despacha para o metodo de visita adequado ao tipo do no."""
        method = getattr(self, f"_visit_{type(node).__name__}")
        return method(node)

    def _visit_Number(self, node: Number):
        # Um literal nao gera quadrupla; ele e usado diretamente como argumento.
        return node.value

    def _visit_Var(self, node: Var):
        # Uma variavel tambem e usada diretamente como argumento.
        return node.name

    def _visit_BinOp(self, node: BinOp):
        left = self._visit(node.left)
        right = self._visit(node.right)
        temp = self._new_temp()
        self._emit(node.op, left, right, temp)
        return temp

    def _visit_UnaryOp(self, node: UnaryOp):
        operand = self._visit(node.operand)
        temp = self._new_temp()
        self._emit("uminus", operand, "_", temp)
        return temp

    def _visit_Assign(self, node: Assign):
        value = self._visit(node.expr)
        self._emit("=", value, "_", node.name)
        return node.name


# --------------------------------------------------------------------------
# Funcoes utilitarias de alto nivel.
# --------------------------------------------------------------------------
def compile_to_tac(source: str):
    """Recebe codigo-fonte e devolve a lista de quadruplas geradas."""
    ast = Parser(source).parse()
    return TACGenerator().generate(ast)


def format_quadruples_table(quads):
    """Formata as quadruplas como uma tabela alinhada (string)."""
    header = ("#", "OP", "ARG1", "ARG2", "RESULT")
    rows = [
        (str(i), q.op, q.arg1, q.arg2, q.result)
        for i, q in enumerate(quads)
    ]
    all_rows = [header] + rows
    widths = [max(len(r[c]) for r in all_rows) for c in range(5)]

    def fmt(row):
        return " | ".join(cell.ljust(widths[c]) for c, cell in enumerate(row))

    sep = "-+-".join("-" * w for w in widths)
    lines = [fmt(header), sep] + [fmt(r) for r in rows]
    return "\n".join(lines)


def format_tac_listing(quads):
    """Formata as quadruplas como uma listagem de TAC textual (string)."""
    return "\n".join(f"{i:>3}: {q.as_tac()}" for i, q in enumerate(quads))
