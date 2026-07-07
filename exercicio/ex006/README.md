# Exercício 006: Modularização Avançada e Ciclos de Dependência

## Sobre o Exercício
Este projeto foi desenvolvido na parte final da Aula 07 do curso de Python POO com o professor Gustavo Guanabara. O foco foi elevar a organização arquitetural do sistema a um padrão profissional de engenharia de software, distribuindo cada classe da hierarquia de herança em arquivos individuais e gerenciando suas dependências de forma isolada.

## Conceitos Computacionais Aplicados

* **Isolamento Absoluto de Componentes:** Separação física de cada classe (superclasse e subclasses) em arquivos independentes, otimizando a legibilidade e a manutenção distribuída do código-fonte.
* **Gerenciamento de Dependências Intermodulares:** Configuração de importações individuais nos módulos filhos, garantindo que as subclasses consigam localizar e estender a superclasse a partir de seus arquivos específicos.
* **Ponto de Entrada Centralizado (Main Script):** Agrupamento de múltiplas importações em um único arquivo de execução, estabelecendo um fluxo de inicialização escalável e desacoplado.
* **Padrão de Proteção de Escopo:** Implementação do bloco de checagem nativo da variável interna do sistema para garantir que rotinas de teste e execução ocorram exclusivamente quando o script principal for acionado diretamente.
* **Arquitetura para Grandes Sistemas:** Consolidação de um modelo de desenvolvimento onde o acoplamento entre os arquivos é estritamente controlado, permitindo reuso em larga escala e expansão estruturada do software.

---
Curso de Python POO | Professor Gustavo Guanabara | Aula 07