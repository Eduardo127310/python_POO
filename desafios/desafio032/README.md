# Exercício 032

## Proposta

Implementar uma versão avançada de um sistema de conta bancária utilizando **Programação Orientada a Objetos (POO)**, com foco em **segurança e encapsulamento**.

O objetivo, baseado no seu código e no vídeo, é aprimorar a classe **BankAccount** para que dados sensíveis não sejam acessados ou alterados livremente. O sistema deve permitir depósitos sem restrições, mas exigir a **validação de senha** para operações críticas como saques e alteração do nome do titular. Além disso, a senha nunca deve ser armazenada em texto limpo, utilizando-se a técnica de **hashing SHA-256** para proteger a integridade dos dados do usuário.

---

## Conceitos aplicados

- **Encapsulamento e Proteção de Atributos**
  - Transformação de atributos públicos em protegidos e privados: **\_id**, **\_titular** (protegidos com um underline) e **\_\_balance**, **\_\_hash** (privados com duplo underline).
- **Segurança com Hash SHA-256**
  - Uso da biblioteca **hashlib** para gerar a "impressão digital" da senha através do método **sha256().hexdigest()**.
  - O sistema armazena apenas a **\_\_hash** da senha, garantindo que o dado original não fique exposto no objeto.
- **Interação Segura (Hidden Input)**
  - Integração com a biblioteca **pwinput** para criar o método **asks\_password()** (ou **`pede_senha`**), que permite ao usuário digitar a senha ocultando os caracteres com asteriscos.
- **Validação de Senha e Comparação de Hashes**
  - Implementação de um método de validação (como **`validar_senha`**) que codifica a tentativa do usuário e a compara com a **\_\_hash** armazenada, retornando um valor booleano.
- **Propriedades e Setters Validáveis**
  - Uso de **@property** e **setter** para o nome do titular (**name**).
  - A tentativa de alterar o nome via **cc.name = "Manoel"** dispara automaticamente uma solicitação de senha para autorizar a mudança.
- **Lógica de Operações Bancárias**
  - **deposit(value)**: Operação pública que permite adicionar fundos ao saldo.
  - **withdraw(value)**: Operação protegida que exige a validação da senha antes de subtrair o valor do **\_\_balance**.
- **Integração com Bibliotecas e Inspeção**
  - Uso da biblioteca **rich** para realizar o **inspect(cc, private=True)**, permitindo visualizar que a senha original não aparece nos atributos do objeto, apenas a hash.

---

## Dificuldades encontradas

A principal dificuldade reside na transição de um sistema simples para um modelo de segurança robusto, onde a interdependência entre os métodos de validação e as ações do objeto deve ser absoluta. Compreender que a senha não pode ser recuperada (apenas validada por hash) exige uma mudança de mentalidade na lógica de programação. Além disso, garantir que o **\_\_init\_\_** force a criação de uma senha de no mínimo seis dígitos através do loop no **asks\_password** é essencial para manter a integridade da conta desde a sua criação.

---

## Status

✅ **Concluído**