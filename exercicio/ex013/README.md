# Exercício 013: Herança e Polimorfismo

## Sobre o Exercício

Este projeto foi desenvolvido durante a aula do curso de Python POO com o professor Gustavo Guanabara. O objetivo principal foi compreender de forma prática os conceitos de **Herança (Inheritance)** e **Polimorfismo de Inclusão**, especificamente através da **Sobrescrita de Métodos (Method Overriding)**.

A implementação conta com uma superclasse chamada **`Mom`**, que define o método inicializador **`__init__`** para configurar o atributo **`name`**, utilizando o valor padrão de `"Mamãe"` caso nenhum argumento seja passado. A classe também possui o método **`make_pudding`**, responsável por exibir uma mensagem indicando a preparação de um pudim clássico com leite condensado e calda.

A partir dessa classe base, foram criadas duas subclasses que herdam seus recursos: **`daughter`** e **`son`**. O conceito de **Method Overriding** é introduzido diretamente na classe **`daughter`**, que redefine o método **`make_pudding`** para preparar o doce de uma forma especializada, utilizando leite Ninho e Nutella. Essa técnica demonstra o **Polimorfismo de Inclusão**, no qual um método com a mesma assinatura apresenta comportamentos distintos dependendo do tipo do objeto que o executa.

Já a subclasse **`son`** apresenta uma especialização ao introduzir um novo método chamado **`fry_coxinha`**, responsável por indicar a fritura de coxinha na Air Fryer. Como a classe **`son`** não realiza o *override* de **`make_pudding`**, ela continua herdando o comportamento padrão definido na classe **`Mom`**.

Por fim, a execução do código ocorre no arquivo principal por meio da função **`main`**, onde são instanciados os objetos **`p1`**, da classe **`Mom`**, com o nome `"Jaciara"`; **`p2`**, da classe **`son`**, com o nome `"Matheus"`; e **`p3`**, da classe **`daughter`**, com o nome `"Mónica"`.

Essa implementação demonstra como a **Herança** reduz a duplicação de código ao permitir o reuso de atributos e métodos, enquanto o **Polimorfismo** proporciona flexibilidade para que as subclasses adaptem comportamentos herdados às suas próprias necessidades.

## Conceitos Computacionais Aplicados

* **Herança (*Inheritance*):** Utilização de uma classe base `Mom` para fornecer atributos e métodos que podem ser reutilizados pelas classes `daughter` e `son`.
* **Superclasse:** Utilização da classe `Mom` como classe base para as demais classes.
* **Subclasses:** Criação das classes `daughter` e `son`, que herdam características e comportamentos da classe `Mom`.
* **Polimorfismo de Inclusão:** Demonstração de como objetos de diferentes subclasses podem apresentar comportamentos específicos para um mesmo método herdado.
* **Sobrescrita de Métodos (*Method Overriding*):** Redefinição do método `make_pudding` na classe `daughter` para modificar seu comportamento original.
* **Reutilização de Código:** Aproveitamento de atributos e métodos da classe `Mom` pelas subclasses sem necessidade de duplicação.
* **Especialização de Comportamento:** Implementação de comportamentos específicos nas subclasses, como o método `fry_coxinha` na classe `son`.
* **Método `__init__`:** Utilização do método inicializador para configurar o atributo `name` dos objetos.
* **Métodos Herdados:** Demonstração de que a classe `son` mantém o comportamento de `make_pudding` definido na classe `Mom`.
* **Instanciação de Objetos:** Criação dos objetos `p1`, `p2` e `p3` a partir das classes `Mom`, `son` e `daughter`.
* **Função `main`:** Utilização da função principal para organizar e executar a instanciação e utilização dos objetos.

---

Curso de Python POO | Aula 13
