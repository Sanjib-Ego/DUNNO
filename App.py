from ErrorHandling import DepositAmountError, WithdrawAmountError
from Storage import all_accounts

while True:
    print('1. Create Account')
    print('2. Deposit Amount')
    print('3. Withdraw Amount')
    print('4. User Details')
    print('5. Exit')
    
    choice = int(input('Enter your transaction choice: '))
    
    if choice == 1:
        y_n = input('Do you really want to create account? ').lower()
        if y_n == 'yes':
            print('Create Account')
            try:
                createAccount()
            except DepositAmountError as e:
                print(f'DepositAmountError: {e}')
            except ValueError as e:
                print(f'ValueError: {e}')
        else:
            print('Continue with your transaction.')
            
    elif choice == 2:
        print('Deposit Amount')
    elif choice == 3:
        print('Withdraw Amount')
    elif choice == 4:
        print('User Details')
    elif choice == 5:
        print('Thank you for choosing us.')
        break
    else:
        print('Invalid input.')