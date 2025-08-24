# list=[1,5,4,7,94,6,7]
# print(f"Original list",list)
# list.sort()
# print(f"Sorted list:",list)
# list.reverse()
# print(f"Reversed list:",list)
# list.append(6)
# print(f"Append 6 in list:",list)
# list.insert(3,67)
# print(f"Insert 67 at index 3:",list)
# list.pop(4)
# print(f"pop item at index 4:",list)
# list.remove(7)
# print(f"remove 7 from list:",list)


usr_list = [ 'alex', 'shyam', 'Baburao', 'uday']
print(usr_list)
print("*"*100)
print(usr_list[1])
print(usr_list[0])

#Adding item to the list at ending
usr_list.append('Paul')
print(usr_list)

#Deleting vlaue from list
usr_list.remove('alex')
print(usr_list)

#Modify value from the list
usr_list[0] = "Aashish"
print(usr_list)

#Adding item to the list at the given position
usr_list.insert(1,"Shanu") #(index,value)
print(usr_list)

#Delete item using index number
del usr_list[3]
print(usr_list)

#length of the list
print(len(usr_list)) #len = length

#Sorting the item of the list according to ascci value of the alphabet
usr_list.sort()
print(usr_list)
#Sorting in reverse
usr_list.sort(reverse=True)
print(usr_list)

#Reverse the list items
usr_list.reverse
print(usr_list)

#poping items from the list from the last
usr_list.pop()
usr_list.pop()
print(usr_list)

# #differnce between remove and pop
# print(usr_list.pop) 
# usr_list.remove('Aashish')
# print(usr_list)