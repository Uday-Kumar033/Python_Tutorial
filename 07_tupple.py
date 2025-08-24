"""Tuple - same as list,
         - can't modify
         - Immutable
         -  Ordered"""
tuple = (1,3,5,6,1,1,3.5,56)
print(tuple)
print(tuple.count(1))
print(tuple.index(56))


days=("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
print(days)
#To find the type
print(type(days))
print(days[0])

# We can't modify
# days[1] = "Fir"
# print(days)

print(days.count("Monday")) #shows us how many times monday in the tuple
# days = (12,90)
# print(days)

print(days.index("Monday"))