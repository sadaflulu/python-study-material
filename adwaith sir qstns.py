#create a custom classes
class invalidAgerror(Exception):
    pass
class invalidmarkserror(Exception):
    pass
#use raisse statement to generate exceptions 
while True:#use loops to repeatedly request input until valid values are provided 
    try:
        name=input("enter the name:")
        assert name.strip()!="","name cannot be empty"
        break
    except AssertionError as e:
        print("error",e)

while True:
    try:
        age=int(input("enter the age:"))
        if age<17 or age>30:
            raise invalidAgerror("invalid age")
        break
    except ValueError:
        print("enter nymber only")
    except invalidAgerror as e:
        print('error',e)

while True:
    try:
        marks=int(input("enter the marl:"))
        if marks<17 or marks>100:
            raise invalidmarkserror("invalid age")
        break
    except ValueError:
        print("enter nymber only")
    except invalidmarkserror as e:
        print('error',e)

"""Create a check_balance() function to display the current balance.
Create a deposit() function to add money to the account.
Create a withdraw() function to withdraw money if sufficient balance is available.
Create an atm_menu() function with the following options:
Check Balance
Deposit
Withdraw
Exit
Use if-elif-else statements to handle user choices.
Use a while loop to repeat the ATM menu until the user exits.
Create an object of the ATM class and call the login function.
Display the ATM menu only if login is successful."""

