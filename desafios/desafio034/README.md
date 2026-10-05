# Exercício 034

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** e **Polimorfismo** para gerenciar funcionários e calcular o bônus salarial de diferentes cargos (gerente, designer e desenvolvedor).

No seu código, o objetivo é criar a classe abstrata **Employee** com atributos protegidos por propriedades e subclasses **Manager**, **Designer** e **Developer** que implementam o cálculo de bônus específico para cada profissão. **O vídeo propõe** que esse sistema impeça a redução salarial através de um método *setter* validador e implemente a sobreposição do método de representação em string (**`__str__`**) para exibir informações formatadas e detalhadas de cada colaborador.

---

## Conceitos aplicados

* **Classes Abstratas e Métodos Abstratos**

  * Utilização do módulo **abc** para importar **ABC** e **abstractmethod**.
  * Definição de **Employee** como classe abstrata e do método **calculate_bonus(self)** como abstrato, servindo de contrato obrigatório para as subclasses.
* **Encapsulamento e Propriedades**

  * Uso do atributo privado **self.__salary** para proteger o salário do funcionário contra acessos externos diretos.
  * Implementação do decorador **@property** para criar o *getter* **salary(self)** e do **@salary.setter** para gerenciar as alterações de valores.
* **Validação de Regras de Negócio (Pedido no vídeo)**

  * Criação de uma condicional no *setter* de salário para impedir a redução salarial: caso o novo valor seja menor que o atual, o sistema dispara um **ValueError("Você não pode reduzir o salário de um funcionário.")**.
* **Herança**

  * As subclasses **Manager**, **Designer** e **Developer** herdam diretamente da superclasse **Employee**.
* **Polimorfismo (Sobrescrita de Métodos)**

  * Cada subclasse sobrescreve e implementa o método **calculate_bonus** aplicando sua respectiva taxa de bônus sobre o **salary**:

    * **Manager**: Bônus de 15%.
    * **Designer**: Bônus de 8%.
    * **Developer**: Bônus de 10%.
* **Sobrescrita do Método de Impressão __str__ (Pedido no vídeo)**

  * Implementação personalizada do método **__str__** em cada subclasse para exibir uma mensagem elegante no terminal contendo o nome, cargo (extraído via **__class__.__name__**), salário e o bônus correspondente formatados com duas casas decimais (**:.2f**).
* **Modularização e Lógica do main**

  * Divisão do sistema em múltiplos arquivos, importando a lógica com **`from classe034 import *`**.
  * No método **main**, criação de uma lista **employees** contendo instâncias como **`Developer("Pedro", 1800)`**, iterando sobre ela para imprimir as informações de cada funcionário de forma polimórfica.

---

## Dificuldades encontradas

A principal dificuldade, integrando o seu código com a explicação do vídeo, é compreender a correta aplicação do encapsulamento em atributos privados como o **__salary**. É crucial utilizar as propriedades públicas de leitura e escrita (**salary**) de forma a realizar a validação de segurança no *setter* sem gerar loops de recursão infinita ou falhas de atribuição durante o construtor. Outro desafio técnico é a personalização do método **__str__** nas subclasses, exigindo que o desenvolvedor utilize corretamente chamadas internas do método polimórfico **calculate_bonus** para gerar a string de saída esperada no laço de repetição do **main**.

---

## Status

✅ **Concluído**
