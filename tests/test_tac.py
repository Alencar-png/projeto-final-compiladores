"""
Casos de teste automatizados do Gerador de TAC.

Executa sem dependencias externas (usa apenas assert). Para rodar:

    python tests/test_tac.py

Cada teste verifica que a sequencia de quadruplas geradas corresponde ao
esperado, validando precedencia de operadores, parenteses, operador unario,
associatividade a esquerda e atribuicoes.
"""

import os
import sys

# Permite importar os modulos de src/ ao rodar a partir da raiz do projeto.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from tac_generator import compile_to_tac  # noqa: E402


def quads_as_tuples(source):
    """Compila e devolve as quadruplas como tuplas simples para comparacao."""
    return [(q.op, q.arg1, q.arg2, q.result) for q in compile_to_tac(source)]


def test_precedencia_multiplicacao():
    # c * d deve ser avaliado antes da soma com b.
    result = quads_as_tuples("a = b + c * d")
    assert result == [
        ("*", "c", "d", "t1"),
        ("+", "b", "t1", "t2"),
        ("=", "t2", "_", "a"),
    ], result


def test_parenteses_alteram_precedencia():
    result = quads_as_tuples("x = (a + b) * (c - d)")
    assert result == [
        ("+", "a", "b", "t1"),
        ("-", "c", "d", "t2"),
        ("*", "t1", "t2", "t3"),
        ("=", "t3", "_", "x"),
    ], result


def test_operador_unario():
    result = quads_as_tuples("r = -a + b")
    assert result == [
        ("uminus", "a", "_", "t1"),
        ("+", "t1", "b", "t2"),
        ("=", "t2", "_", "r"),
    ], result


def test_associatividade_esquerda():
    # a / b / c == (a / b) / c
    result = quads_as_tuples("y = a / b / c")
    assert result == [
        ("/", "a", "b", "t1"),
        ("/", "t1", "c", "t2"),
        ("=", "t2", "_", "y"),
    ], result


def test_expressao_sem_atribuicao():
    result = quads_as_tuples("a + b * c")
    assert result == [
        ("*", "b", "c", "t1"),
        ("+", "a", "t1", "t2"),
    ], result


def test_multiplos_statements():
    result = quads_as_tuples("a = 1 + 2; b = a * 3")
    assert result == [
        ("+", "1", "2", "t1"),
        ("=", "t1", "_", "a"),
        ("*", "a", "3", "t2"),
        ("=", "t2", "_", "b"),
    ], result


def run_all():
    tests = [
        test_precedencia_multiplicacao,
        test_parenteses_alteram_precedencia,
        test_operador_unario,
        test_associatividade_esquerda,
        test_expressao_sem_atribuicao,
        test_multiplos_statements,
    ]
    falhas = 0
    for t in tests:
        try:
            t()
            print(f"[PASS] {t.__name__}")
        except AssertionError as exc:
            falhas += 1
            print(f"[FAIL] {t.__name__}: {exc}")
    print()
    print(f"Resultado: {len(tests) - falhas}/{len(tests)} testes passaram.")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(run_all())
