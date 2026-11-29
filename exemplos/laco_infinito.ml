// Laço infinito: a condição nunca fica falsa porque x só cresce.
// O interpretador interrompe após 100000 iterações.
// Saída esperada: imprime 0, depois
// Erro semântico (linha 7): limite de 100000 iterações excedido no while (possível laço infinito)
x = 0;
print(x);
while (x >= 0) {
    x = x + 1;
}
print(x);
