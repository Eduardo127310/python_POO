# Exercício 012: Polimorfismo de Inclusão

## Sobre o Exercício

Este projeto foi desenvolvido de forma guiada durante a videoaula para estudar o conceito de **polimorfismo de inclusão (*overriding*)**, utilizando uma estrutura de **herança** para especializar comportamentos comuns entre diferentes classes.

No código, foi utilizada a superclasse abstrata **`Animal`**, que herda de **`ABC`** (*Abstract Base Classes*), estabelecendo um método construtor **`__init__`** para definir o atributo de instância **`name`**, com valor padrão vazio, e declarando o método abstrato **`make_sound`**, marcado com o decorador **`@abstractmethod`**. A partir dessa classe conceitual de base, foram derivadas as subclasses **`Dunk`** (pato), **`Dog`** (cachorro), **`Cat`** (gato) e **`Chicken`** (galinha), estabelecendo uma relação hierárquica em que cada subclasse é obrigada a implementar sua própria versão de **`make_sound`**.

O polimorfismo de inclusão manifesta-se no fato de que cada classe filha sobrescreve (*override*) o método herdado para reproduzir o som característico de cada animal: a classe **`Dunk`** exibe `"QUACK! QUACK!"`, a classe **`Dog`** diz `"AU! AU! AU!"`, a classe **`Cat`** reproduz `"MIAU! MIAU!"` e a classe **`Chicken`** emite `"PO! PO! PO!"`.

Para aprofundar a especialização na árvore de herança, foram criadas as subclasses **`Spitz`** e **`PitBull`** como derivações diretas de **`Dog`**. Ambas herdam o estado de **`Dog`**, mas aplicam a sobreposição para alterar o método **`make_sound`**: a classe **`Spitz`** foi programada para emitir um latido repetido e agudo em caixa baixa, enquanto a classe **`PitBull`** foi programada para emitir um latido robusto como `"RUF! RUF! RUF!"`.

No ponto de entrada do programa, estruturado na função **`main`** e protegido pelo bloco de controle **`if __name__ == "__main__"`**, foram instanciados os objetos **`a`** (um **`Dog`** chamado `"Bandit"`), **`b`** (um **`Cat`** chamado `"Frajola"`), **`c`** (um **`Dunk`** chamado `"Donald"`), **`d`** (uma **`Chicken`** chamada `"Pintadinha"`), **`e`** (um **`Spitz`** chamado `"Luluzinha"`) e **`f`** (um **`PitBull`** chamado `"Guerreiro"`).

Ao chamar o método **`make_sound`** para cada um desses objetos, o exercício demonstrou na prática que múltiplas instâncias respondem de forma polimórfica e independente à mesma chamada de método, consolidando os conceitos de **abstração, herança e polimorfismo** de forma integrada.

## Conceitos Computacionais Aplicados

* **Polimorfismo de Inclusão (*Overriding*):** Utilização da sobrescrita de métodos para permitir que diferentes classes apresentem comportamentos específicos para uma mesma operação.
* **Classe Abstrata:** Utilização da classe `Animal` como estrutura conceitual de base para as classes derivadas.
* **`ABC` (*Abstract Base Classes*):** Herança utilizada para definir uma classe abstrata em Python.
* **`@abstractmethod`:** Decorador utilizado para declarar `make_sound` como método abstrato, obrigando as subclasses a implementarem sua própria versão.
* **Herança:** Utilização de uma estrutura hierárquica em que `Dunk`, `Dog`, `Cat` e `Chicken` derivam de `Animal`, enquanto `Spitz` e `PitBull` derivam de `Dog`.
* **Sobrescrita de Método (*Method Overriding*):** Implementação de diferentes versões do método `make_sound` nas classes filhas.
* **Especialização de Classes:** Utilização de subclasses para modificar ou especializar comportamentos herdados de uma classe superior.
* **Herança em Múltiplos Níveis:** Demonstração da relação `Animal → Dog → Spitz/PitBull`, evidenciando a especialização progressiva dentro da hierarquia.
* **Método Construtor `__init__`:** Definição do atributo de instância `name` na classe `Animal`.
* **Método Abstrato `make_sound`:** Definição de uma operação comum que deve ser implementada de maneira específica por cada classe concreta.
* **Instanciação de Objetos:** Criação de diferentes objetos a partir das classes `Dog`, `Cat`, `Dunk`, `Chicken`, `Spitz` e `PitBull`.
* **Comportamento Polimórfico:** Demonstração de que diferentes objetos podem responder à mesma chamada de método apresentando comportamentos distintos.
* **Função `main`:** Organização do ponto de entrada responsável pela execução das instanciações e chamadas dos métodos.
* **`if __name__ == "__main__"`:** Utilização da estrutura condicional para controlar a execução do ponto de entrada do programa.
* **Abstração, Herança e Polimorfismo:** Integração dos principais conceitos de orientação a objetos utilizados na implementação.

---

Curso de Python POO | Aula 13
