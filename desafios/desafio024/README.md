# Exercício 024

## Proposta

Implementar uma simulação de uma cafeteira utilizando **Programação Orientada a Objetos (POO)**.

O sistema é estruturado a partir de uma classe abstrata `HotDrink`, responsável por definir o fluxo geral de preparo de bebidas quentes. As subclasses representam diferentes bebidas, como `Coffee`, `Tea` e `Milk`, implementando as etapas específicas de preparo enquanto compartilham uma mesma sequência lógica de execução.

---

## Conceitos aplicados

- **Classes Abstratas e Métodos Abstratos**
  - Utilização do módulo `abc` para importar `ABC` e `abstractmethod`.
  - Definição da classe `HotDrink` como uma classe abstrata.
  - Implementação dos métodos abstratos `mix()` e `serve()`, que devem ser obrigatoriamente sobrescritos pelas subclasses.

- **Métodos Concretos em Classes Abstratas**
  - Implementação do método `prepare()`, responsável por definir a sequência geral de preparo da bebida.
  - Criação do método `boil_water()`, reutilizado por todas as bebidas por representar uma etapa comum do processo.

- **Herança**
  - As classes `Coffee`, `Tea` e `Milk` herdam da classe `HotDrink`, representando especializações de bebidas quentes.

- **Sobrescrita de Métodos (Polimorfismo)**
  - Implementação dos métodos `mix()` e `serve()` em cada subclasse, permitindo que cada bebida execute suas próprias etapas de preparo.
  - Cada classe define sua forma específica de mistura e de serviço, mantendo a mesma estrutura geral definida pela classe base.

- **Modularização**
  - Organização do projeto em arquivos separados:
    - arquivo contendo a definição das classes (`coffeeMaker.py`);
    - arquivo `main.py`, responsável pela criação dos objetos e execução do programa.

- **Lógica de Execução**
  - Criação de instâncias das diferentes bebidas (`Coffee`, `Tea` e `Milk`).
  - Chamada do método `prepare()`, que executa automaticamente todas as etapas do preparo por meio do polimorfismo.

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para melhorar a apresentação das etapas do preparo no terminal, utilizando cores e estilos.

---

## Dificuldades encontradas

A principal dificuldade foi compreender a diferença entre **métodos concretos** e **métodos abstratos** dentro de uma mesma hierarquia de classes. Foi necessário entender que, embora a classe `HotDrink` não possa ser instanciada, ela pode implementar um método concreto (`prepare()`) que coordena o fluxo de execução e chama métodos abstratos que serão implementados pelas subclasses. Esse conceito foi essencial para compreender a aplicação prática de abstração, herança e polimorfismo.

---

## Status

✅ **Concluído**