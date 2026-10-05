class Mom:
    def __init__(self,name:str = "Mamãe"):
        self.name=name
    def make_pudding(self):
        print(f"{self.name} faz PUDIM com leite condesado e calda")

    def fry_coxinha(self):
     print(f"{self.name} frita COXINHA no óleo de soja")
    


class daughter(Mom):
    def make_pudding(self):
           print(f"{self.name} faz PUDIM com Leite Ninho com Nutella")

class son(Mom):
    def fry_coxinha(self):
         print(f"{self.name} frita COXINHA na Air Fryer")