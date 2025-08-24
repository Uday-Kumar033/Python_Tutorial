import random

#Generate a random float between 0 and 1
print(random.random())

#Generate a random int between 1 to 10
print(random.randint(1,10))
print(random.uniform(2.2, 4.3))

fruits = ['apple', 'banana', 'kivi', 'mango']
print(random.choice(fruits))

print(fruits)
random.shuffle(fruits)
print(fruits)