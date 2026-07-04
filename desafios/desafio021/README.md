# Exercício 021

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para simular o funcionamento de canetas coloridas que interagem com o terminal.

O objetivo é criar uma classe `Pen` responsável por gerenciar a **cor** e o **estado** da caneta, permitindo a escrita de mensagens coloridas no terminal. O sistema deve validar se a caneta está destampada antes de permitir a escrita, exibindo um aviso quando o usuário tentar escrever com a caneta tampada.

---

## Conceitos aplicados

- **Criação de Classes e Instanciação**
  - Definição da classe `Pen` como modelo para os objetos.
  - Criação de múltiplas instâncias representando canetas de diferentes cores.

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos responsáveis pela cor e pelo estado da caneta.

- **Tratamento de Strings**
  - Uso dos métodos `.strip()` e `.lower()` para padronizar a cor informada pelo usuário, removendo espaços e uniformizando letras maiúsculas e minúsculas.

- **Mapeamento de Cores**
  - Utilização de um dicionário ou de `match/case` para converter os nomes das cores em português para os valores aceitos pela biblioteca `rich`.

- **Métodos de Instância e Controle de Estado**
  - Implementação de métodos para alterar o estado da caneta, como `uncork()` (`destampar()`).
  - Implementação do método `to_write()` (`escrever()`) para imprimir mensagens no terminal.
  - Criação do método `break_line()` (`quebrar_linha()`) para auxiliar na formatação da saída.

- **Validação e Controle de Fluxo**
  - Utilização de estruturas condicionais para impedir a escrita quando a caneta estiver tampada, exibindo uma mensagem de aviso ao usuário.

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para imprimir mensagens coloridas e melhorar a apresentação da saída no terminal.

---

## Dificuldades encontradas

A principal dificuldade foi implementar corretamente a relação entre o estado da caneta e sua capacidade de escrever, garantindo que o método de escrita respeitasse a condição de a caneta estar destampada. Também foi necessário integrar a biblioteca `rich`, realizando o mapeamento das cores e ajustando a formatação da saída para que as mensagens fossem exibidas dinamicamente na cor correspondente.

---

## Status

✅ **Concluído**