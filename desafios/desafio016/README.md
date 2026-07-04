# Exercício 016

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para gerenciar o cadastro de funcionários de uma empresa.

O objetivo é criar a classe `Employee`, responsável por armazenar informações básicas como **nome**, **setor** e **cargo**, permitindo que cada funcionário realize uma apresentação estilizada no terminal. O sistema também contempla o uso de atributos de classe para informações compartilhadas e ferramentas de inspeção de objetos.

---

## Conceitos aplicados

- **Criação de Classes e Instanciação**
  - Definição da classe `Employee` como modelo para os objetos.
  - Criação de instâncias como `c1` (Maria) e `c2` (Pedro).

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos `name`, `sector` e `position`.
  - Cada instância mantém seus próprios valores independentes.

- **Atributos de Classe**
  - Definição de atributos compartilhados por todos os objetos, como o nome da empresa (ex: `"Curso em Vídeo"`).
  - Demonstração de que alterações no atributo de classe se refletem em todas as instâncias.

- **Métodos de Instância e Retorno**
  - Implementação do método `toPresent()`.
  - Construção da saída utilizando `f-strings`.
  - Uso de `return` em vez de `print` para maior flexibilidade no uso do valor retornado.

- **Tipagem de Retorno (Type Hinting)**
  - Utilização de `-> str` para indicar explicitamente que o método retorna uma string.

- **Integração com Bibliotecas e Inspeção**
  - Uso da biblioteca `rich` para estilização da saída no terminal (cores e emojis).
  - Utilização do `inspect` para análise interna dos objetos (atributos, métodos e estrutura).

---

## Dificuldades encontradas

A principal dificuldade foi distinguir corretamente **atributos de instância** e **atributos de classe**, evitando sobrescritas acidentais ao modificar valores diretamente por meio de objetos. Também foi necessário compreender a diferença prática entre retornar valores com `return` e exibi-los com `print`, sendo o retorno uma abordagem mais flexível e adequada para reutilização em outros contextos.

---

## Status

✅ **Concluído**
```