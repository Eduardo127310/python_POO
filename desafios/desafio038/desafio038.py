class Cart:
    def __init__(self,products:list = []):
        self.products = products
    def __add__(self,outro):
        return Cart(self.products + outro.products)
    
    def __str__(self):
        return f"{self.products}"

class Product:
    def __init__(self,name):#price)
        self.name = name
        #self.price = price
    
        

c1 = Cart()

p1 = Product("casa")
p2 = Product("caro")

c1 = c1 + p1
print(c1)






print(20*"*")












class Vetor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, outro):
        return Vetor(self.x + outro.x, self.y + outro.y)


    def __str__(self):
        return f"Vetor({self.x}, {self.y})"


v1 = Vetor(2, 3)
v2 = Vetor(5, 7)
result = v1 + v2  # Chama v1.__add__(v2)
#print(result)