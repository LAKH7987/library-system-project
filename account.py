class BankAccount :
    def __init__(self,acc_no,name,balance=0) :
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def Deposit(self,amount) :
        self.balance += amount

    def Withdraw(self,amount) :
          if amount > self.balance :
               return False
          self.balance -= amount
          return True

  