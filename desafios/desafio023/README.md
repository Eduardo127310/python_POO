# Exercício 023

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para calcular o perímetro e a área de polígonos específicos, como quadrados e círculos.

O programa segue uma estrutura baseada em uma classe abstrata `Polygon`, que define um contrato para figuras geométricas genéricas. As subclasses `Square` e `Circle` implementam a lógica de cálculo de acordo com as propriedades de cada figura, garantindo que cada polígono possua suas próprias fórmulas para cálculo de área e perímetro.

---

## Conceitos aplicados

- **Classes Abstratas e Métodos Abstratos**
  - Utilização do módulo `abc` para definir a classe `Polygon` como abstrata, herdando de `ABC`.
  - Implementação dos métodos abstratos `perimeter()` e `area()` utilizando o decorador `@abstractmethod`, estabelecendo um contrato obrigatório para todas as subclasses.

- **Herança**
  - As classes `Square` e `Circle` herdam da classe `Polygon`, representando especializações da classe base.

- **Atributos de Instância**
  - Definição dos atributos específicos de cada classe:
    - `nbr_of_sides` na classe `Polygon`;
    - `side` na classe `Square`;
    - `ray` na classe `Circle`.

- **Sobrescrita de Métodos (Polimorfismo)**
  - Implementação obrigatória dos métodos abstratos para permitir a criação das subclasses.
  - Cada figura implementa suas próprias fórmulas matemáticas:
    - **Square**
      - Perímetro = `4 × side`
      - Área = `side²`
    - **Circle**
      - Perímetro = `2 × π × ray`
      - Área = `π × ray²`

- **Método `super()`**
  - Utilização de `super().__init__()` para inicializar o atributo `nbr_of_sides`, definindo `4` para o quadrado e `0` para o círculo.

- **Modularização**
  - Organização do projeto em arquivos separados:
    - arquivo contendo as classes (`Polygon`, `Square` e `Circle`);
    - arquivo `main` responsável pela execução e criação das instâncias.

- **Integração com Bibliotecas Externas**
  - Uso do módulo `math` para realizar cálculos utilizando a constante `π`.
  - Utilização da biblioteca `rich` para inspecionar objetos e exibir os resultados formatados no terminal.

---

## Dificuldades encontradas

A principal dificuldade foi compreender o funcionamento das classes abstratas e a obrigatoriedade de implementar todos os métodos abstratos definidos na classe base antes que uma subclasse pudesse ser instanciada. Também foi necessário definir uma convenção para representar o círculo com `0` lados, mantendo a compatibilidade com a estrutura da classe `Polygon`, além de ajustar as fórmulas matemáticas e a formatação dos valores exibidos no terminal.

---

## Status

✅ **Concluído**