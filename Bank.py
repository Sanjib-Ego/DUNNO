from Storage import all_accounts
from ErrorHandling import DepositAmountError, WithdrawAmountError



class Bank:
    def __init__(self, name, job, address, initial_balance):
        self.__name = name
        self.__job = job
        self.__address = address
        self.__initial_balance = initial_balance
        self._account_number = self.__name[1:3]+"".join(
            str(random.randint(0, 9)) for i in range(16))+self.__address[-1:-3:-1]

    # Deposit Function
    def depositAmount(self, amount):
        if amount > 100:
            self.__initial_balance += amount
            print(f'Rs.{amount} has been deposited to A/C no. {self._account_number}.')
            print(f'Available Balance: Rs.{self.__initial_balance}')
        else:
            raise DepositAmountError('Deposit balance must be more than Rs.100.')

    # Withdraw Function
    def withdrawAmount(self, amount):
        if amount < self.__initial_balance:
            self.__initial_balance -= amount
            print(f'Rs.{amount} has been withdrawn from A/C no. {self._account_number}')
            print(f'Available Balance: Rs.{self.__initial_balance}')
        else:
            raise WithdrawAmountError('Withdraw amount must be less than available balance amount.')
    
    def userDetails(self):
        print(f"Account Holder's Name: {self.__name}")
        print(f'Account Number: {self._account_number}')
        print(f'Customer Job: {self.__job}')
        print(f'Customer Address: {self.__address}')
        print(f'Balance: Rs.{self.__initial_balance}')