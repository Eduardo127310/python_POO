# Autenticação Criptográfica com Python (SHA-256)

Neste projeto, demonstro uma implementação prática de **hashing de senhas** utilizando a biblioteca nativa **`hashlib`** do Python. O objetivo principal é garantir a segurança no tratamento de credenciais, evitando o armazenamento de senhas em texto claro.

## Resumo do Funcionamento

O sistema utiliza o algoritmo **SHA-256 (Secure Hash Algorithm 256-bit)** para transformar senhas em "digests", que são representações criptográficas de tamanho fixo.

## Principais Funcionalidades

1. **Importação de Ferramentas:** Utilizo o módulo **`sha256`** da biblioteca **`hashlib`**.

2. **Tratamento de Dados:** As senhas recebidas via **`input()`** são convertidas para bytes através do método **`.encode()`** antes de serem processadas pelo algoritmo de hash.

3. **Geração de Resumos (Digests):**

   * Utilizo **`.digest()`**, que retorna a representação binária do hash, com comprimento de 32 bytes.
   * Também utilizo **`.hexdigest()`**, que fornece uma versão em hexadecimal, mais comum para visualização humana.

4. **Fluxo de Autenticação:**

   * **Armazenamento Simulado:** Gero um hash para uma senha padrão (`"123456"`) para simular um dado já existente no banco de dados.
   * **Verificação de Acesso:** Comparo o hash da senha digitada pelo usuário com o hash armazenado. Se forem idênticos, o acesso é liberado; caso contrário, utilizo `raise ValueError` para interromper a execução com um erro de acesso.

## Conceitos e Melhores Práticas

* **Irreversibilidade:** Uma característica fundamental da lógica aplicada é que o hash é unidirecional; ou seja, não é possível "descriptografar" o digest para obter a senha original, o que protege o usuário em caso de vazamento de dados.

* **Integridade:** A comparação de hashes garante que a senha fornecida é exatamente igual à cadastrada sem que o sistema precise conhecer o conteúdo real da string.

