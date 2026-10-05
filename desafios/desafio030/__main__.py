from Credential import *
def main():
    c=Crendential()
    inspect(c,private=True,methods=True)
    c.password ="CeV"
    print(c.validation(input("Informe a senha: ")))

   

if __name__ == "__main__":
    main()