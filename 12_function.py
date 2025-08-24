# print('Welcome User How are you?')
# print('*'*10)


##Let say you have to print same code more than one times
# def greeting(username, age, *hobboies):       #*hobbies means multiple value you can provide
# # def greeting(username, age=None):           #default age is none
#     print(f'Welcome  {username} and your age is {age}')
#     print(f'Hobbies is {hobboies}')
#     print('*'*20)


# #calling functions
# greeting('Raju', 20,'Singing', 'Dancing','Shooting')
# greeting('Uday', 42, 'Dancing')
# greeting('Sham',23, 'Running')

 
# def info(user_name, **user_info):   # **user_info means , users can input multiple arguments , dynamic argument always in the last while creating a parameter
#     print(f"Name {user_name}")
#     for key, value in user_info.items():
#         print(f'{key} is {value}')
#     print()


# info('Uday', age = 20, city='siwan', eamil="udaysingh@gmail.com")
# info("Aashish", age = 32, city="patna")


# def addition(num1, num2):
#     sum = num1 + num2
#     print(sum)
# addition(10,20)


# def addition(num1, num2):
#     return num1+num2
# print(addition(10,12))