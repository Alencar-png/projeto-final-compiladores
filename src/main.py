"""
Ponto de entrada do Gerador de TAC (Codigo de Tres Enderecos).

Modos de uso:

    # 1) Compilar um arquivo de entrada:
    python src/main.py exemplos/entrada1.txt

    # 2) Compilar uma expressao passada inline:
    python src/main.py -e "a = b + c * d"

    # 3) Modo interativo (digite expressoes e veja o TAC):
    python src/main.py

    # 4) Rodar a bateria de casos de teste embutida (demonstracao):
    python src/main.py --demo
"""

import sys

from parser import ParserError
from lexer import LexerError
from tac_generator import (
    compile_to_tac,
    format_quadruples_table,
    format_tac_listing,
)


DEMO_CASES = [
    "a = b + c * d",
    "x = (a + b) * (c - d)",
    "resultado = -a + b * 2",
    "y = a / b / c",
    "total = preco * quantidade - desconto",
]


def process(source: str, titulo: str = None):
    """Compila a fonte e imprime as quadruplas e a listagem TAC."""
    if titulo:
        print("=" * 60)
        print(f"ENTRADA: {titulo}")
        print("=" * 60)
    try:
        quads = compile_to_tac(source)
    except (ParserError, LexerError) as exc:
        print(f"[ERRO] {exc}")
        return
    print("\n-- Quadruplas (op, arg1, arg2, result) --")
    print(format_quadruples_table(quads))
    print("\n-- Codigo de Tres Enderecos (TAC) --")
    print(format_tac_listing(quads))
    print()


def run_demo():
    """Executa todos os casos de demonstracao."""
    for case in DEMO_CASES:
        process(case, titulo=case)


def run_file(path: str):
    """Compila o conteudo de um arquivo (statements separados por ';' ou linha)."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    process(source, titulo=path)


def run_interactive():
    """Le expressoes do usuario ate EOF/sair."""
    print("Gerador de TAC - modo interativo.")
    print("Digite uma expressao (ou 'sair' para encerrar).")
    while True:
        try:
            line = input(">>> ")
        except EOFError:
            print()
            break
        if line.strip().lower() in ("sair", "exit", "quit"):
            break
        if not line.strip():
            continue
        process(line)


def main(argv):
    if not argv:
        run_interactive()
        return
    if argv[0] == "--demo":
        run_demo()
        return
    if argv[0] == "-e":
        if len(argv) < 2:
            print("Uso: python src/main.py -e \"expressao\"")
            return
        process(argv[1], titulo=argv[1])
        return
    # Caso contrario, trata o argumento como caminho de arquivo.
    run_file(argv[0])


if __name__ == "__main__":
    main(sys.argv[1:])
