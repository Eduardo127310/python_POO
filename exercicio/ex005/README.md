# Exercício 005: Herança Arquitetural e Modularização

## Sobre o Exercício
Este projeto foi desenvolvido durante a Aula 07 do curso de Python POO com o professor Gustavo Guanabara. O objetivo central foi a evolução do sistema hierárquico através da aplicação de técnicas de modularização, separando a declaração das entidades da lógica de execução principal do programa.

## Conceitos Computacionais Aplicados

* **Arquitetura Modular:** Divisão do sistema em múltiplos arquivos, isolando a definição das classes em módulos externos para promover organização, facilidade de manutenção e um design de software profissional.
* **Instruções de Importação:** Utilização de diretivas de carregamento de código para consumir os componentes e classes declarados nos arquivos externos diretamente no script de execução principal.
* **Consolidação de Hierarquia:** Manutenção do relacionamento "é um" entre a superclasse genérica Pessoa e suas subclasses especializadas (Aluno, Professor e Funcionário), garantindo a reutilização automática de dados e métodos.
* **Processamento de Estado Herdado:** Emprego do inicializador ancestral para delegar a construção dos atributos comuns à classe mãe antes do preenchimento das variáveis exclusivas de cada domínio.
* **Especialização e Instanciação:** Validação prática do reuso e da extensibilidade do sistema por meio da instanciação de objetos distintos, capazes de executar seus comportamentos exclusivos sem afetar as bases estruturais compartilhadas.

---
Curso de Python POO | Professor Gustavo Guanabara | Aula 07