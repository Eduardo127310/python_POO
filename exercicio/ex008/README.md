# Exercício 008: Encapsulamento e Visibilidade de Atributos

## Sobre o Exercício
Este projeto foi desenvolvido durante a Aula 10 do curso de Python POO com o professor Gustavo Guanabara. O objetivo principal foi introduzir o segundo pilar da Programação Orientada a Objetos: o encapsulamento. Para isso, o exercício consistiu na refatoração da classe `BankAccount`, aplicando diferentes níveis de visibilidade aos atributos e demonstrando como proteger o estado interno dos objetos contra alterações inadequadas, seguindo as convenções adotadas pela linguagem Python.

## Conceitos Computacionais Aplicados

* **Encapsulamento:** Aplicação do princípio de proteção dos dados internos da classe, restringindo o acesso direto aos atributos e permitindo sua manipulação apenas por meio dos métodos definidos pela própria classe.
* **Visibilidade Pública:** Utilização de atributos públicos, como `id`, permitindo acesso irrestrito quando não há necessidade de proteção das informações.
* **Visibilidade Protegida:** Emprego da convenção `_holder`, indicando que o atributo deve ser acessado apenas pela própria classe ou por subclasses, respeitando a convenção conhecida como *Consenting Adults*.
* **Visibilidade Privada (Name Mangling):** Implementação do atributo `__balance`, utilizando o mecanismo de *Name Mangling*, que altera internamente seu nome para dificultar acessos diretos e reforçar a proteção dos dados.
* **Validação de Dados:** Aprimoramento dos métodos `deposit()` e `withdraw()` com a função `abs()`, garantindo que valores negativos não comprometam a consistência do saldo da conta.
* **Boas Práticas em Python:** Compreensão de que a linguagem privilegia convenções em vez de restrições rígidas, incentivando o desenvolvimento ético e organizado ao respeitar os níveis de visibilidade definidos.

---
Curso de Python POO | Aula 10