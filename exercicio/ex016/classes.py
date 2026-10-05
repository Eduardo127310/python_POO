class Door:
    def open(self):
        print(f"Girar a maçaneta e empurrar/puxar a porta")
class Company:
    def open(self):
        print("Vá ao portal do empreendedor com toda a documentação para abrir um CNPJ")

class Egg:
    def open(self):
        print(f"Quebre a saca com um garfo e separe as partes sobre uma frigideira")
class Stone:
    pass


# METODO PYTHONICO POLIMORFICO DUCK TYPING

def Try_to_open(object):
    try:
        object.open()

    except:
        print(f"Encontrei problemas ao tentar abrir {object.__class__.__name__}")
        
     