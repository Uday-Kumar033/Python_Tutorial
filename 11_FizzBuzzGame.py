"""Question = 
            The program should add numbers from 1 to a specified number in a list .
            For multiples of 3, it should be"Fizz"
            For multiples of 5, it should be"Buzz"
            For numbers multiples of both 3 and 5 , it should be "FizzBuzz".
            Print the list """


till_num = int(input("Entrer a specified num:"))
my_list=[]

for num in range(1,till_num+1):
    res=""
    if num%3 == 0:
        res = res+"Fizz"#string concatanation
        if num%5==0:
            res = res + "Buzz"
    elif num%5 == 0:
        res = res+"Buzz"
    else:
        res= num
    my_list.append(res)

print(my_list)
