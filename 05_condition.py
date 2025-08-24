# x = 5
# y = 10


# if x > 0 and y < 15:
#     print("Both conditions are true.")

# if x > 10 or y < 15:
#     print("At least one condition is true.")


if True:
    print("Uday")
else:
    print("Hello")

print(10>8 and 10>9)
print(1200==1200)
print(12<2 or 12<10)

print("Program to check odd and even numbers")
num = int(input("Enter a number to check:"))
if num%2 == 0:
    print("NUmber is even")
else:
    print("Number is odd")

users = ['paul','uday']
if 'paul' in users:
    print("user exists")
else:
    print("user doesnot exist")
if users:
    print("List is not empty")

#Elif Conditions

marks = 97
if marks >= 90:
    print("topper")
elif marks >=75:
    print("Average")
else:
    print("Thik thak")


#if-else Nesting
age = 20
voter_id = True
if age >= 18:
    if voter_id == True:
        print("You can vote")
    else:
        print('Please apply for voter id')
else:
    print("You can not vote")