# 🔺 Triângulo de Pascal

---

### Sobre o Projeto

Este projeto foi desenvolvido como um exercício prático de lógica matemática e estruturação de dados em Python. O objetivo principal foi implementar um algoritmo capaz de construir o Triângulo de Pascal, explorando conceitos fundamentais da Engenharia da Computação, como a manipulação de matrizes (listas bidimensionais) e a iteração otimizada com laços aninhados.

### Sobre o Sistema

O script é uma aplicação de terminal que calcula e estrutura as linhas do Triângulo de Pascal até a profundidade desejada ($n$). 

A lógica do algoritmo baseia-se na propriedade matemática em que cada elemento no interior do triângulo é o resultado da soma dos dois elementos diretamente acima dele. O sistema cria dinamicamente cada linha preenchida com o número 1 e, por meio de um laço de repetição interno, atualiza os valores centrais utilizando a relação de recorrência: $T[i][j] = T[i-1][j-1] + T[i-1][j]$. Ao final, o resultado completo é armazenado em uma matriz e retornado para exibição iterativa.

### Funcionalidades

⚙️ **Processamento e Estruturas de Dados**
* Geração dinâmica das linhas do triângulo com base na variável delimitadora `n_linhas`.
* Utilização de matrizes nativas do Python (Listas de Listas) para gerenciar o estado da aplicação.
* Laço de leitura final desenhado para imprimir o conteúdo iterativamente no console, linha por linha.

### Tecnologias Utilizadas

* Python 3
