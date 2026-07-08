from rich import print
from abc import ABC,abstractmethod
class Trasport(ABC):

    def __init__(self,distance):
     self.distance=distance
     self.freight=0
    
    @abstractmethod
    def calc_frete(self):
        pass


class Motocycle(Trasport):
    factor=0.50
    def __init__(self,distance):
        super().__init__(distance)
        self.freight=None
        
    def calc_frete(self):
        self.freight=self.distance * Motocycle.factor
        return self.freight

class Truck(Trasport):
    factor=1.20
    def __init__(self,distance):
        super().__init__(distance)
    def calc_frete(self):
        if self.distance >= 50:
            self.freight=self.distance * Truck.factor
            return (f"R${self.freight}")
        else:
            return "Raio mínimo de 50km"


class Drone(Trasport):
    factor=9.50
    def __init__(self,distance):
        super().__init__(distance)
    def calc_frete(self):
        if self.distance <= 10:
            self.freight=self.distance * Drone.factor
            return f"R${self.freight}"
        else:
            return "Raio máximo de 10km"
        