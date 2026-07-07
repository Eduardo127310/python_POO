# Exercício 002: Inicialização Avançada e Métodos Especiais

## Sobre o Exercício
Este projeto foi desenvolvido acompanhando a Aula 05 do curso de Python POO com o professor Gustavo Guanabara. O foco central foi o refinamento da classe Gafanhotos por meio da introdução de recursos avançados de inicialização de parâmetros e de ferramentas nativas de documentação e introspecção.

## Conceitos Computacionais Aplicados

* **Parâmetros Diretos e Valores Padrão:** Otimização do método construtor para receber dados no momento da criação do objeto e definição de valores padrão, permitindo a instanciação em uma única linha e protegendo o escopo principal.
* **Documentação Integrada (\_\_doc\_\_):** Utilização de docstrings para descrever o propósito da classe, tornando as especificações técnicas acessíveis diretamente por meio de atributos internos.
* **Formatação de Exibição (\_\_str\_\_):** Sobrescrita do método especial de representação textual para substituir a exibição do endereço físico de memória por uma mensagem legível com o estado do objeto.
* **Mapeamento de Estado (\_\_dict\_\_ e \_\_getstate\_\_):** Emprego de ferramentas de introspecção para capturar e converter o conjunto de valores internos das instâncias em formatos estruturados como dicionários.
* **Identificação Programática (\_\_class\_\_):** Uso de propriedades nativas do ciclo de vida do objeto para reconhecer, em tempo de execução, a classe de origem que gerou a instância.

---
Curso de Python POO | Professor Gustavo Guanabara | Aula 05