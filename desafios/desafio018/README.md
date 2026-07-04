# Exercício 018

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para realizar a análise de custos de um churrasco.

O objetivo é criar uma classe `Barbecue` responsável por calcular automaticamente a quantidade de carne necessária, o custo total do evento e o valor a ser pago por cada participante, apresentando os resultados em uma interface organizada no terminal.

---

## Conceitos aplicados

- **Atributos de Classe**
  - Definição de constantes compartilhadas entre todas as instâncias, como:
    - `price` (preço do quilo da carne);
    - `consumpation` (consumo médio de carne por pessoa).

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos `title` e `people`, específicos de cada churrasco.

- **Métodos de Instância e Organização da Lógica**
  - Implementação de métodos responsáveis pelos cálculos da aplicação.
  - Organização da lógica para calcular:
    - quantidade de carne necessária;
    - custo total;
    - custo por participante.

- **Interdependência de Métodos**
  - Estruturação dos métodos para que um cálculo reutilize o resultado de outro, evitando repetição de código e tornando a implementação mais modular.

- **Sobrescrita de Métodos (Dunder Methods)**
  - Implementação do método especial `__str__()` para fornecer uma representação textual simplificada do objeto.

- **Tipagem de Dados (Type Hinting)**
  - Utilização de anotações de tipo (`-> float`) para indicar o retorno dos métodos responsáveis pelos cálculos.

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para melhorar a apresentação da saída no terminal.
  - Utilização da classe `Panel` para organizar visualmente os resultados da análise, destacando informações como custo total, quantidade de participantes e valor individual.

---

## Dificuldades encontradas

A principal dificuldade foi compreender como estruturar a dependência entre os métodos da classe, fazendo com que cada cálculo reutilizasse corretamente os resultados produzidos pelos demais. Também foi necessário lidar com a conversão entre quantidade de carne e valores monetários, além de ajustar a formatação das `f-strings` para exibir os resultados com duas casas decimais e manter uma apresentação organizada no painel.

---

## Status

✅ **Concluído**