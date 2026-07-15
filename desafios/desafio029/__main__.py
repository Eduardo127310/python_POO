from diary import *

def main():
    d=Diary("Gafanhoto")
    d.to_write("Primeira mensagem")
    d.to_write("Você é uma pessoa simpática")
    d.to_write("Você gosta de Python")
    d.to_read("Gafanhoto")
    #inspect(d,private = True ,methods=True)
    


if __name__ == "__main__":
    main()