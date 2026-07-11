class BankAccount:
  '''
  Creating a bank account allows you criar make withdrawals and deposits
  '''
  def __init__ (self,id,name,balance = 0):
    self.id =id # publico (+)
    self._holder=name # protegido (#)
    self.__balance=balance # privado (-)
    print(f"Conta {self.id} criada com sucesso. Saldo atual: R${self.__balance:.2f}")
          
  def __str__(self):
  # return f"A conta {self.id} de {self.holder} possui um saldo de R${self.balance:.2f}"
    return f"Estado atual da conta: {self.__dict__}"

  def deposit(self,value):
    value=abs(value)
    self.__balance=self.__balance+value
    print(f"Depósito de R${value:.2f} autorizado na conta {self.id}")

  def withdraw(self,value):
    valor=abs(valor)
    if value >  self.__balance:
        print(f"Saque de R${value:.2f} negado na conta {self.id}: SALDO INSUFICIENTE.")
    else:
        self.__balance=self.__balance-value

