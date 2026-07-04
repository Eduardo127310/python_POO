# Exercício 020

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para gerenciar perfis de jogadores e organizar suas listas de jogos favoritos.

O objetivo é criar uma classe `Gamer` capaz de armazenar o **nome**, o **nick** e uma coleção de jogos favoritos, permitindo a inclusão dinâmica de novos títulos e a exibição de uma ficha do jogador com os jogos organizados em ordem alfabética.

---

## Conceitos aplicados

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos `name` e `nick`.
  - Definição do atributo `dataBase` como uma coleção (`set`) para armazenar os jogos favoritos, evitando duplicatas.

- **Métodos de Instância e Manipulação de Coleções**
  - Implementação do método `add_favorites()` para adicionar novos jogos à coleção.
  - Implementação do método `record()` para gerar e exibir a ficha do jogador.

- **Estruturas de Repetição e Formatação**
  - Utilização de um laço `for` para percorrer a coleção de jogos durante a montagem da ficha.
  - Concatenação das informações para exibição organizada, utilizando cores e emojis na interface.

- **Ordenação de Dados**
  - Utilização da função `sorted()` com `key=str.lower` para apresentar os jogos em ordem alfabética, independentemente do uso de letras maiúsculas ou minúsculas.

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para melhorar a apresentação das informações no terminal.
  - Utilização da classe `Panel` para criar uma ficha estilizada contendo os dados do jogador e sua lista de jogos favoritos.

---

## Dificuldades encontradas

A principal dificuldade foi compreender como utilizar uma estrutura de dados, como um `set`, como atributo de uma classe para armazenar diversos valores em um único objeto. Também foi necessário organizar a concatenação das informações para que a ficha exibida pelo `Panel` permanecesse alinhada e apresentasse todos os jogos favoritos de forma organizada e em ordem alfabética.

---

## Status

✅ **Concluído**