import random

while True:
    print(f'Number is {random.randint(1,6)}')
    userinput = input("Do you want to continue ? y/n  :")
    if userinput == 'n':
        break