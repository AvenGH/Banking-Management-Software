import os
from datetime import datetime
from bank_account import BankAccount

os.system("cls")

accounts=[]


class BankAccountManager:
    @staticmethod
    def select_account(accno):
        for account in accounts:
            if account.account_no==accno:
                return account


    @staticmethod
    def create_account():
        age=input("Please Enter Your Age: ")
        if type(eval(age))!=int:
            print("Invalid Age")
        else:
            if int(age)>=18: 
                try:
                    name = input("Enter Account Name: ")
                    email=input("Enter Your Email Address: ")
                    balance = float(input("Enter Opening Balance: "))
                    account = BankAccount(name=name, initial_balance=balance, email=email)
                    accounts.append(account)
                    print(f"Account For '{name}' Created Successfully. Current Balance: £{balance}")
                except Exception as e:
                    print("Invalid Details")
                    print(e)

            else:
                print("Access Denied! Please Try Again Later")


    @staticmethod
    def log_in():
        print("Please Enter Your Account Number: ")
        account_number=input()

        account = manager.select_account(account_number)

        if account==None:
            print("Account Not Found!")

        elif account.blocked:
            print("Sorry! This account has been blocked")

        else:
            print("\nPlease Enter Your PIN:")
            PIN=input()
            if PIN!=account.PIN:
                print("Invalid PIN")
                account.attempts-=1
                if account.attempts>0:
                    print("We will lock your account if you continue to enter your details incorrectly")
                if account.attempts==0:
                    print("Account Blocked")
                    account.blocked=True
            else:
                BankAccountManager.main_menu(account)


    @staticmethod
    def exit_program():
        print("Thank You For Banking With Us!")
        quit()


    @staticmethod
    def transfer(account):
        payee_acc_no=input("Enter Payee's Account Number: ")
        account2 = manager.select_account(payee_acc_no)

        if account2!=None:             
            amount = float(input("Enter transfer amount: "))
            if not isinstance(amount,float):
                pass
            else:
                if amount>=0:
                    if amount > account.balance:
                        print("Insufficient Balance.")
                    else:
                        account.balance -= amount
                        account2.balance += amount
                        print(f"Transferred £{amount} Successfully")
                        print(f"From: {account.name} To: {account2.name}")
                        account.record_transaction("Transfer",amount)
                        account2.record_transaction(f"Credit From {account.account_no}",amount)
                else:
                    print("Invalid Amount")
        else:
            print("Account Not Found!")


    @staticmethod
    def start_menu():     
        while True:
            start_menu_options={
                '1': manager.create_account,
                '2': manager.log_in,
                '3': manager.exit_program
            }

            print("\nWelcome to Banks4Us Online Banking!")
            print("\n1. Create an account")
            print("2. Log in to an account")
            print("3. Exit")

            choice = input("\nEnter Your Option No. ")
            print()

            if choice in start_menu_options:
                start_menu_options[choice]()
            else:
                print("Oops! Invalid Option...")


    @staticmethod
    def main_menu(account):
        main_menu_options={
            '1': account.deposit,
            '2': account.withdraw,
            '3': account.check_balance,
            '4': lambda: manager.transfer(account),
            '5': account.change_PIN,
            '6': account.view_transaction_history,
            '7': manager.start_menu
        }

        while True:
            print("\nMAIN MENU:")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Transfer")
            print("5. Change PIN")
            print("6. View Transaction History")
            print("7. Exit")

            choice = input("\nEnter Your Option No. ")

            if choice in main_menu_options:
                main_menu_options[choice]()    
            else:
                print("Oops! Invalid Option...")


if __name__ == "__main__":
    manager = BankAccountManager
    manager.start_menu()