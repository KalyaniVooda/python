from project2 import load_accounts,save_accounts


class bank():
    def __init__(self):
        self.accounts = load_accounts()
        print("Welcome to the Bank")
        while True:
            print("Bank Management System")
            print("1.Create Account\n2.Deposit\n3.Withdraw\n4.Check Balance\n5.Delete Account\n6.Display All Accounts\n7.Exit")
            self.choice = int(input("enter your choice:"))
            if self.choice == 1:
                self.createaccount()
            elif self.choice == 2:
                self.deposit()
            elif self.choice == 3:
                self.withdraw()
            elif self.choice == 4:
                self.checkbalance()
            elif self.choice == 5:
                self.delete()
            elif self.choice == 6:
                self.displayacc()
            elif self.choice == 7:
                break
            else:
                print("Invalid choice")
    def createaccount(self):
        self.accountnumber = int(input("enter acc number:"))
        if self.accountnumber in self.accounts:
            print("account already exists")
            return   
        self.name = input("enter name:")
        self.amount = int(input("enter initial amount:"))
        self.accounts[self.accountnumber] = {"name":self.name, "balance" : self.amount}
        save_accounts(self.accounts)
        print("account created successfully")
    def deposit(self):
        self.accountnumber = int(input("enter acc number:"))
        if self.accountnumber not in self.accounts:
            print("account does not exist,please create an account")
            return   
        self.addamount = int(input("enter deposit amount:"))
        self.accounts[self.accountnumber]["balance"]+=self.addamount
        save_accounts(self.accounts)
        print(self.addamount,"deposited successfully")
    def withdraw(self):
        self.accountnumber = int(input("enter acc number:"))
        if self.accountnumber not in self.accounts:
            print("account does not exist,please create an account")
            return  
        self.withdraw = int(input("enter withdraw amount:"))
        if self.withdraw>self.accounts[self.accountnumber]["balance"]:
            print("Withdraw amount exceeds")
            return
        self.accounts[self.accountnumber]["balance"]-=self.withdraw
        save_accounts(self.accounts)
        print(self.withdraw,"withdraw successfully")
    def checkbalance(self):
        self.accountnumber = int(input("enter acc number:"))
        if self.accountnumber not in self.accounts:
            print("account not exist,please create an account")
            return
        print(self.accounts[self.accountnumber]["balance"])
    def delete(self):
        self.accountnumber = int(input("enter acc number:"))
        if self.accountnumber not in self.accounts:
            print("account does not exists")
            return
        del self.accounts[self.accountnumber]
        save_accounts(self.accounts)
        print("Account deleted successfully")
    def displayacc(self):
        if not self.accounts:
            print("No Accounts Found")
            return
        print("-"*60)
        print(f'{'AccountNumber'.ljust(20)}|{'Name'.ljust(20)}|{'Balance'.ljust(20)}')
        print("-"*60)
        for i in self.accounts:
            print(f'{str(i).ljust(20)}|{self.accounts[i]['name'].ljust(20)}|{str(self.accounts[i]['balance']).ljust(20)}')
            print("-"*60)
ob = bank()










