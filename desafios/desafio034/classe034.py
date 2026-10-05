from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,name,salary):
        self.name = name
        self.__salary = salary
    @abstractmethod
    def calculate_bonus(self):
        pass

    @property
    def salary(self):
        return self.__salary
    @salary.setter
    def salary(self,value):
        if value >= self.salary:
         self.__salary=value
        else:
            raise ValueError("Você não pode reduzir o salário de um funcionário.")

    



class Manager(Employee):
    def __init__(self,name,salary):
         super().__init__(name,salary)

    def calculate_bonus(self):
       cauc = ((self.salary*15) / 100)
       return cauc 
    
    def __str__(self):
            cauc= self.calculate_bonus()
            return f"{self.name} ganha R${self.salary:.2f} e por ser {__class__.__name__} o bônus será de R${cauc:.2f}"


class Designer(Employee):
    def __init__(self,name,salary):
         super().__init__(name,salary)


    def calculate_bonus(self):
        cauc = ((self.salary*8) / 100)
        return cauc 

    def __str__(self):
        cauc= self.calculate_bonus()
        return f"{self.name} ganha R${self.salary:.2f} e por ser {__class__.__name__} o bônus será de R${cauc:.2f}"


class Developer(Employee):

    def __init__(self,name,salary):
         super().__init__(name,salary)

    def calculate_bonus(self):
        cauc = ((self.salary*10) / 100)
        return cauc 
    def __str__(self):
        cauc = self.calculate_bonus()
        return f"{self.name} ganha R${self.salary:.2f} e por ser {__class__.__name__} o bônus será de R${cauc:.2f}"


def __txt__(self,classe):
    return classe.cauculate_bonus()

