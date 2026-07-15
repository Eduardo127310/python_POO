# Exercício 029

## Proposta

Implementar um sistema de diário secreto utilizando **Programação Orientada a Objetos (POO)** e os conceitos de **encapsulamento**, permitindo que qualquer usuário possa registrar mensagens, mas restringindo a leitura apenas a quem possuir a senha correta.

O sistema é estruturado em torno da classe `Diary`, responsável por armazenar mensagens de forma privada e controlar o acesso por meio de autenticação. O objetivo do exercício é demonstrar como proteger dados sensíveis utilizando atributos privados, propriedades e tratamento de exceções, impedindo que informações sejam acessadas sem autorização.

---

## Conceitos aplicados

- **Encapsulamento e Atributos Privados**
  - Utilização de atributos privados (`__secret` e `__password`) para proteger os dados internos da classe.
  - Aplicação do mecanismo de *name mangling* do Python para restringir o acesso direto aos atributos sensíveis.

- **Construtor (`__init__`)**
  - Inicialização da lista responsável por armazenar as mensagens do diário.
  - Definição de uma senha padrão ou personalizada durante a criação do objeto.

- **Decorador `@property`**
  - Implementação de uma propriedade para a senha.
  - Bloqueio da leitura direta da senha através do lançamento de um `PermissionError`, reforçando o encapsulamento.

- **Métodos de Instância**
  - Implementação do método `to_write(msg)` para adicionar novas mensagens ao diário utilizando `append()`.
  - Implementação do método `to_read(password)` para validar a senha antes de permitir a leitura das mensagens armazenadas.

- **Manipulação de Listas**
  - Armazenamento das mensagens em uma lista privada.
  - Inclusão de novos registros sem sobrescrever os anteriores.

- **Tratamento de Exceções**
  - Utilização de `raise PermissionError` para impedir acessos não autorizados.
  - Uso de blocos `try/except` no programa principal para capturar e tratar os erros de forma controlada.

- **Integração com Bibliotecas Externas**
  - Utilização da biblioteca `rich` para inspecionar os atributos privados do objeto durante o desenvolvimento com `inspect()`.
  - Exibição de mensagens formatadas e coloridas para melhorar a interface do terminal.

---

## Dificuldades encontradas

A principal dificuldade foi compreender como o encapsulamento protege os dados internos da classe, impedindo o acesso direto aos atributos privados. Também foi necessário entender o funcionamento do decorador `@property` para bloquear a leitura da senha e a utilização do `PermissionError` para controlar acessos indevidos. Outro ponto importante foi garantir que o método responsável pela leitura validasse corretamente a senha antes de percorrer a lista de mensagens, além de compreender como o tratamento de exceções permite que o programa continue executando mesmo após uma tentativa de acesso não autorizado.

---

## Status

✅ **Concluído**