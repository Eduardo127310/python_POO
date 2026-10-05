from abc import ABC,abstractmethod

class Animal(ABC):
    def __init__(self,name:str = ""):
        self.name = name
    @abstractmethod
    def make_sound(self):
        print(f'{self.name} é {self.__class__.__name__} e está emitindo um som')


class Dunk(Animal):
    def make_sound(self):
         print(f"{self.name} acabou de dizer 'QUACK! QUACK!'")

class Dog(Animal):
    def make_sound(self):
        print(f"{self.name} acabou de dizer 'AU! AU! AU!'")

class Spitz(Dog):
    def make_sound(self):
                print(f"{self.name} acabou de dizer 'au!au!au!au!au!au!au!au!au!'")

class PitBull(Dog):
    def make_sound(self):
            print(f"{self.name} acabou de dizer 'RUF! RUF! RUF!'")



class Cat(Animal):
    def make_sound(self):
        print(f"{self.name} acabou de dizer 'MIAU! MIAU!'")


class Chicken(Animal):
    def make_sound(self):
            print(f"{self.name} acabou de dizer 'PO! PO! PO!'")
    

