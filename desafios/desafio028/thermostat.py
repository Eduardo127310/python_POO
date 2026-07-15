from rich import print,inspect
class Thermostat:

    def __init__(self):
        self.__temperature=24
    
    @property
    def temperature(self):
       return self.__temperature
    @temperature.setter
    def temperature(self,value):
       if value % 0.5 != 0:
            raise ValueError(f"Temperatura de {value}°C é inválida!")
            
       if value < 16: 
           self.__temperature=16
       elif value > 30:
         self.__temperature = 30
       
       else:
           self.__temperature = value

    @property
    def ftemperature(self):
       return f"{self.__temperature}°C" 
   

