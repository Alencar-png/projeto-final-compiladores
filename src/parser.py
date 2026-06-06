"""
Analisador Sintatico (Parser).

Implementa um parser de descida recursiva (recursive descent) que respeita a
precedencia dos operadores aritmeticos. A saida e uma AST construida com as
classes definidas em ast_nodes.py.

Gramatica reconhecida (notacao EBNF):

    program    -> statement (";" statement)* ";"?
    statement  -> IDENT "=" expr
                | expr
    expr       -> term (("+" | "-") term)*
    term       -> factor (("*" | "/") factor)*
    factor     -> "-" factor
                | "(" expr ")"
                | NUMBER
                | IDENT
"""

from lexer import Lexer, TokenType
from ast_nodes import Number, Var, BinOp, UnaryOp, Assign


class ParserError(Exception):
    """Erro lancado quando a sequencia de tokens viola a gramatica."""
    pass


class Parser:
    def __init__(self, source: str):
        self.tokens = Lexer(source).tokenize()
        self.pos = 0

    # ------------------------------------------------------------------ utils
    def _current(self):
        return self.tokens[self.pos]

    def _check(self, type_):
        return self._current().type == type_

    def _advance(self):
        tok = self.tokens[self.pos]
        self.pos += 1
        return tok

    def _expect(self, type_):
        if not self._check(type_):
            raise ParserError(
                f"Esperado {type_}, encontrado {self._current().type} "
                f"({self._current().value!r})"
            )
        return self._advance()

    # ----------------------------------------------------------------- regras
    def parse(self):
        """Ponto de entrada: analisa o programa inteiro e devolve a lista de
        statements (cada um e um no da AST)."""
        statements = []
        # Pula separadores iniciais.
        while self._check(TokenType.SEMI):
            self._advance()

        while not self._check(TokenType.EOF):
            statements.append(self._statement())
            # Consome separadores entre statements.
            if self._check(TokenType.SEMI):
                while self._check(TokenType.SEMI):
                    self._advance()
            elif not self._check(TokenType.EOF):
                raise ParserError(
                    f"Esperado ';' ou fim, encontrado {self._current().value!r}"
                )
        return statements

    def _statement(self):
        # Atribuicao: IDENT "=" expr  (com lookahead de um token).
        if self._check(TokenType.IDENT) and self.tokens[self.pos + 1].type == TokenType.ASSIGN:
            name = self._advance().value
            self._expect(TokenType.ASSIGN)
            expr = self._expr()
            return Assign(name, expr)
        # Caso contrario, e uma expressao solta.
        return self._expr()

    def _expr(self):
        node = self._term()
        while self._check(TokenType.PLUS) or self._check(TokenType.MINUS):
            op = self._advance().value
            right = self._term()
            node = BinOp(op, node, right)
        return node

    def _term(self):
        node = self._factor()
        while self._check(TokenType.STAR) or self._check(TokenType.SLASH):
            op = self._advance().value
            right = self._factor()
            node = BinOp(op, node, right)
        return node

    def _factor(self):
        # Operador unario de negacao.
        if self._check(TokenType.MINUS):
            self._advance()
            return UnaryOp("-", self._factor())

        # Parenteses.
        if self._check(TokenType.LPAREN):
            self._advance()
            node = self._expr()
            self._expect(TokenType.RPAREN)
            return node

        # Numero literal.
        if self._check(TokenType.NUMBER):
            return Number(self._advance().value)

        # Variavel.
        if self._check(TokenType.IDENT):
            return Var(self._advance().value)

        raise ParserError(
            f"Token inesperado {self._current().value!r} ({self._current().type})"
        )
