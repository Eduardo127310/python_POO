# Exercício 025

## Proposta

Implementar um sistema de cálculo de frete utilizando **Programação Orientada a Objetos (POO)** para diferentes modalidades de transporte: `Motocycle`, `Truck` e `Drone`.

O sistema é estruturado a partir de uma classe abstrata `Trasport`, responsável por definir os atributos e o contrato comum para todos os meios de transporte. As subclasses implementam regras específicas de cálculo de frete, aplicando fatores de custo e restrições de distância conforme as características de cada veículo.

---

## Conceitos aplicados

- **Classes Abstratas e Métodos Abstratos**
  - Utilização do módulo `abc` para importar `ABC` e `abstractmethod`.
  - Definição da classe `Trasport` como uma classe abstrata.
  - Implementação do método abstrato `calc_frete()`, obrigando as subclasses a implementarem sua própria regra de cálculo.

- **Herança**
  - As classes `Motocycle`, `Truck` e `Drone` herdam da classe `Trasport`, representando especializações de um mesmo tipo de transporte.

- **Atributos de Classe**
  - Definição do atributo `factor` em cada subclasse para representar o multiplicador do valor do frete.
    - `Motocycle`: `0.50`
    - `Truck`: `1.20`
    - `Drone`: `9.50`

- **Atributos de Instância**
  - Inicialização dos atributos:
    - `distance`: distância da entrega em quilômetros.
    - `freight`: armazena o valor calculado do frete.

- **Sobrescrita de Métodos (Polimorfismo)**
  - Cada subclasse implementa seu próprio método `calc_frete()`, aplicando regras específicas:
    - `Truck`: calcula o frete apenas para distâncias maiores ou iguais a **50 km**.
    - `Drone`: calcula o frete apenas para distâncias menores ou iguais a **10 km**.
    - `Motocycle`: realiza o cálculo sem restrições de distância.

- **Método `super()`**
  - Utilização de `super().__init__(distance)` para reutilizar a inicialização definida na classe base `Trasport`.

- **Modularização**
  - Organização do projeto em arquivos separados:
    - `Transport.py`, contendo a definição das classes.
    - `main.py`, responsável pela criação dos objetos e execução do programa.

- **Integração com Bibliotecas Externas**
  - Utilização da biblioteca `rich` para exibir os resultados em uma tabela formatada.
  - Uso de `Table` para apresentar as colunas **Distância**, **Tipo** e **Frete**.
  - Utilização de `type(delivery).__name__` para identificar dinamicamente o tipo de transporte.

---

## Dificuldades encontradas

A principal dificuldade foi implementar corretamente as regras de negócio dentro do método `calc_frete()`, fazendo com que o sistema retornasse uma mensagem informativa quando a distância estivesse fora dos limites permitidos para determinado veículo, em vez de calcular o frete.

Também foi necessário estruturar a função `main()` para percorrer uma lista de objetos utilizando polimorfismo e preencher corretamente a tabela gerada pela biblioteca `rich`, apresentando os resultados de forma organizada para cada modalidade de transporte.

---

## Status

✅ **Concluído**