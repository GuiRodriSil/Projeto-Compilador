"""LAÇO INFINITO com limite de iterações. Resultado esperado: SemanticError com a mensagem
  "limite de N iterações excedido no while|for (possível laço infinito)"
  - "while (true) { }"                         -> limite excedido no while
  - "x = 0; while (x >= 0) { x = x + 1; }"     -> limite excedido no while
  - "for (i = 0; i < 1; i = i) { }"            -> limite excedido no for (atualização não avança)
  - "for (i = 0; i >= 0; i = i + 1) { }"       -> limite excedido no for
  - laço que termina exatamente no limite      -> executa normalmente (não é erro)
O limite baixo (max_iteracoes) evita que a suíte trave.
"""

import pytest

from src.interpreter import SemanticError, executar

LIMITE = 1000


def erro(codigo):
    with pytest.raises(SemanticError) as e:
        executar(codigo, max_iteracoes=LIMITE)
    return e.value


def test_while_true_infinito():
    e = erro("while (true) { }")
    assert f"limite de {LIMITE} iterações excedido no while" in str(e)
    assert "possível laço infinito" in str(e)
    assert e.linha == 1


def test_while_condicao_sempre_verdadeira():
    e = erro("x = 0;\nwhile (x >= 0) {\n  x = x + 1;\n}")
    assert "excedido no while" in str(e)
    assert e.linha == 2


def test_for_atualizacao_nao_avanca():
    e = erro("for (i = 0; i < 1; i = i) { }")
    assert f"limite de {LIMITE} iterações excedido no for" in str(e)


def test_for_condicao_sempre_verdadeira():
    e = erro("for (i = 0; i >= 0; i = i + 1) { }")
    assert "excedido no for" in str(e)


def test_laco_infinito_aninhado():
    e = erro("for (i = 0; i < 2; i = i + 1) { while (true) { } }")
    assert "excedido no while" in str(e)


def test_saida_parcial_antes_do_erro():
    saida = []
    from src.interpreter import Interpretador
    from src.parser import analisar

    interp = Interpretador(max_iteracoes=3, saida=saida)
    with pytest.raises(SemanticError):
        interp.executar(analisar("x = 0; while (true) { print(x); x = x + 1; }"))
    assert saida == ["0", "1", "2"]


def test_laco_no_limite_exato_nao_e_erro():
    codigo = f"x = 0; while (x < {LIMITE}) {{ x = x + 1; }} print(x);"
    assert executar(codigo, max_iteracoes=LIMITE) == [str(LIMITE)]


def test_laco_uma_alem_do_limite_e_erro():
    erro(f"x = 0; while (x < {LIMITE + 1}) {{ x = x + 1; }}")
