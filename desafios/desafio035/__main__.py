from desafios.desafio035.desafio035 import *


def main():
    a1 = DOC("prova",250000)
    a2 = PDF("contrato",1300000)
    open_file(a1)
    open_file(a2)
    print(a2.full_name)

if __name__ == "__main__":
    main()