from ex008 import BankAccount
def main():
    c1 = BankAccount(111,"Maria",5000)
    c1.deposit(1000)
    c1._holder="Pedro" # Ele deixa, mas não mexa pois "adultos estão consentido"...
    c1._BankAccount__balance=0

  
    print(c1)
if __name__ == "__main__" :
    main()
