# Exercício 017

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para cadastrar produtos e gerar etiquetas de preço estilizadas.

O objetivo é criar uma classe `Product` (`Produto`) capaz de armazenar o **nome** e o **preço** de um item, fornecendo um método para exibir essas informações de forma organizada no terminal, simulando uma etiqueta de prateleira com bordas e conteúdo centralizado.

---

## Conceitos aplicados

- **Criação de Classes e Instanciação**
  - Definição da classe `Product` como modelo para os objetos.
  - Criação de instâncias representando diferentes produtos, como `p1` (iPhone) e `p2` (Notebook Gamer).

- **Atributos de Instância e Método Construtor**
  - Utilização do método `__init__()` para inicializar os atributos `name` e `price`.

- **Métodos de Instância**
  - Implementação de um método responsável pela exibição da etiqueta (`show_label()`), encapsulando toda a lógica de formatação visual.

- **Sobrescrita de Métodos (Dunder Methods)**
  - Implementação do método especial `__str__()` para fornecer uma representação textual simplificada do objeto.

- **Formatação de Strings e Alinhamento**
  - Utilização do método `.center()` para centralizar o nome e o preço na etiqueta.
  - Formatação do preço utilizando `:.2f`, exibindo o valor monetário com duas casas decimais e o símbolo da moeda (`R$`).

- **Integração com Bibliotecas Externas**
  - Uso da biblioteca `rich` para melhorar a aparência da saída no terminal.
  - Utilização da classe `Panel` para criar uma moldura ao redor da etiqueta e organizar visualmente as informações.

---

## Dificuldades encontradas

A principal dificuldade foi ajustar corretamente o alinhamento do conteúdo dentro do componente `Panel` da biblioteca **rich**. Como as bordas e os espaçamentos internos ocupam parte da largura disponível, foi necessário compensar essa diferença para evitar quebras de linha e manter o texto centralizado. Também foi preciso ajustar a formatação das strings para que a etiqueta apresentasse um layout organizado e visualmente agradável.

---

## Status

✅ **Concluído**