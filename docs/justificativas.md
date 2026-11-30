# Justificativas e tabelas

## 1. Análise léxica

- **Tokens formam uma linguagem regular.** Cada token tem uma expressão regular. A união delas (R) e os programas lexicamente válidos (R*) são regulares.
- **Do regex ao AFD.** Thompson → AFN-ε → subconjuntos → minimização. Palavras reservadas são reconhecidas pelo caminho de `IDENT` e separadas por tabela.
- **Código = AFD.** Cada ramo de `src/lexer.py` é um estado: os laços `while` são auto-transições e os `raise LexerError` são estados de erro.
- **Tokenização única.** Maior casamento + prioridade das palavras reservadas sobre `IDENT`.
- **Rejeição.** Caractere inválido (`@`), número seguido de letra (`1x`), comentário de bloco sem fim, `!` sem `=`.

**Conclusão:** o lexer aceita exatamente R* e gera uma única sequência de tokens.

## 2. AST

| Nó | Tipo | Campos |
|---|---|---|
| `Programa` | — | `comandos` |
| `Bloco` | Cmd | `comandos` |
| `Atribuicao` | Cmd | `nome`, `valor` |
| `Print` | Cmd | `expr` |
| `If` | Cmd | `cond`, `entao`, `senao?` |
| `While` | Cmd | `cond`, `corpo` |
| `For` | Cmd | `init`, `cond`, `atualizacao`, `corpo` |
| `Binario` | Expr | `op`, `esq`, `dir` |
| `Unario` | Expr | `op`, `operando` |
| `Inteiro` / `Booleano` / `Variavel` | Expr | `valor` / `valor` / `nome` |

**O que a AST elimina da árvore concreta:**

| Eliminado | Por que não faz falta |
|---|---|
| Cadeias de não-terminais com um só filho | A precedência já está na forma da árvore |
| Parênteses | O agrupamento vira subárvore |
| Pontuação e palavras-chave | Viram o tipo do nó e os nomes dos campos |

**Preserva a semântica** porque guarda: o tipo da construção, o papel de cada parte, a ordem de avaliação (pela estrutura) e os valores/nomes. Tudo o que é eliminado é redundante.

## 3. Análise sintática

**Técnica:** descendente recursiva LL(1), um método por não-terminal, sem retrocesso. Funciona porque a gramática:

1. não tem recursão à esquerda (usa repetição `{ }`);
2. tem FIRST disjuntos nas alternativas;
3. não tem conflito entre partes opcionais/repetidas e FOLLOW.

| Alternativa de `comando` | FIRST |
|---|---|
| atribuição | `IDENT` |
| impressão / condicional / while / for | `print` / `if` / `while` / `for` |
| bloco | `{` |

| Parte opcional/repetida | Inicia com | FOLLOW |
|---|---|---|
| `[ else bloco ]` | `else` | FIRST(`comando`) ∪ {`}`, EOF} |
| `{ (+\|-) ... }` | `+ -` | `< > <= >= == != ) ;` |
| `{ (*\|/) ... }` | `* /` | o anterior ∪ {`+ -`} |

- **Precedência:** a cadeia `igualdade → relacional → aditiva → multiplicativa → unaria → primaria` impede que um operador mais fraco fique abaixo de um mais forte (exceto entre parênteses).
- **Associatividade:** esquerda para `+ - * /` (laço `while`); direita para o `-` unário; relacionais e igualdade não associativos.
- **Rejeição:** todo token inesperado gera `ParserError` (ex.: `for (i = 0; i < 10)` → *esperado ';'*).

**Comparação com SLR(1):**

| Critério | LL(1) (adotado) | SLR(1) |
|---|---|---|
| Direção | Descendente | Ascendente |
| Gramáticas | Sem recursão à esquerda | Classe maior |
| Construção | Manual, direto da EBNF | Exige gerador (yacc, PLY) |
| Mensagens de erro | Contextualizadas | Genéricas |

**Por que LL(1):** a gramática já é LL(1), o código espelha a gramática e as mensagens de erro são melhores, o que importa para uma ferramenta didática.

## 4. Interpretador

**Tabela de símbolos:** dicionário `nome → (tipo, valor)`, escopo global único.

| Operação | Comportamento | Custo |
|---|---|---|
| `inserir` | Cria ou atualiza; erro se o tipo mudar | O(1) |
| `buscar` | Devolve o valor; erro se não definida | O(1) |

**Semântica operacional (resumo):**

| Construção | Regra |
|---|---|
| Variável | σ(x), ou erro se não definida |
| Aritmético / relacional | Operandos `int`; senão erro de tipo |
| Divisão | Trunca em direção a zero; erro se divisor = 0 |
| Igualdade | Operandos do mesmo tipo |
| Atribuição | σ[x ↦ v]; erro se o tipo mudar |
| If / While | Condição deve ser `bool` |
| For | Equivale a `I; while (e) { S A }` |

Laços têm limite de 100 000 iterações para evitar travamentos.

**Correção:**
- **Executa programas válidos:** um caso por tipo de nó, provado por indução estrutural na AST (e no número de iterações para laços).
- **Rejeita inválidos:** cada restrição tem um único ponto de verificação antes da operação:

| Restrição | Onde |
|---|---|
| Variável definida | `TabelaSimbolos.buscar` |
| Operandos `int` | `_exigir_int` |
| `==`/`!=` com tipos iguais | `_binario` |
| Condição booleana | `_condicao` (a cada iteração) |
| Divisão por zero | `_binario` |
| Tipo na reatribuição | `TabelaSimbolos.inserir` |

**Limitação:** as verificações são dinâmicas. Um erro num ramo nunca executado não é detectado.
