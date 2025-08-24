# with open('user_info.txt', 'a') as file: #a = append
#     file.write('This is my first file using python\n')

# with open('user_info.txt', 'w') as file: # w = write (overwrite)
#     file.write('This is my first file using python\n')

with open('user_info.txt', 'r') as file:
    content = file.readlines() #list bana dega

for line in content:
    print(f' Welcome {line.rstrip()}')  #rstrip remove extra line between two content
print(content)