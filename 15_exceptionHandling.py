# print(10/3) #output with remainder 
# print(10//3) #Without remainder

# print(10*2)
# print(10/0)
# print(12+3)

# try:
#     print(10/0)
# except ZeroDivisionError:
#     print("Kindly don't divide by zero")
# finally:
#     print("Sucessfully run code")

try:
    with open('user_inf.txt') as f:
        content = f.readlines()
except Exception as e:
    print(e, type(e))
else:
    for line in content:
        print(f'Welcome {line.rstrip()}')