# 6. Lists: Ordered,mutable,allows duplicates,allows mixed data types
# A list is generally heterogeneous because it can hold elements of different data types
# syntax => var = [v1,v2,..,v-n]
'''
#create
list1 = []
num = [1,2,3,4,5]
char = ['a','b','c']
str1 = ["abc","xyz","pqrs"]
mixed = [10,"Deva",True,95.205]
"""
print(type(list1))
print(type(num))
print(type(char))
print(type(str1))
print(type(mixed))
"""

#read
bike = ["RX100","Pulsar","Apache","Duke"]
# print(bike[2])

#slicing
"""
print(bike[::])
print(bike[::-1])
print(bike[::-2])
"""

#update
bike[1] = "KTM"
#print(bike)

#delete
del bike[2]
#print(bike)

#list methods
# 1.append() - add elements -> only one argument(value) can be added
bike.append("FZ-S")
#print(bike)

# 2.extend() - adds more elements 
bike.extend(["RE","R15"])
#print(bike)

# 3.insert() - adds an elements in a particular place
bike.insert(1,"RE classic")
#print(bike)

# 4.remove() - removes the elements leaving the space
bike.remove("Duke")
#print(bike)

# 5.pop() - removes the last / index's element
bike.pop()
#print(bike)

# 6.index()
#print(bike.index("FZ-S"))

# 7.count()
#print(bike.count("RE"))

# 8.sort()
num = [11,77,0,45,77,68]
num.sort()
# print(num)

bike.sort()
# print(bike)
# reverse=True - sort in descending
# 1. reverse = True method 
bike.sort(reverse=True)
#print(bike)

#string to list
eg = "String example"
l1 = list(eg)
#print(l1)
#print(type(l1))

#integer to list - TypeError
"""
eg_1 = 12345
l2 = list(eg_1)
print(l2)
"""
# 9.clear
#num.clear()
#print(num)

# Operations
# Concatenation
f_name = ["arjun","bala","krishna"]
l_name = ["samy","kumaran","deva"]
full_name = f_name+l_name
#print(full_name)

# Repetition
nums = [1,2,3,4]
#print(nums*2)

# Membership
# print(l1 not in l1)

# Length
# print(len(nums))

#for loop iteration
"""
for n in nums:
    print(n,end=" ")
"""

#while loop iteration
"""
i = 0
while (i<len(nums)):
    print(nums[i])
    i += 1
"""

#enumerate
"""
for index,n in enumerate(nums):
    print(index,n)
"""

# List comprehension
marks = [90,87,66,32,65]
# print("Actual marks:",marks)
res = [a+5 for a in marks]
# print("Marks with plus 5:",res)

#Filtering lists
fil = [a if a>=50 else "Fail" for a in marks]
# print(fil)

# Nested Lists
data = [["Jeshu","GEN AI"],["Deepak","AI-DS"],(1,2,3)]
"""
print(data)
print(type(data))
"""
print(data[0][1])
print(data[2][1])

"""
data[2][1] = 10
print(data)
"""
data[0][1] = "AI Engineer"
# print(data)
'''

# 7.Tuples - ordered,immutable,allows duplicates and mixed data types
'''
empty = ()
nums = (1,2,3)
char = ('a','b','c')
str1 = ("Arjun","Divya","Jegan")
mixed = (10,"Asher",89.5,True)
print(type(empty))
print(type(nums))
print(type(mixed))
a = 10,35.2,"Joshua",'D',False
print(type(a))
'''

#Indexing and Slicing
t1 = (10,"Asher",89.5,89.5,True)
'''
print(t1[2])
print(t1[-3])
print(t1[::-1])
print(t1[::3])
print(len(t1))
'''
#Count
# print(t1.count(89.5))

#Index
# print(t1.index("Asher"))

#Operations
# 1.Concatenation
t2 = (1,"Jeshu",91.2,True)
new_tup = t1 + t2 
#print(new_tup)

# 2.Repetition
# print(t1*2)

# 3.Membership
'''
print("Asher" in t1)
print(91 not in t2)
'''
t1 = (10,20,35,50,12,1,6)
'''
print(sum(t1))
print(max(t1))
print(min(t1))
'''
#iteration using for loop
'''
for t in t1:
    print(t)
'''

#iteration using while loop
'''
i = 0
while (i<len(t1)):
    print(t1[i])
    i += 1
'''

#enumerate()
'''
for ind,t in enumerate(t1):
    print(ind,t)
'''

#packing
"""
student = 101,"Asher","CSE"
print(student)
"""
#unpacking
"""
s_id,name,course = student
print(s_id)
print(name)
print(course)
"""

#extended
n = 1,2,3,4,5,6,7,8
a,*b,c = n
"""
print(a)
print(b)
print(c)
"""

#nested tuple
"""
nest_tup = ((10,2.5,"Jeshu"),(52,'A',True),[15,"Leo Doss",2.9])
print(nest_tup[0][2])
print(nest_tup[1][0])
nest_tup[0][0] = 20
nest_tup[2][1] = "Harold Doss"
"""