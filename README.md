# Gerador de TAC — Código de Três Endereços (Quádruplas)

Projeto da disciplina de **Compiladores** — implementação do componente
**"Gerador de TAC (Três Endereços)"** (Opção 6 da lista de projetos).

## Autoria

**Trabalho individual.**

| Nome | Instituição | Curso | Disciplina |
|---|---|---|---|
| **Guilherme Romualdo** | Centro Universitário de Maceió — UNIMA | Ciência da Computação | Compiladores |

A ferramenta recebe expressões aritméticas (com atribuições, precedência de
operadores, parênteses e operador unário) e as traduz para **Código de Três
Endereços** na forma de **Quádruplas** `(operador, arg1, arg2, resultado)`,
gerando variáveis temporárias para os resultados intermediários.

Exemplo:

```
Entrada:  a = b + c * d

Saída (TAC):       Saída (Quádruplas):
t1 = c * d         (*, c, d, t1)
t2 = b + t1        (+, b, t1, t2)
a = t2             (=, t2, _, a)
```

---

## Requisitos

- **Python 3.8 ou superior** (testado em Python 3.11).
- Nenhuma dependência externa é necessária para executar o compilador.
- Para **regerar o relatório em PDF** (opcional), é preciso a biblioteca
  `reportlab`:

```bash
pip install reportlab
```

---

## Estrutura do projeto

```
projeto-final-compiladores/
├── src/
│   ├── lexer.py           # Análise léxica (tokenização)
│   ├── ast_nodes.py       # Classes dos nós da AST
│   ├── parser.py          # Análise sintática (descida recursiva)
│   ├── tac_generator.py   # Geração das quádruplas (Padrão Visitor)
│   └── main.py            # Ponto de entrada / interface de linha de comando
├── tests/
│   └── test_tac.py        # Casos de teste automatizados
├── exemplos/
│   ├── entrada1.txt
│   └── entrada2.txt
├── relatorio/
│   ├── gerar_relatorio.py # Script que produz o PDF
│   └── relatorio.pdf      # Relatório técnico
└── README.md
```

---

## Como executar

Todos os comandos abaixo devem ser executados a partir da **pasta raiz do
projeto** (`projeto-final-compiladores/`).

### 1. Rodar a demonstração embutida (vários casos de teste)

```bash
python src/main.py --demo
```

### 2. Compilar uma expressão diretamente pela linha de comando

```bash
python src/main.py -e "a = b + c * d"
```

### 3. Compilar um arquivo de entrada

```bash
python src/main.py exemplos/entrada1.txt
```

(o arquivo pode conter vários statements separados por `;` ou por quebra de linha)

### 4. Modo interativo

```bash
python src/main.py
```

Digite expressões uma a uma; digite `sair` para encerrar.

---

## Como rodar os testes automatizados

```bash
python tests/test_tac.py
```

Saída esperada: `Resultado: 6/6 testes passaram.`

---

## Como regerar o relatório PDF (opcional)

```bash
pip install reportlab
python relatorio/gerar_relatorio.py
```

O arquivo `relatorio/relatorio.pdf` será (re)gerado.

---

## Linguagem de entrada suportada

Gramática reconhecida (notação EBNF):

```
program    -> statement (";" statement)* ";"?
statement  -> IDENT "=" expr
            | expr
expr       -> term (("+" | "-") term)*
term       -> factor (("*" | "/") factor)*
factor     -> "-" factor
            | "(" expr ")"
            | NUMBER
            | IDENT
```

- **Operadores:** `+`, `-`, `*`, `/` e o unário `-`.
- **Precedência:** `*` e `/` têm precedência maior que `+` e `-`.
- **Associatividade:** à esquerda.
- **Parênteses:** alteram a ordem de avaliação.
