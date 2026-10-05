# Exercício 011: Polimorfismo

## Sobre o Exercício

Este projeto foi desenvolvido durante a Aula 13 do curso de Python POO com o professor Gustavo Guanabara. O objetivo principal foi estudar o conceito de **polimorfismo**, palavra de origem grega que significa "muitas formas" e se refere à capacidade de um único identificador ou símbolo se comportar de maneiras diferentes de acordo com o contexto em que é empregado. A implementação guiada explorou os recursos polimórficos nativos do Python por meio de dois mecanismos: a **sobrecarga de função** (*function overload*) e a **sobrecarga de operador** (*operator overload*).

No código, a função embutida **`len()`** exemplificou o comportamento polimórfico ao receber parâmetros de diferentes tipos de dados. Quando aplicada a uma string como **`"Gustavo Guanabara"`**, ela retorna a quantidade total de caracteres, que é 17. Quando aplicada a uma lista como **`["curso", "python"]`**, ela não conta os caracteres das palavras, mas sim o número de elementos da coleção, retornando 2. Ao receber um dicionário contendo campos de nome e idade, ela retorna o número de pares chave-valor, que também é 2.

De maneira análoga, o exercício demonstrou o polimorfismo por meio do operador de soma **`+`**. Como operador unário em **`+12`**, ele apenas indica que o valor numérico é positivo. Como operador binário entre inteiros em **`5+2`**, ele realiza uma operação aritmética de adição e retorna 7. Ao ser utilizado com strings em **`"Poli" + "morfismo"`**, ele realiza a concatenação dos textos e, por fim, quando aplicado entre duas listas, ele une as duas coleções em uma única lista sequencial.

Acompanhar esta demonstração prática reforçou o entendimento de que o Python implementa nativamente o polimorfismo, permitindo que uma mesma instrução execute comportamentos totalmente distintos de acordo com a natureza dos objetos fornecidos como argumento.

## Conceitos Computacionais Aplicados

* **Polimorfismo:** Aplicação do conceito de "muitas formas", demonstrando como uma mesma instrução pode apresentar comportamentos diferentes dependendo do tipo de objeto utilizado.
* **Sobrecarga de Função (*Function Overload*):** Demonstração do comportamento polimórfico da função embutida `len()`, que apresenta resultados diferentes de acordo com o tipo de dado recebido.
* **Sobrecarga de Operador (*Operator Overload*):** Utilização do operador `+` para demonstrar diferentes comportamentos em operações com números, strings e listas.
* **Função `len()`:** Utilização da função para obter a quantidade de caracteres de uma string, a quantidade de elementos de uma lista e a quantidade de pares chave-valor de um dicionário.
* **Operador `+` Unário:** Utilização de `+12` para representar um valor numérico positivo.
* **Operador `+` Binário:** Utilização do operador entre dois números inteiros para realizar uma operação de adição.
* **Concatenação de Strings:** Utilização do operador `+` entre strings para unir diferentes textos em uma única sequência.
* **União de Listas:** Utilização do operador `+` entre listas para combinar seus elementos em uma única lista sequencial.
* **Comportamento Dependente do Tipo:** Compreensão de que uma mesma função ou operador pode executar comportamentos diferentes conforme o tipo dos objetos envolvidos na operação.
* **Recursos Nativos do Python:** Demonstração de que o polimorfismo está presente naturalmente na linguagem Python por meio de funções e operadores que trabalham com diferentes tipos de dados.

---

Curso de Python POO | Aula 13
