# Exercício 027

## Proposta

Implementar um sistema de batalha RPG utilizando **Programação Orientada a Objetos (POO)**, onde personagens de diferentes classes podem interagir entre si durante um combate.

O sistema é estruturado a partir de uma classe abstrata `Character`, responsável por definir os atributos básicos dos personagens e a lógica comum de ataque. As subclasses `Warrior` (Guerreiro) e `Wizard` (Mago) implementam suas próprias formas de recuperação de vida, além de especializações que representam características distintas de cada classe.

Durante a execução, um personagem pode atacar outro, causando dano aleatório e reduzindo seus pontos de vida. Também é possível recuperar vida por meio do método `heal()`, cuja implementação varia conforme o tipo de personagem.

---

## Conceitos aplicados

- **Classes Abstratas e Métodos Abstratos**
  - Utilização do módulo `abc` para importar `ABC` e `abstractmethod`.
  - Definição da classe `Character` como uma classe abstrata.
  - Implementação do método abstrato `heal()`, obrigando cada subclasse a definir sua própria lógica de cura.

- **Herança**
  - As classes `Warrior` e `Wizard` herdam da classe `Character`, reutilizando atributos e comportamentos comuns.

- **Atributos de Instância**
  - Inicialização dos atributos:
    - `name`: nome do personagem.
    - `life`: quantidade atual de pontos de vida.
    - `scam`: lista contendo os golpes disponíveis para o personagem.

- **Passagem de Objetos como Parâmetros**
  - O método `attack(target, force)` recebe outro objeto da classe `Character` como alvo.
  - O personagem atacante interage diretamente com o objeto recebido, chamando métodos como `target.take_damage()`.

- **Sobrescrita de Métodos (Polimorfismo)**
  - Cada subclasse implementa sua própria versão do método `heal()`:
    - `Warrior`: recupera vida utilizando ataduras.
    - `Wizard`: recupera vida utilizando magia de cura.

- **Randomização**
  - Utilização da função `randint()` do módulo `random`.
  - Sorteio aleatório do golpe utilizado durante o ataque.
  - Geração aleatória do valor de dano e da quantidade de vida recuperada.

- **Controle de Estado**
  - Verificação da vida dos personagens antes da realização de ataques.
  - Personagens com vida igual a zero não podem atacar nem receber novos danos.

- **Modularização**
  - Organização do projeto em arquivos separados:
    - `personagens_rpg.py`, contendo a definição das classes.
    - `main.py`, responsável pela criação dos personagens e execução da batalha.

- **Integração com Bibliotecas Externas**
  - Utilização da biblioteca `rich` para exibir o combate de forma organizada e colorida.
  - Uso de diferentes cores para identificar ataques, golpes, danos e mensagens de recuperação de vida.

---

## Dificuldades encontradas

A principal dificuldade foi compreender como um objeto pode interagir diretamente com outro objeto recebido como parâmetro, permitindo que o atacante altere o estado do personagem alvo por meio do método `take_damage()`. Também foi necessário entender a importância da classe abstrata como base para todas as classes de personagens e como o método abstrato `heal()` obriga cada subclasse a implementar sua própria forma de recuperação.

---

## Status

✅ **Concluído**