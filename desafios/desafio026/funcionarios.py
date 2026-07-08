from rich import print
from rich.panel import Panel
from abc import ABC,abstractmethod
class Employee(ABC):
    minimumWage=1612
    inss=7.5
    def __init__(self,name,grossSalary:float):
        self.name=name
        self.grossSalary=grossSalary
        self.wage=0
    @abstractmethod
    def salary_calculation(self):
        pass
    def analyze_salary(self):
        amount= self.wage / Employee.minimumWage
        box=Panel(f"O salário de [blue]{self.name}[/] ([magenta]{self.__class__.__name__}[/]) é de [green]R${self.wage}[/] é corresponde a [yellow]{amount:.1f} salários minimos.[/]",title="Ánalise de Salário",width=50)
        return box






class HourlyWorker(Employee):
    def __init__(self,hourlyRate,hoursWorked,name,grossSalary=None):
        super().__init__(name,grossSalary)
        self.hourlyRate=hourlyRate
        self.hoursWorked=hoursWorked
    def salary_calculation(self):
       cauc=self.hourlyRate * self.hoursWorked
       self.wage=cauc - (cauc * (7.5/100))
       return self.wage



class MonthlyEmployee(Employee):
    def __init__(self,name,grossSalary):
        super().__init__(name,grossSalary)
    def salary_calculation(self):
        self.wage=self.grossSalary - (self.grossSalary*(self.inss/100))
        return self.wage


