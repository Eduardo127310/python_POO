from abc import  ABC,abstractmethod
from rich import print
from random import randint
class Character(ABC):
    def __init__(self,name,life):
     self.name=name
     self.life=life
     self.scam=["Soco","Golpe de Machado","Pulo giratório","Bola de fogo","Raio de luz","Magia Estática"]
    def attack(self,target,force):
      number_random1=randint(0,2)
      number_random2=randint(3,5)
      if self.__class__.__name__ == "Wariror" and self.life > 0 and target.life > 0:
         exit=f"[green]{self.name}[/] ({self.life}) atacou [red]{target.name}[/] ({target.life}) com um [blue]{self.scam[number_random1]}[/] de força {force}\n[blue]{target.name}[/] recebeu [red]dano de {target.take_damage(force)}[red] !"
         print(exit)
      elif self.__class__.__name__ == "Wizard" and self.life > 0 and target.life > 0:
         exit=f"[green]{self.name}[/] ({self.life}) atacou [red]{target.name}[/] ({target.life}) com um [blue]{self.scam[number_random2]}[/] de força {force}\n[blue]{target.name}[/] recebeu [red]dano de {target.take_damage(force)}[red] !"   
         print(exit)
  
   


    def take_damage(self,damage):
         factor= randint(0,damage)
         self.life = self.life - factor
         if self.life < 0:
            self.life = 0
         return factor
   
   
  

    @abstractmethod
    def heal():
       pass 


class Wariror(Character):
   def __init__(self,name,life):
      super().__init__(name,life)
      
   def heal(self):
      number_radom=randint(0,100)
      print(f"[blue]{self.name}[/] enrolou uma atadura nos ferimentos e [green]recuperou {number_radom} pontos[/] de vida")
      self.life=self.life=number_radom
   

class Wizard(Character):
   def __init__(self,name,life):
      super().__init__(name,life)

   def heal(self):
      number_radom=randint(0,100)
      print(f"[blue]{self.name}[/] fez uma magia de cura [green]e recuperou {number_radom} pontos[/] de vida")
      self.life=self.life=number_radom






