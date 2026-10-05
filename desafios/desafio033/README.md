# Exercício 033

## Proposta

Implementar um sistema de cadastro e gerenciamento de pessoas e alunos utilizando **Programação Orientada a Objetos (POO)**, focando nos pilares de **Herança** e **Encapsulamento**.

**No meu código**, o objetivo é criar uma estrutura onde a classe base **Person** define os dados fundamentais, enquanto a classe **Student** especializa esse comportamento, gerenciando uma lista de cursos permitidos. **O vídeo propõe** que esse sistema inclua validações rigorosas para o ano de nascimento (entre 1900 e o ano atual) e para a escolha de cursos, além de proteger a idade para que seja um atributo calculado e não alterável manualmente.

---

## Conceitos aplicados

### Classes Abstratas

- Utilização do módulo **abc** para definir a classe **Person** como abstrata, herdando de **`ABC`**.

### Herança

- A classe **Student** herda de **Person**, recebendo automaticamente os atributos de nome e nascimento.
- O vídeo menciona que essa estrutura facilita a criação futura de outras classes, como "Professor", que também herdariam de **`Person`**.

### Atributos de Classe

- Definição de **official\_courses** como um atributo de classe em **Student**. Isso garante que a lista de cursos ('ADM', 'ADS', 'ENG', 'CONT') seja compartilhada por todas as instâncias de alunos.

### Encapsulamento e Atributos Protegidos

- Uso de **\_birth** e **\_course** para proteger os dados internos das classes.
- No vídeo, destaca-se que o atributo **`idade`** deve possuir apenas um *getter* para retornar o cálculo baseado no ano atual, proibindo qualquer tentativa de alteração manual (como o exemplo comentado **`# a1.age = 45`**).

### Validação e Tratamento de Exceções

- Implementação de lógica no construtor de **Student** para verificar se o curso informado (convertido para maiúsculas com **`.upper()`**) existe em **official\_courses**.
- Uso de **raise ValueError** para impedir a criação de objetos com cursos inválidos ou anos de nascimento fora do intervalo permitido.

### Método super()

- Utilização de **super().\_\_init\_\_(name, birth)** dentro do inicializador de **Student** para repassar os dados comuns à classe mãe **Person**.

### Integração com Bibliotecas

- Uso de **datetime** para capturar o ano atual (**`date.today().year`**) e calcular a idade dinamicamente.
- Uso da biblioteca **rich** (conforme importado no código) para inspeção de objetos e saídas formatadas.

---

## Dificuldades encontradas

A principal dificuldade, integrando a lógica do seu código com as orientações do vídeo, reside em gerenciar corretamente a **validação de atributos durante a inicialização**. É necessário garantir que, ao criar o objeto **a1**, o curso passe pelo filtro da lista **official\_courses** e o ano de nascimento seja validado antes de serem atribuídos aos campos protegidos. Outro desafio técnico é a implementação de propriedades que não possuem *setter* (como a idade), forçando o programador a entender que certos dados devem ser apenas consequência de outros atributos e nunca editados diretamente.

---

## Status

✅ **Concluído**