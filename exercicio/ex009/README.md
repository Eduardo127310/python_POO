# Exercício 009: Getters e Setters

## Sobre o Exercício
Este projeto foi desenvolvido durante a Aula 11 do curso de Python POO com o professor Gustavo Guanabara. O objetivo principal foi estudar a utilização dos métodos acessores (*Getters* e *Setters*) para controlar o acesso aos atributos de uma classe e garantir a integridade dos dados. O exercício utilizou a classe `Assessment`, mantendo os atributos `name` e `discipline` como públicos e definindo o atributo `_notice` como protegido. A implementação demonstrou como o encapsulamento permite que as alterações no estado interno do objeto sejam realizadas apenas por meio de métodos específicos, evitando a atribuição de valores inválidos e centralizando toda a lógica de validação dentro da própria classe.

## Conceitos Computacionais Aplicados

* **Encapsulamento:** Aplicação do princípio que restringe o acesso direto aos atributos, permitindo que a manipulação dos dados ocorra apenas por meio de métodos controlados pela classe.
* **Getters:** Implementação do método `get_notice()`, responsável por retornar o valor armazenado no atributo protegido sem permitir alterações diretas.
* **Setters:** Implementação do método `set_notice()`, utilizado para validar os dados antes de atualizar o atributo `_notice`, garantindo que apenas valores permitidos sejam armazenados.
* **Validação de Dados:** Utilização de uma estrutura condicional para aceitar apenas notas entre `0` e `10`, impedindo que valores inválidos comprometam a consistência do objeto.
* **Visibilidade Protegida:** Emprego do atributo `_notice`, utilizando a convenção de um único sublinhado para indicar que o acesso direto deve ser evitado.
* **Controle de Acesso:** Compreensão de que o programa principal deve interagir com os dados por meio dos métodos da classe, em vez de modificar atributos diretamente.
* **Integridade dos Objetos:** Demonstração de como os métodos acessores preservam o estado interno da classe, concentrando toda a lógica de validação em um único ponto e reduzindo a possibilidade de inconsistências.
* **Boas Práticas em Programação Orientada a Objetos:** Entendimento da importância de utilizar *Getters* e *Setters* para tornar o código mais seguro, organizado e de fácil manutenção.

---
Curso de Python POO | Aula 11