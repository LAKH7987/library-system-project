from account import BankAccount 
from file_handler import save_user,save_transaction,load_users

class BankSystem :
    def __init__(self) :
        self.accounts = {}
        self.load_data()

    def load_data(self) :
        users = load_users()
        for acc_no,name,balance in users :
            self.accounts[acc_no] = BankAccount(acc_no,name,balance)
    
    def create_account(self,acc_no,name,balance) :
        acc = BankAccount(acc_no,name,balance)
        self.accounts[acc_no] = acc
        save_user(acc)

    def get_account(self,acc_no) :
        return self.accounts.get(acc_no)
    
    def deposit(self,acc_no,amount) :
        acc = self.accounts.get(acc_no)
        if acc :
            save_transaction(acc_no,"DEPOSIT",amount)
            return True
        return False 
    
    def withdraw(self,acc_no,amount) :
        acc  = self.withdraw(amount) 
        if acc :
            if acc.withdraw(amount) :
                save_transaction(acc_no,"WITHDRAW",amount)
                return True
            return False

        

