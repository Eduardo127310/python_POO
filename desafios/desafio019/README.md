# Exercício 019

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para gerenciar e simular a leitura de livros de forma dinâmica.

O objetivo é criar uma classe `Book` responsável por armazenar o **título** e o **total de páginas** de uma obra, permitindo que o usuário acompanhe o progresso da leitura por meio do avanço de páginas. O sistema também deve impedir que a leitura ultrapasse o número total de páginas e fornecer um feedback visual durante o processo.

---

## Conceitos aplicados

- **Criação de Classes e Instanciação**
  - Definição da classe `Book` como modelo para representar livros.
  - Criação de instâncias para representar diferentes obras.

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos:
    - `title`;
    - `pages`;
    - `start` (página atual);
    - `controller`.
  - Separação dos atributos de instância para que cada livro possua seu próprio estado de leitura.

- **Métodos de Instância e Lógica de Avanço**
  - Implementação do método `advance_page()` para controlar o avanço das páginas da leitura.

- **Validação de Limites**
  - Implementação de um método responsável por verificar se a leitura chegou ao final do livro.
  - Utilização de estruturas condicionais para impedir que o número de páginas lidas ultrapasse o total da obra.

- **Estruturas de Repetição e Controle de Tempo**
  - Utilização de um laço `for` para simular o avanço página por página.
  - Uso do módulo `time` e da função `sleep()` para criar um efeito de animação durante a leitura.

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para estilizar as mensagens exibidas no terminal.
  - Utilização de cores e emojis para representar visualmente o progresso e a conclusão da leitura.

---

## Dificuldades encontradas

A principal dificuldade foi implementar a lógica que interrompe automaticamente o avanço das páginas ao atingir o final do livro. Foi necessário verificar continuamente se a página atual havia alcançado o limite estabelecido, impedindo que o usuário avançasse além do número total de páginas, mesmo quando solicitava um avanço maior. Também foi preciso ajustar o tempo utilizado na animação com `sleep()` para que o progresso da leitura fosse exibido de forma fluida.

---

## Status

✅ **Concluído**