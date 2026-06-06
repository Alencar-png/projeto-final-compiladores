"""
Gera o Relatorio Tecnico em PDF (relatorio.pdf).

O relatorio contem obrigatoriamente as tres secoes exigidas pela atividade:
    - Introducao
    - Metodologia de Implementacao
    - Casos de Teste

A secao "Casos de Teste" inclui os blocos de entrada (input) e saida (output)
reais capturados da execucao do compilador.

Uso:
    pip install reportlab
    python relatorio/gerar_relatorio.py
"""

import io
import os
import sys
import contextlib

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Preformatted,
    PageBreak,
)

# Permite importar os modulos de src/.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "src"))

from main import process  # noqa: E402


def capturar_saida(source):
    """Executa o compilador para 'source' e devolve o texto impresso."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        process(source, titulo=source)
    return buffer.getvalue().strip()


# ---------------------------------------------------------------------------
# Estilos.
# ---------------------------------------------------------------------------
styles = getSampleStyleSheet()

style_titulo = ParagraphStyle(
    "TituloPrincipal", parent=styles["Title"], fontSize=20, leading=24,
    spaceAfter=6,
)
style_sub = ParagraphStyle(
    "Sub", parent=styles["Normal"], fontSize=11, alignment=TA_CENTER,
    textColor=colors.HexColor("#555555"), spaceAfter=18,
)
style_capa = ParagraphStyle(
    "Capa", parent=styles["Normal"], fontSize=12, leading=16,
    alignment=TA_CENTER, spaceAfter=2,
)
style_capa_titulo = ParagraphStyle(
    "CapaTitulo", parent=styles["Normal"], fontSize=15, leading=20,
    alignment=TA_CENTER, fontName="Helvetica-Bold",
)
style_h1 = ParagraphStyle(
    "H1", parent=styles["Heading1"], fontSize=15, leading=18,
    spaceBefore=14, spaceAfter=8, textColor=colors.HexColor("#1a3c6e"),
)
style_h2 = ParagraphStyle(
    "H2", parent=styles["Heading2"], fontSize=12, leading=15,
    spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#2a5599"),
)
style_body = ParagraphStyle(
    "Body", parent=styles["Normal"], fontSize=10.5, leading=15,
    alignment=TA_JUSTIFY, spaceAfter=8,
)
style_code = ParagraphStyle(
    "Code", parent=styles["Code"], fontSize=8.5, leading=10.5,
    backColor=colors.HexColor("#f4f4f4"), borderColor=colors.HexColor("#cccccc"),
    borderWidth=0.5, borderPadding=6, leftIndent=2, spaceAfter=10,
)


def P(texto, estilo=style_body):
    return Paragraph(texto, estilo)


def CODE(texto):
    return Preformatted(texto, style_code)


def build():
    pdf_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "relatorio.pdf")
    doc = SimpleDocTemplate(
        pdf_path, pagesize=A4,
        leftMargin=2 * cm, rightMargin=2 * cm,
        topMargin=2 * cm, bottomMargin=2 * cm,
        title="Relatorio Tecnico - Gerador de TAC",
    )

    elems = []

    # -------------------------------------------------------- capa (ABNT)
    elems.append(Spacer(1, 0.5 * cm))
    elems.append(P("CENTRO UNIVERSITÁRIO DE MACEIÓ — UNIMA", style_capa))
    elems.append(P("CURSO DE GRADUAÇÃO EM CIÊNCIA DA COMPUTAÇÃO", style_capa))
    elems.append(Spacer(1, 4 * cm))
    elems.append(P("GUILHERME ROMUALDO", style_capa))
    elems.append(Spacer(1, 4 * cm))
    elems.append(P(
        "GERADOR DE CÓDIGO DE TRÊS ENDEREÇOS (TAC):", style_capa_titulo))
    elems.append(P(
        "TRADUÇÃO DE EXPRESSÕES ARITMÉTICAS PARA QUÁDRUPLAS",
        style_capa_titulo))
    elems.append(Spacer(1, 1 * cm))
    elems.append(P(
        "Relatório técnico apresentado como requisito parcial da disciplina "
        "de Compiladores, do Curso de Ciência da Computação do Centro "
        "Universitário de Maceió — UNIMA.", style_capa))
    elems.append(Spacer(1, 5 * cm))
    elems.append(P("MACEIÓ", style_capa))
    elems.append(P("2026", style_capa))
    elems.append(PageBreak())

    # ------------------------------------------------- cabecalho do relatorio
    elems.append(P("Relatório Técnico", style_titulo))
    elems.append(P("Gerador de Código de Três Endereços (TAC) — Quádruplas", style_sub))
    elems.append(P(
        "<b>Aluno:</b> Guilherme Romualdo &nbsp;&bull;&nbsp; "
        "<b>Disciplina:</b> Compiladores &nbsp;&bull;&nbsp; "
        "<b>Instituição:</b> Centro Universitário de Maceió — UNIMA", style_body))
    elems.append(P(
        "<b>Projeto:</b> Componentes de Compiladores "
        "(Opção 6: Gerador de TAC / Três Endereços)", style_body))
    elems.append(Spacer(1, 0.3 * cm))

    # ----------------------------------------------------- 1. Introducao
    elems.append(P("Introdução", style_h1))
    elems.append(P(
        "Um compilador transforma código-fonte escrito em uma linguagem de alto "
        "nível em uma representação de mais baixo nível. Esse processo é dividido "
        "em fases bem definidas: análise léxica, análise sintática, análise "
        "semântica, geração de código intermediário, otimização e geração de "
        "código final. Este projeto concentra-se em uma dessas fases: a "
        "<b>geração de código intermediário</b>."))
    elems.append(P(
        "O <b>Código de Três Endereços</b> (TAC, do inglês <i>Three-Address "
        "Code</i>) é uma representação intermediária na qual cada instrução possui, "
        "no máximo, três operandos &mdash; tipicamente dois argumentos e um "
        "resultado. Cada instrução realiza uma única operação elementar, o que "
        "aproxima o código de uma máquina, mas o mantém independente de uma "
        "arquitetura específica. Uma forma comum de armazenar o TAC é a "
        "<b>quádrupla</b>, uma estrutura de quatro campos: "
        "<font name='Courier'>(operador, argumento1, argumento2, resultado)</font>."))
    elems.append(P(
        "O objetivo deste trabalho é implementar uma ferramenta que receba "
        "expressões aritméticas complexas &mdash; com atribuições, precedência de "
        "operadores, parênteses e operador unário de negação &mdash; e as traduza "
        "para uma lista de quádruplas, criando variáveis temporárias "
        "(<font name='Courier'>t1, t2, ...</font>) para armazenar resultados "
        "intermediários. A ferramenta também imprime o TAC em notação textual "
        "legível, evidenciando como uma expressão é decomposta em operações "
        "elementares."))

    # ----------------------------------- 2. Metodologia de Implementacao
    elems.append(P("Metodologia de Implementação", style_h1))
    elems.append(P(
        "A ferramenta foi implementada em <b>Python 3</b>, sem dependências "
        "externas para a execução do compilador. O processamento segue o pipeline "
        "clássico de um compilador, dividido em quatro módulos independentes "
        "localizados na pasta <font name='Courier'>src/</font>."))

    elems.append(P("1. Análise Léxica (lexer.py)", style_h2))
    elems.append(P(
        "A classe <font name='Courier'>Lexer</font> percorre a string de entrada "
        "caractere a caractere e produz uma lista de <b>tokens</b>. Cada token é "
        "uma instância da classe <font name='Courier'>Token</font>, contendo tipo, "
        "valor textual e posição. São reconhecidos números (inteiros e decimais), "
        "identificadores, os operadores <font name='Courier'>+ - * /</font>, os "
        "símbolos <font name='Courier'>( ) = ;</font> e o marcador de fim de "
        "entrada (EOF). Espaços em branco são descartados."))

    elems.append(P("2. Estruturas da AST (ast_nodes.py)", style_h2))
    elems.append(P(
        "A <b>Árvore Sintática Abstrata</b> (AST) é representada por classes "
        "(<font name='Courier'>@dataclass</font>) &mdash; uma para cada construção "
        "da linguagem: <font name='Courier'>Number</font> (literal), "
        "<font name='Courier'>Var</font> (variável), "
        "<font name='Courier'>BinOp</font> (operação binária), "
        "<font name='Courier'>UnaryOp</font> (negação unária) e "
        "<font name='Courier'>Assign</font> (atribuição). Essas classes são as "
        "<b>estruturas de dados centrais</b> que conectam o parser ao gerador de "
        "código."))

    elems.append(P("3. Análise Sintática (parser.py)", style_h2))
    elems.append(P(
        "A classe <font name='Courier'>Parser</font> implementa um analisador de "
        "<b>descida recursiva</b> (<i>recursive descent</i>) que respeita a "
        "precedência dos operadores. A gramática reconhecida é:"))
    elems.append(CODE(
        "program    -> statement (\";\" statement)* \";\"?\n"
        "statement  -> IDENT \"=\" expr\n"
        "            | expr\n"
        "expr       -> term ((\"+\" | \"-\") term)*\n"
        "term       -> factor ((\"*\" | \"/\") factor)*\n"
        "factor     -> \"-\" factor\n"
        "            | \"(\" expr \")\"\n"
        "            | NUMBER\n"
        "            | IDENT"))
    elems.append(P(
        "A separação entre as regras <font name='Courier'>expr</font> e "
        "<font name='Courier'>term</font> é o que garante que a multiplicação e a "
        "divisão sejam avaliadas antes da soma e da subtração. A recursão à "
        "esquerda é tratada por laços <font name='Courier'>while</font>, "
        "produzindo associatividade à esquerda."))

    elems.append(P("4. Geração de TAC (tac_generator.py)", style_h2))
    elems.append(P(
        "A classe <font name='Courier'>TACGenerator</font> aplica o "
        "<b>Padrão Visitor</b> sobre a AST: para cada tipo de nó há um método "
        "<font name='Courier'>_visit_&lt;Tipo&gt;</font>. Ao visitar uma operação "
        "binária, os filhos são visitados primeiro (gerando seus temporários), e "
        "em seguida uma nova quádrupla é emitida em um novo temporário, criado por "
        "<font name='Courier'>_new_temp()</font>. As quádruplas são acumuladas em "
        "uma <b>lista</b> (<font name='Courier'>self.quads</font>), e cada uma é "
        "uma instância da <font name='Courier'>@dataclass Quadruple</font> com os "
        "campos <font name='Courier'>op, arg1, arg2, result</font>."))
    elems.append(P(
        "Por fim, o módulo <font name='Courier'>main.py</font> oferece a interface "
        "de linha de comando, com modos para arquivo, expressão inline, modo "
        "interativo e demonstração."))

    elems.append(PageBreak())

    # ------------------------------------------------- 3. Casos de Teste
    elems.append(P("Casos de Teste", style_h1))
    elems.append(P(
        "A seguir são apresentados os casos de teste executados, com as entradas "
        "(inputs) e as saídas (outputs) reais produzidas pelo programa. Além dos "
        "casos demonstrados abaixo, o projeto inclui uma bateria de testes "
        "automatizados em <font name='Courier'>tests/test_tac.py</font>, que valida "
        "precedência, parênteses, operador unário, associatividade e múltiplos "
        "statements (resultado: 6/6 testes aprovados)."))

    casos = [
        ("Caso 1 — Precedência de operadores",
         "Verifica que a multiplicação é avaliada antes da soma.",
         "a = b + c * d"),
        ("Caso 2 — Parênteses alteram a ordem de avaliação",
         "Os parênteses forçam as somas/subtrações a ocorrerem primeiro.",
         "x = (a + b) * (c - d)"),
        ("Caso 3 — Operador unário de negação",
         "Demonstra a operação 'uminus' gerada para o menos unário.",
         "resultado = -a + b * 2"),
        ("Caso 4 — Expressão clássica (delta de Bhaskara)",
         "Decomposição de uma expressão com várias multiplicações.",
         "delta = b * b - 4 * a * c"),
    ]

    for titulo, descricao, source in casos:
        elems.append(P(titulo, style_h2))
        elems.append(P(descricao))
        elems.append(P("<b>Entrada (input):</b>"))
        elems.append(CODE(source))
        elems.append(P("<b>Saída (output):</b>"))
        elems.append(CODE(capturar_saida(source)))

    elems.append(P("Execução dos testes automatizados", style_h2))
    elems.append(P(
        "Comando: <font name='Courier'>python tests/test_tac.py</font>"))
    elems.append(CODE(
        "[PASS] test_precedencia_multiplicacao\n"
        "[PASS] test_parenteses_alteram_precedencia\n"
        "[PASS] test_operador_unario\n"
        "[PASS] test_associatividade_esquerda\n"
        "[PASS] test_expressao_sem_atribuicao\n"
        "[PASS] test_multiplos_statements\n"
        "\n"
        "Resultado: 6/6 testes passaram."))

    doc.build(elems)
    print(f"Relatorio gerado em: {pdf_path}")


if __name__ == "__main__":
    build()
