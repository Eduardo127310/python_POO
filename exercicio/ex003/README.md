# Exercício 003: Modelagem Baseada em Regras de Negócio

## Sobre o Exercício
Este projeto consistiu na criação da classe BankAccount para aplicar os conceitos de Programação Orientada a Objetos em um cenário prático de simulação bancária. O objetivo foi estruturar uma infraestrutura onde a lógica e a integridade das operações financeiras ficassem centralizadas e protegidas dentro do próprio objeto.

## Conceitos Computacionais Aplicados

* **Estruturação de Atributos:** Definição de propriedades essenciais para o domínio (identificador, titular e saldo) gerenciadas por meio do método construtor, utilizando o saldo como um parâmetro opcional inicializado em zero.
* **Operações com Atribuição Composta:** Implementação de métodos para movimentações financeiras de depósito e saque que modificam o estado do saldo de forma segura e incremental.
* **Validação e Regras de Negócio:** Integração de estruturas condicionais diretamente nos métodos de modificação para validar os limites de saque, impedindo transações inconsistentes e protegendo a integridade dos dados.
* **Exibição Controlada:** Utilização de métodos especiais de representação textual para padronizar e formatar as saídas de dados do sistema, aplicando regras de casas decimais e símbolos monetários.
* **Encapsulamento de Lógica:** Construção baseada na premissa de que o programa principal deve interagir apenas com os métodos expostos, mantendo o controle das operações restrito ao escopo do objeto.

---
Curso de Python POO | Professor Gustavo Guanabara