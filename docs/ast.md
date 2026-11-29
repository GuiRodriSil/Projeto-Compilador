# Árvores sintáticas — MiniLang

As árvores em texto podem ser geradas com `formatar(analisar(codigo))` (`src.ast_nodes.formatar`).

## 1. AST de um programa completo com laço

```c
soma = 0;
for (i = 1; i <= 3; i = i + 1) { soma = soma + i; }
while (soma > 5) { soma = soma - 2; }
if (soma == 4) { print(soma); } else { print(0); }
```

```
Programa
├── Atribuicao soma
│   └── Inteiro 0
├── For
│   ├── init:        Atribuicao i
│   │                └── Inteiro 1
│   ├── cond:        Binario <=
│   │                ├── Variavel i
│   │                └── Inteiro 3
│   ├── atualizacao: Atribuicao i
│   │                └── Binario +
│   │                    ├── Variavel i
│   │                    └── Inteiro 1
│   └── corpo:       Bloco
│                    └── Atribuicao soma
│                        └── Binario +
│                            ├── Variavel soma
│                            └── Variavel i
├── While
│   ├── cond:  Binario >
│   │          ├── Variavel soma
│   │          └── Inteiro 5
│   └── corpo: Bloco
│              └── Atribuicao soma
│                  └── Binario -
│                      ├── Variavel soma
│                      └── Inteiro 2
└── If
    ├── cond:  Binario ==
    │          ├── Variavel soma
    │          └── Inteiro 4
    ├── entao: Bloco
    │          └── Print
    │              └── Variavel soma
    └── senao: Bloco
               └── Print
                   └── Inteiro 0
```
Saída esperada: `4`.

## 2. Árvore concreta × abstrata de `soma + i`

Concreta (14 nós):
```
expressao
└─ igualdade
   └─ relacional
      └─ aditiva
         ├─ multiplicativa ─ unaria ─ primaria ─ IDENT(soma)
         ├─ "+"
         └─ multiplicativa ─ unaria ─ primaria ─ IDENT(i)
```
AST (3 nós): `Binario(+, Variavel soma, Variavel i)`.

## 3. `1 + 2 * 3`

Árvore de derivação (resumida):
```
expressao
└─ igualdade
   └─ relacional
      └─ aditiva
         ├─ multiplicativa ─ unaria ─ primaria ─ 1
         ├─ "+"
         └─ multiplicativa
            ├─ unaria ─ primaria ─ 2
            ├─ "*"
            └─ unaria ─ primaria ─ 3
```
AST:
```
      (+)
     /   \
    1    (*)
        /   \
       2     3        valor = 1 + 6 = 7
```

## 4. `(1 + 2) * 3`

```
expressao ─ igualdade ─ relacional ─ aditiva
└─ multiplicativa
   ├─ unaria ─ primaria
   │           ├─ "("
   │           ├─ expressao ─ … ─ aditiva
   │           │                   ├─ multiplicativa ─ … ─ 1
   │           │                   ├─ "+"
   │           │                   └─ multiplicativa ─ … ─ 2
   │           └─ ")"
   ├─ "*"
   └─ unaria ─ primaria ─ 3
```
AST:
```
        (*)
       /   \
     (+)    3
    /   \
   1     2            valor = 3 * 3 = 9
```

Em `1 + 2 * 3`, o `*` só pode ser gerado dentro de `multiplicativa`, filho de `aditiva`, então fica mais fundo e é avaliado primeiro. Os parênteses fazem `primaria` voltar a `expressao`, levando o `+` para dentro de um operando do `*`.

## 5. `while (x > 0) { print(x); x = x - 1; }`

```
While
├─ cond:  (>) ─ x , 0
└─ corpo: Bloco
          ├─ Print ─ x
          └─ Atribuicao x ─ (-) ─ x , 1
```

## 6. `for (i = 0; i < 5; i = i + 1) { soma = soma + i; }`

```
For
├─ [1] init:        Atribuicao i ─ 0
├─ [2] cond:        (<) ─ i , 5
├─ [3] atualizacao: Atribuicao i ─ (+) ─ i , 1
└─ corpo:           Bloco
                    └─ Atribuicao soma ─ (+) ─ soma , i
```
