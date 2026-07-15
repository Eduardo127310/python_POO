# Exercício 028

## Proposta

Implementar um sistema de termostato inteligente utilizando **Programação Orientada a Objetos (POO)** e o conceito de **encapsulamento**, permitindo o controle seguro da temperatura de um ambiente.

O sistema é estruturado em torno da classe `Thermostat`, responsável por armazenar a temperatura atual e garantir que qualquer alteração respeite as limitações físicas do dispositivo. A temperatura deve permanecer entre **16°C e 30°C**, aceitando apenas valores em incrementos de **0,5°C**. Para isso, são utilizados **atributos privados**, **propriedades (`@property`)**, **validações** e **tratamento de exceções**, evitando que o programa seja interrompido quando um valor inválido for informado.

---

## Conceitos aplicados

- **Encapsulamento e Atributos Privados**
  - Utilização do atributo privado `__temperature` para impedir o acesso direto ao estado interno do objeto.
  - Proteção dos dados da classe, permitindo alterações apenas por meio das propriedades.

- **Decoradores `@property` e `@setter`**
  - Implementação da propriedade `temperature` para realizar a leitura controlada da temperatura.
  - Utilização de `temperature.setter` para validar qualquer tentativa de alteração antes de modificar o atributo privado.

- **Validação de Dados**
  - Limitação da temperatura ao intervalo permitido entre **16°C e 30°C**.
  - Verificação para aceitar apenas valores múltiplos de **0,5°C**, utilizando o operador de resto da divisão.

- **Tratamento de Exceções**
  - Utilização de `raise ValueError` para sinalizar valores inválidos.
  - Implementação do bloco `try/except` no arquivo principal para capturar a exceção e exibir uma mensagem amigável sem interromper a execução do programa.

- **Propriedades Calculadas**
  - Criação da propriedade `f_temperature` para retornar a temperatura formatada.

- **Regras de Negócio**
  - Caso a temperatura informada seja inferior ao mínimo permitido, o sistema ajusta automaticamente para **16°C**.
  - Caso seja superior ao máximo permitido, a temperatura é ajustada para **30°C**.
  - Valores que não respeitam o incremento de meio grau são rejeitados por meio de exceção.

- **Integração com Bibliotecas Externas**
  - Utilização da biblioteca `rich` para realizar a inspeção (`inspect`) do objeto e exibir informações formatadas no terminal.

---

## Dificuldades encontradas

A principal dificuldade foi implementar corretamente o método `setter`, garantindo que todas as validações fossem executadas na ordem adequada antes da alteração do atributo privado. Também foi necessário compreender como o comando `raise` interrompe a execução do método e como o bloco `try/except` no arquivo principal captura essa exceção, permitindo que o programa continue funcionando normalmente e preservando o último valor válido da temperatura.

---

## Status

✅ **Concluído**