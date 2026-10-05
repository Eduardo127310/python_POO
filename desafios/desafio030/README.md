# Exercício 030

## Proposta

Este exercício consistiu na implementação de um sistema de gerenciamento de credenciais utilizando **Programação Orientada a Objetos (POO)** e o algoritmo **SHA-256**. O objetivo principal foi garantir que a senha do usuário não fosse armazenada em texto limpo, mas como uma **hash**, funcionando como uma representação derivada da senha.

O sistema permite configurar uma senha e, posteriormente, validar uma tentativa de acesso comparando as hashes geradas, sem precisar armazenar ou recuperar a senha original.

## Conceitos aplicados

### Criptografia com SHA-256 e `hashlib`

Utilização da biblioteca `hashlib` para trabalhar com o algoritmo `sha256`.

Geração de uma hash de **256 bits**, representada por **64 caracteres hexadecimais**, a partir da senha fornecida.

### Encapsulamento e atributos privados

Uso de atributos privados, como `self.__hash`, para armazenar a representação da senha, impedindo o acesso direto ao atributo fora da classe.

### Codificação de Strings (`encoding`)

Necessidade de transformar a string da senha em dados binários através de `.encode()` antes da geração da hash, permitindo que diferentes caracteres sejam processados corretamente.

### Decoradores `@property` e Setters

Implementação da propriedade `password`.

O setter é responsável por receber o texto informado pelo usuário, codificá-lo e armazenar somente a hash gerada através do método `.hexdigest()`.

### Método de validação

Criação de um método como `validar(chave)`, responsável por receber uma tentativa de senha, gerar sua hash e compará-la com a hash armazenada no objeto.

O sistema retorna `True` quando as hashes são iguais e `False` quando são diferentes.
.

### Integração com bibliotecas de interface

Uso da biblioteca `rich` para inspecionar o objeto e verificar que o atributo privado contém apenas a representação em hash, e não a senha original.

## Dificuldades encontradas

A principal dificuldade foi compreender que uma hash não é reversível. Não é possível simplesmente "descriptografar" uma hash para descobrir a senha original; a validação é realizada gerando uma nova hash a partir da tentativa fornecida e comparando-a com a hash armazenada.

## Status

**Concluído**
