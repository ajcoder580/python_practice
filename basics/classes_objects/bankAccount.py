class BankAccount:
    def details(self, account_num,owner_name,balance=0.0):
        self.account_num=account_num,
        self.owner_name=owner_name,
        self.balance=balance

    def deposit(self,amount):
      if amount<0:
        print("Enter positive amount")
      else:
        self.balance+=amount


    def withdraw(self,amount):
        if amount < 0:
          print("Amount must be positive")
        elif self.balance < amount:
          print("Insufficient balance")
        else:
           self.balance-=amount

    def check_balance(self):
       print(self.balance)


acc = BankAccount()
acc.details("444464646464", "Rahul", 545445445)
acc.deposit(-1)
acc.withdraw(54545454454)
acc.check_balance()