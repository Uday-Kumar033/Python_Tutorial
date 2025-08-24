a = {
    1:'Name',
    2:'Roll no',
    3:'Id',
    4:'QID',
    5:'Name'
}
print(a)
#updation
a[1]="Lion"
a[6]='Queen'
a.update({1:"cat"})
print(a)
#get elements inside values
x =a.get(2)
print(x)
#get values
q =a.values()
print(q)
#get key
y=a.keys()
print(y)
for i,j in a.items():
    print(i,"=",j)
#pop for delection
a.pop(1)
a.popitem()
print(a)
dict ={
    'a':['uday','raju','singh'],
    'b':(9,6,78,),
    'c':{1,2,3,45,1,6}
}
print(dict)
#printing values
for x in dict:
    print(dict[x])
for x in dict:
    print(x)
#nested dict
child1 ={
    'Name':"Uday",
    "Age":34
}
child2 = {
    'name':'Ashish',
    'Age':24
}
myFamily ={
    "Child1":child1,
    "Child2":child2
}
print(myFamily)
for x,obj in myFamily.items():
    print(x,":")
    for y in obj.items():
        print(y,':')