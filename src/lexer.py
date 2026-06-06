"""
Analisador Lexico (Lexer).

Responsavel pela primeira fase de um compilador: transformar a string de
entrada (codigo-fonte) em uma sequencia de tokens. Cada token e a menor
unidade com significado (numeros, identificadores, operadores, etc.).
"""

from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Tipos de token reconhecidos pela linguagem de entrada.
# ---------------------------------------------------------------------------
class TokenType:
    NUMBER = "NUMBER"     # 10, 3.14
    IDENT = "IDENT"       # x, total, _var
    PLUS = "PLUS"         # +
    MINUS = "MINUS"       # -
    STAR = "STAR"         # *
    SLASH = "SLASH"       # /
    LPAREN = "LPAREN"     # (
    RPAREN = "RPAREN"     # )
    ASSIGN = "ASSIGN"     # =
    SEMI = "SEMI"         # ;
    EOF = "EOF"           # fim da entrada


@dataclass
class Token:
    """Representa um token com seu tipo, valor textual e posicao na origem."""
    type: str
    value: str
    pos: int

    def __repr__(self):
        return f"Token({self.type}, {self.value!r})"


class LexerError(Exception):
    """Erro lancado quando um caractere invalido e encontrado."""
    pass


# Operadores e simbolos de um unico caractere.
_SINGLE_CHAR = {
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.STAR,
    "/": TokenType.SLASH,
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "=": TokenType.ASSIGN,
    ";": TokenType.SEMI,
}


class Lexer:
    """
    Percorre a string de entrada caractere a caractere e produz tokens.

    Uso:
        tokens = Lexer("a = b + 2").tokenize()
    """

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.length = len(source)

    def _peek(self):
        """Retorna o caractere atual sem avancar, ou None no fim."""
        if self.pos < self.length:
            return self.source[self.pos]
        return None

    def _advance(self):
        """Consome e retorna o caractere atual."""
        ch = self.source[self.pos]
        self.pos += 1
        return ch

    def _read_number(self):
        """Le um numero inteiro ou decimal a partir da posicao atual."""
        start = self.pos
        seen_dot = False
        while self._peek() is not None and (self._peek().isdigit() or self._peek() == "."):
            if self._peek() == ".":
                if seen_dot:
                    break  # um segundo ponto encerra o numero
                seen_dot = True
            self._advance()
        return Token(TokenType.NUMBER, self.source[start:self.pos], start)

    def _read_ident(self):
        """Le um identificador (variavel) a partir da posicao atual."""
        start = self.pos
        while self._peek() is not None and (self._peek().isalnum() or self._peek() == "_"):
            self._advance()
        return Token(TokenType.IDENT, self.source[start:self.pos], start)

    def tokenize(self):
        """Executa a analise lexica completa e devolve a lista de tokens."""
        tokens = []
        while self.pos < self.length:
            ch = self._peek()

            # Ignora espacos em branco e quebras de linha.
            if ch.isspace():
                self._advance()
                continue

            # Numeros.
            if ch.isdigit() or (ch == "." and self._lookahead_is_digit()):
                tokens.append(self._read_number())
                continue

            # Identificadores (devem comecar com letra ou underscore).
            if ch.isalpha() or ch == "_":
                tokens.append(self._read_ident())
                continue

            # Operadores e simbolos de um caractere.
            if ch in _SINGLE_CHAR:
                start = self.pos
                self._advance()
                tokens.append(Token(_SINGLE_CHAR[ch], ch, start))
                continue

            raise LexerError(f"Caractere invalido {ch!r} na posicao {self.pos}")

        tokens.append(Token(TokenType.EOF, "", self.pos))
        return tokens

    def _lookahead_is_digit(self):
        """Verifica se o proximo caractere e um digito (para numeros como .5)."""
        nxt = self.pos + 1
        return nxt < self.length and self.source[nxt].isdigit()
