from abc import ABC,abstractmethod
from rich import print,inspect
import datetime


class Person(ABC):
    def __init__(self,name:str,birth:int):
        self.name=name
        self._birth=birth

    @property
    def birth(self):
        return self._birth

    @birth.setter
    def birth(self,value):
        year = datetime.date.today()
        current_year = (year.year)
  
        if value >= 1910 and value <=  current_year:
            self._birth=value
        else:
             raise ValueError(f"Ano {value} é inválido")



    @property
    def age(self):  
        year = datetime.date.today()
        current_year = (year.year)
        return current_year - self._birth
    @age.setter
    def age(self,value):
         raise PermissionError("Você não pode alterar a idade. Mude o Ano de nascimento")



class Student(Person):
    official_courses: list = ['ADM','ADS','ENG','CONT']
    def __init__(self,name:str = None,birth:int= 0,course:str="ADM"):
            super().__init__(name,birth)
            if course.upper() in Student.official_courses:
                self._course = course.upper()
            else:
                 raise ValueError(f"O curso {course} não está na lista de cursos oficiais.")
        
    @property
    def course(self):
            return self._course

    @course.setter
    def course(self,value):
         if value.upper() in Student.official_courses:
            self._course = value.upper()
         else:
            raise ValueError(f"O curso {value} não está na lista de cursos oficiais.")


    def add_courses(self,course:str):
        if course in Student.official_courses:
             raise ValueError ("Esse curso já existe na lista.")
        if len(course) >= 3 and len(course) <= 5:
            Student.official_courses.append(course.strip().upper())
        else:
            raise ValueError(f"Nome {course} está fora do padrão para Cursos!")






