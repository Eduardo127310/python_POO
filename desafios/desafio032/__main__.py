from BankAccount import *


def main():
    print("Criando a conta...")
    cc = BankAccount("123","Gustavo",1000,"Gafanhoto")
    print()
    print("Realizando depósito")
    cc.deposit(500)
    print()
    print("Realizando saque")
    cc.withdraw(200) 
    print()
    print("Realizando troca de nome")
    cc.name = "Manoel"
    inspect(cc,private=True,methods=True)
   

if __name__ == "__main__":
    main()