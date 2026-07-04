# Exercício 016

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para gerenciar o cadastro de funcionários de uma empresa.

O objetivo é criar uma classe `Employee` responsável por armazenar informações básicas como **nome**, **setor** e **cargo**. O sistema deve permitir que cada funcionário realize uma apresentação estilizada no terminal. O modelo também prevê o uso de atributos compartilhados entre todas as instâncias, como o nome da empresa.

---

## Conceitos aplicados

- **Criação de Classes e Instanciação**
  - Definição da classe `Employee` como modelo para os objetos.
  - Criação de instâncias representando funcionários, como `c1` (Maria) e `c2` (Pedro).

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos:
    - `name`;
    - `sector`;
    - `position`.
  - Cada instância possui valores próprios, independentes das demais.

- **Atributos de Classe**
  - Definição de atributos compartilhados por todas as instâncias, como o nome da empresa.
  - Alterações no atributo de classe refletem automaticamente em todos os objetos derivados.

- **Métodos de Instância e Retorno**
  - Implementação do método `toPresent()` (`apresentação`) para gerar uma mensagem de apresentação do funcionário.
  - Uso de `f-strings` para construção da saída formatada.
  - Preferência pelo uso de `return` em vez de `print`, permitindo maior flexibilidade no uso do valor retornado.

- **Tipagem de Retorno (Type Hinting)**
  - Utilização da anotação `-> str` para indicar explicitamente que o método retorna uma string.

- **Integração com Bibliotecas Externas e Inspeção**
  - Uso da biblioteca `rich` para exibir textos formatados no terminal, incluindo cores e emojis.
  - Utilização da função `inspect` para visualizar informações internas do objeto, como atributos e estrutura.

---

## Dificuldades encontradas

A principal dificuldade foi compreender corretamente a diferença entre **atributos de instância** e **atributos de classe**, especialmente no comportamento de sobrescrita quando um atributo de classe é modificado a partir de uma instância. Também foi necessário ajustar a lógica de retorno dos métodos, entendendo quando utilizar `return` ao invés de `print`, já que isso impacta diretamente na reutilização e flexibilidade do código.

---

## Status

✅ **Concluído**