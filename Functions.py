# Function to find account

from ErrorHandling import AccountNotFoundError, DepositAmountError, WithdrawAmountError
from Storage import all_accounts 
from Bank import Bank
def findAccountbyAccountNumber(acc_number):
    for account in all_accounts:
        if acc_number == account._account_number:
            return account
    else:
        raise AccountNotFoundError('Account not found with given account number.')

# Function to Create Account
def createAccount():
    name = input('Enter your name: ') 
    job = input('Enter job title: ') 
    address = input('Enter your address: ')
    initial_balance = int(input('Enter your initial balance: '))

    if initial_balance > 100:
        b = Bank(name, job, address, initial_balance)
        all_accounts.append(b)
        print(f'Account created with name {name} and account number {b._account_number}.')
        print(f'Rs.{initial_balance} has been deposited to A/C no. {b._account_number}.')
        print(f'Available Balance: Rs.{initial_balance}')
    else:
        raise DepositAmountError('Deposit balance must be more than Rs.100.')