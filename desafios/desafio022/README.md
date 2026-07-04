# Exercício 022

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para simular o funcionamento de um controle remoto (`RemotControl`) e de uma televisão.

O objetivo é criar uma classe responsável por gerenciar os estados da televisão, como **canal**, **volume** e **estado de energia**, processando os comandos informados pelo usuário em um loop interativo. O sistema também implementa limites para canais e volume, navegação cíclica entre canais e uma interface visual para exibir o estado atual da TV.

---

## Conceitos aplicados

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos:
    - `channel`;
    - `volume`;
    - `on_off`;
    - `command`.

- **Atributos de Classe**
  - Definição de constantes para representar os limites do hardware:
    - `canal_minimo`;
    - `canal_maximo`;
    - `volume_minimo`;
    - `volume_maximo`.

- **Métodos de Instância e Controle de Estado**
  - Implementação dos métodos:
    - `turnOnOFF()`;
    - `changeChannel()`;
    - `changeVolume()`;
    - `simulate()`.
  - Utilização do método `inputIuser()` para capturar e processar os comandos informados pelo usuário.

- **Lógica de Funcionamento**
  - Implementação da navegação cíclica entre os canais, retornando ao primeiro canal após atingir o último.
  - Controle dos limites de volume, impedindo que o valor ultrapasse os limites mínimo e máximo.

- **Interdependência entre Métodos**
  - Validação para permitir alterações de canal e volume somente quando a televisão estiver ligada.

- **Mapeamento de Comandos**
  - Utilização de estruturas condicionais ou `match/case` para associar os comandos digitados pelo usuário às funcionalidades do controle remoto.

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para melhorar a apresentação da interface no terminal.
  - Utilização da classe `Panel` para exibir o estado da televisão, incluindo informações de canal, volume e energia.

---

## Dificuldades encontradas

A principal dificuldade foi implementar corretamente a navegação cíclica entre os canais, garantindo que o sistema respeitasse os limites definidos e retornasse ao canal inicial quando necessário. Também foi necessário desenvolver uma interface dinâmica utilizando a biblioteca `rich`, atualizando continuamente as informações de canal, volume e estado da televisão sem comprometer a organização do painel exibido no terminal.

---

## Status

✅ **Concluído**