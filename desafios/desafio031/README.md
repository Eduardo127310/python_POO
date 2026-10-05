# Exercício 031

## Proposta

Implementar um sistema utilizando **Programação Orientada a Objetos (POO)** para gerenciar um retângulo, com foco total em **encapsulamento** e validação de dados.

O objetivo, baseado no seu código e no vídeo, é criar uma classe **Rectangle** onde as medidas de base e altura sejam protegidas e validadas, garantindo que o objeto não aceite valores negativos ou tipos de dados incorretos. Além disso, o sistema deve calcular a área automaticamente e permitir a atribuição de medidas de múltiplas formas, inclusive através de tuplas.

---

## Conceitos aplicados

### Encapsulamento e Atributos Protegidos

- Uso de atributos internos como **\_base**, **\_height** e **\_area** (iniciados com underline) para indicar que são protegidos.
- O vídeo destaca que esses atributos não devem ser acessados diretamente, mas sim através de propriedades públicas.

### Decoradores @property (Getters) e Setters

- Implementação de propriedades para **base**, **height**, **area** e **measures**.
- O **setter** de **base** e **height** realiza a validação: o valor deve ser numérico (**`int`** ou **`float`**) e não pode ser negativo.
- O **setter** de **area** é bloqueado, disparando um erro de permissão caso o usuário tente configurá-lo manualmente, pois a área deve ser calculada.

### Atributos Calculados

- A propriedade **area** não armazena um valor fixo; ela calcula dinamicamente o resultado multiplicando **self.\_base \* self.\_height** toda vez que é acessada.

### Manipulação de Tuplas com measures

- Criação da propriedade **measures** que permite configurar a base e a altura simultaneamente através de uma tupla (ex: **`r.measures = (9, 3)`**).
- Validação rigorosa para garantir que a tupla contenha exatamente dois valores numéricos.

### Validação no Construtor

- No método **\_\_init\_\_**, as atribuições iniciais de **base** e **height** são feitas chamando as propriedades públicas em vez dos atributos protegidos, garantindo que mesmo os valores iniciais passem pelos filtros de validação.

### Integração com Bibliotecas

- Uso da biblioteca **rich** para realizar o **inspect(r, private=True)**, permitindo visualizar tanto as propriedades públicas quanto os atributos protegidos e métodos do objeto.

---

## Dificuldades encontradas

A principal dificuldade, conforme abordado no vídeo e na estrutura do código, é garantir que o **encapsulamento** seja respeitado em todas as formas de atribuição. É necessário entender que o construtor (**\_\_init\_\_**) precisa "conversar" com os setters para que a validação funcione desde o momento da criação do objeto **r**. Outro desafio técnico é a lógica da propriedade **measures**, que exige desempacotar uma tupla e validar cada elemento individualmente antes de repassar os valores para a base e altura, garantindo a integridade dos dados do retângulo.

---

## Status

✅ **Concluído**