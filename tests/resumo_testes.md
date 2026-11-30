# Resumo dos testes

| Arquivo | Fase | Tipo | Nº de testes | O que verifica |
|---|---|---|---|---|
| `validos/test_lexer_valido.py` | Léxica | Válido | 12 | Tokens, palavras reservadas, operadores, comentários, maior casamento |
| `invalidos/test_lexer_invalido.py` | Léxica | Inválido | 6 | Caractere inválido, `1x`, comentário não fechado, `!` sozinho |
| `validos/test_parser_valido.py` | Sintática | Válido | 16 | Precedência, associatividade, `if`, `while`, `for` |
| `invalidos/test_parser_invalido.py` | Sintática | Inválido | 18 | `for` incompleto, falta de `;`/`)`/`}`, relacionais encadeados, `else` sem `if` |
| `validos/test_ast.py` | AST | Válido | 11 | Estrutura dos nós, parênteses não viram nó, campos do `for`, linhas |
| `validos/test_interpreter_valido.py` | Semântica | Válido | 17 | Execução, divisão inteira, tabela de símbolos, estado final |
| `invalidos/test_interpreter_invalido.py` | Semântica | Inválido | 14 | Condição não booleana, variável não definida, tipos, divisão por zero |
| `validos/test_lacos.py` | Laços | Válido | 14 | `while` e `for` com 0, 1 e n iterações, ordem do `for`, aninhamento |
| `invalidos/test_laco_infinito.py` | Laços | Inválido | 8 | Laços infinitos param no limite de iterações |
| **Total** | | | **116** | |

Para rodar: `python -m pytest`.
