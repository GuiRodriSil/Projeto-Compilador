"""Testes de LAÇOS (while e for), casos válidos e de borda. Resultado esperado:
  - laço que não executa (condição falsa na entrada) -> nenhuma saída do corpo
  - laço que executa uma vez                         -> uma única saída
  - laço que executa N vezes                         -> N saídas, em ordem
  - for com atualização que altera a variável de controle -> passo respeitado
  - for: init executa uma vez, condição antes do corpo, atualização depois do corpo
"""

from src.interpreter import executar


# ---------- while ----------
def test_while_nao_executa():
    assert executar("x = 0; while (x > 0) { print(x); x = x - 1; } print(99);") == ["99"]


def test_while_executa_uma_vez():
    assert executar("x = 1; while (x > 0) { print(x); x = x - 1; }") == ["1"]


def test_while_executa_n_vezes():
    assert executar("x = 5; while (x > 0) { print(x); x = x - 1; }") == ["5", "4", "3", "2", "1"]


def test_while_estado_apos_laco():
    assert executar("x = 0; while (x < 10) { x = x + 3; } print(x);") == ["12"]


def test_while_condicao_booleana_em_variavel():
    assert executar(
        "continua = true; n = 0;"
        "while (continua) { n = n + 1; continua = n < 3; }"
        "print(n);"
    ) == ["3"]


# ---------- for ----------
def test_for_nao_executa():
    assert executar("for (i = 10; i < 5; i = i + 1) { print(i); } print(i);") == ["10"]


def test_for_executa_uma_vez():
    assert executar("for (i = 0; i < 1; i = i + 1) { print(i); }") == ["0"]


def test_for_executa_n_vezes():
    assert executar("for (i = 0; i < 5; i = i + 1) { print(i); }") == ["0", "1", "2", "3", "4"]


def test_for_atualizacao_altera_variavel_de_controle():
    # passo 2 e passo regressivo
    assert executar("for (i = 0; i <= 8; i = i + 2) { print(i); }") == ["0", "2", "4", "6", "8"]
    assert executar("for (i = 3; i > 0; i = i - 1) { print(i); }") == ["3", "2", "1"]


def test_for_ordem_init_condicao_corpo_atualizacao():
    # após o laço, i vale o primeiro valor que torna a condição falsa
    assert executar("for (i = 0; i < 3; i = i + 1) { } print(i);") == ["3"]


def test_for_corpo_altera_variavel_de_controle():
    # o corpo soma 1 e a atualização soma 1: passo efetivo 2
    assert executar("for (i = 0; i < 6; i = i + 1) { print(i); i = i + 1; }") == ["0", "2", "4"]


def test_for_acumulador_exemplo_do_enunciado():
    assert executar(
        "soma = 0; for (i = 0; i < 5; i = i + 1) { soma = soma + i; } print(soma);"
    ) == ["10"]


# ---------- combinações ----------
def test_lacos_aninhados():
    assert executar(
        "for (i = 1; i <= 2; i = i + 1) {"
        "  j = 0; while (j < 2) { print(i * 10 + j); j = j + 1; }"
        "}"
    ) == ["10", "11", "20", "21"]


def test_if_dentro_de_laco():
    assert executar(
        "for (i = 0; i < 5; i = i + 1) { if (i / 2 * 2 == i) { print(i); } }"
    ) == ["0", "2", "4"]
