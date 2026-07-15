# Exercício 010: Propriedades com @property

## Sobre o Exercício
Este projeto foi desenvolvido durante a Aula 11 do curso de Python POO com o professor Gustavo Guanabara. O objetivo principal foi evoluir o conceito de encapsulamento por meio da utilização do decorador `@property`, substituindo os métodos acessores tradicionais (*Getters* e *Setters*) por uma abordagem mais elegante e integrada à linguagem Python. O exercício consistiu na refatoração da classe `Assessment`, permitindo que o atributo `notice` fosse acessado e modificado utilizando a sintaxe de um atributo comum, enquanto toda a lógica de validação permanecia encapsulada internamente, preservando a segurança e a consistência dos dados.

## Conceitos Computacionais Aplicados

* **Encapsulamento:** Aplicação do princípio que protege o estado interno do objeto, garantindo que toda alteração passe pelos mecanismos de validação definidos na classe.
* **Decorator `@property`:** Implementação de uma propriedade para permitir a leitura do atributo utilizando a sintaxe de acesso direto, sem a necessidade de chamadas explícitas ao método getter.
* **Decorator `@property.setter`:** Utilização do decorador `@notice.setter` para controlar a escrita do atributo, executando automaticamente a lógica de validação sempre que um novo valor é atribuído.
* **Validação de Dados:** Verificação dos valores recebidos para aceitar apenas notas dentro do intervalo permitido, impedindo que dados inválidos sejam armazenados no objeto.
* **Interface Limpa:** Utilização da sintaxe `av1.notice = 5.5`, tornando o código mais legível e intuitivo sem comprometer o encapsulamento.
* **Abstração:** Separação entre a forma como o atributo é utilizado pelo programador e a lógica interna responsável pelo seu gerenciamento.
* **Boas Práticas em Python:** Compreensão de que o uso de `@property` representa a abordagem recomendada na linguagem para implementar atributos controlados, substituindo o uso explícito de métodos *Getters* e *Setters* quando apropriado.
* **Programação Orientada a Objetos:** Consolidação do conceito de propriedades como uma forma moderna de controlar o acesso aos atributos, oferecendo maior legibilidade, manutenção e segurança ao código.

---
Curso de Python POO | Aula 11