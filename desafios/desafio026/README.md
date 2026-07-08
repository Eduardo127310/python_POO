# Exercício 026

## Proposta

Implementar um sistema de gerenciamento de funcionários utilizando **Programação Orientada a Objetos (POO)** para calcular o salário de diferentes tipos de colaboradores: `HourlyWorker` (horista) e `MonthlyEmployee` (mensalista).

O sistema é estruturado a partir de uma classe abstrata `Employee`, responsável por definir os atributos comuns e o contrato para o cálculo salarial. As subclasses implementam regras específicas para determinar o salário bruto e o salário líquido após o desconto do INSS. Além disso, o sistema apresenta uma análise visual informando o salário líquido e sua equivalência em salários mínimos.

---

## Conceitos aplicados

- **Classes Abstratas e Métodos Abstratos**
  - Utilização do módulo `abc` para importar `ABC` e `abstractmethod`.
  - Definição da classe `Employee` como uma classe abstrata.
  - Implementação do método abstrato `salary_calculation()`, obrigando as subclasses a implementarem sua própria lógica de cálculo salarial.

- **Herança**
  - As classes `HourlyWorker` e `MonthlyEmployee` herdam da classe `Employee`, reutilizando atributos e métodos comuns.

- **Atributos de Classe**
  - Definição de constantes compartilhadas entre todos os funcionários:
    - `minimumWage = 1612`
    - `inss = 0.075`

- **Atributos de Instância**
  - Inicialização dos atributos:
    - `name`: nome do funcionário.
    - `grossSalary`: salário bruto.
    - `wage`: salário líquido após os descontos.
  - Na classe `HourlyWorker`:
    - `hourlyRate`: valor da hora trabalhada.
    - `hoursWorked`: quantidade de horas trabalhadas.

- **Sobrescrita de Métodos (Polimorfismo)**
  - Cada subclasse implementa sua própria versão do método `salary_calculation()`:
    - `HourlyWorker`: calcula o salário bruto multiplicando o valor da hora pelas horas trabalhadas e aplica o desconto do INSS.
    - `MonthlyEmployee`: aplica o desconto de 7,5% sobre o salário bruto informado.

- **Método `super()`**
  - Utilização de `super().__init__(name, grossSalary)` para reutilizar a inicialização da classe `Employee`.

- **Modularização**
  - Organização do projeto em arquivos separados:
    - `employees.py`, contendo a definição das classes.
    - `main.py`, responsável pela criação dos objetos e execução do programa.

- **Integração com Bibliotecas Externas**
  - Utilização da biblioteca `rich` para exibir a análise salarial utilizando um `Panel`.
  - Uso de `self.__class__.__name__` para identificar dinamicamente o tipo de funcionário.
  - Exibição do salário líquido e da quantidade de salários mínimos que ele representa.

---

## Dificuldades encontradas

A principal dificuldade foi estruturar corretamente a classe abstrata para que ela servisse como base para todos os funcionários, definindo um contrato por meio do método `salary_calculation()` e, ao mesmo tempo, disponibilizando o método `analyze_salary()`, que depende do cálculo já realizado.

Também foi necessário garantir que o cálculo do salário fosse executado antes da análise, evitando que o atributo `wage` permanecesse com valor zerado. Além disso, foi importante compreender que a classe `Employee` não deve ser instanciada diretamente, sendo utilizada apenas como base para as subclasses concretas.

---

## Status

✅ **Concluído**