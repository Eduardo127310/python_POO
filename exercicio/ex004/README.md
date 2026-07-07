# Exercício 004: Reutilização de Código e Relações de Herança

## Sobre o Exercício
Este projeto foi realizado durante a Aula 07 seguindo a explicação técnica do professor para aplicar o pilar da herança na organização de um sistema hierárquico. A atividade consistiu em centralizar características genéricas em uma estrutura base para posterior derivação de tipos especializados.

## Conceitos Computacionais Aplicados

* **Superclasse e Generalização:** Implementação da classe base Pessoa para agrupar estados e comportamentos comuns (nome, idade e rotina de aniversário), servindo como fundação ancestral para o sistema.
* **Subclasses e Relação "É Um":** Construção de estruturas filhas (Aluno, Professor e Funcionário) que herdam automaticamente as propriedades e métodos da classe mãe através da sintaxe de derivação em Python.
* **Invocação de Construtor Ancestral (super()):** Utilização do método super para acionar o inicializador da superclasse, garantindo o correto tratamento dos dados herdados antes do estabelecimento de propriedades locais específicas.
* **Especialização de Escopo:** Desenvolvimento de capacidades exclusivas para cada ramificação da hierarquia, permitindo que cada entidade execute ações estritas ao seu domínio corporativo ou acadêmico.
* **Reutilização e Extensibilidade:** Consolidação de arquiteturas orientadas a objetos onde a redução de redundâncias simplifica a manutenção e a expansão de novos componentes de software.

---
Curso de Python POO | Professor Gustavo Guanabara | Aula 07