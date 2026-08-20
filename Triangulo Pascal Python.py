def pascal(n):
    triangulo = []
    for i in range(n):
        linha = [1] * (i + 1)
        for j in range(1, i):
            linha[j] = triangulo[i-1][j-1] + triangulo[i-1][j]
        triangulo.append(linha)
    return triangulo

# Exemplo de uso:
n_linhas = 5
for l in pascal(n_linhas):
    print(l)