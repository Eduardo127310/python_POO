# Exercício 007: Abstração e Classes Abstratas

## Sobre o Exercício
Este projeto foi desenvolvido durante a Aula 08 do curso de Python POO. O objetivo central foi o aprofundamento dos conceitos de herança por meio da introdução do pilar da abstração, utilizando recursos nativos da linguagem para estruturar moldes conceituais e estabelecer contratos comportamentais obrigatórios entre as classes.

## Conceitos Computacionais Aplicados

* **Classe Abstrata (Módulo ABC):** Transformação da classe base em uma entidade estritamente conceitual através da herança do componente nativo, impedindo sua instanciação direta e restringindo a criação de objetos apenas para tipos especializados.
* **Contratos Comportamentais (Métodos Abstratos):** Emprego de decoradores específicos para sinalizar rotinas obrigatórias sem corpo funcional na classe mãe, forçando com que todas as subclasses implementem suas próprias lógicas para viabilizar a compilação.
* **Coexistência de Métodos:** Integração harmoniosa entre métodos abstratos e métodos concretos (com lógica funcional compartilhada) na mesma estrutura base, otimizando o reuso do código.
* **Interface Pública e Padronização:** Definição de assinaturas comuns que garantem a segurança e a previsibilidade do sistema, fazendo com que comportamentos equivalentes variem de acordo com o contexto de cada subclasse.
* **Princípio DRY (Don't Repeat Yourself):** Acionamento de inicializadores herdados via referências nativas associado à obrigatoriedade de polimorfismo, consolidando restrições estruturais que eliminam a redundância de código.

---
Curso de Python POO | Aula 08