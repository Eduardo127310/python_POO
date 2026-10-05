
from hashlib import sha256
senha = "123456"
hash_senha = sha256(b"senha")
print(hash_senha)
print("\n")
print(hash_senha.digest())
print("\n")
print(hash_senha.hexdigest())
print("\n")
print(len(hash_senha.digest()))


#Criando Conta
senha = input("Informe sua senha: ")
senha=sha256(senha.encode()).digest()
# para armazenar
senha_armazenar = sha256("123456".encode()).digest()
if senha_armazenar == senha:
    print("Acesso Liberado!")
else:
    raise ValueError