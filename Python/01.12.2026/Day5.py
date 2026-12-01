# 5. Strings
# What is a string?
'''
Strings are a sequence of characters enclosed within
single quotes,double quotes or triple quotes
'''
#syntax
# var = 'sequence' / "sequence" / '''sequence'''

a = 'Jeshu'
b = "Hello everyone"
c = '''This is my fifth day of learning python here'''
#print(a,type(a))
#print(b,type(b))
#print(c,type(c))


#Escape sequence: \n, \t, \\, \', \"
# print(a,b)
# print(a,"\n",b)
# print(a,"\t",b)
# print(a,"\\",b)
# print(a,"\'",b)
# print(a,"\"",b)

#Raw String: treats backslash as literal instead of escape sequence
path = r"D:\Games"
# print(path)

#type(), len(), str()
s1 = "Hello world"
# print(len(s1))

c_id = 101
c_id = str(c_id)
# print(c_id,type(c_id))

name = ""
email = None
# print(type(name),type(email))

#Indexing
# HELLO
#positive index => H-0,E-1,L-2,L-3,O-4
#negative index => H = -1, E = -2, L = -3, L = -4, O = -5
#indexing - adding positions to each character in a string

data = "Gen AI"
# print(data[0],data[3],data[4])
# print(data[-1],data[-3],data[-2])

#Slicing
mail_id = "abc@gmail.com"
# print(len(mail_id))
# print(mail_id[::]) => abc@gmail.com
# print(mail_id[:]) => abc@gmail.com
# print(mail_id[::1]) => abc@gmail.com
# print(mail_id[::-1]) => moc.liamg@cba
# print(mail_id[::2]) => acgalcm
# print(mail_id[::-2]) => mclagca

#Iterating using for loop
# print(mail_id)
"""
for m in mail_id:
    print(m)
"""

#enumerate() - returns both index and its character
"""
for index,char in enumerate(mail_id):
    print(index,":",char)
"""

#Immutability
name = "Python"
# type: ignore # type: ignore # type: ignore # name[0] = "J"
# print(name)

# Traceback (most recent call last):
  # File "D:\Jeshu\Python\01.12.2026\Day5.py", line 77, in <module>
    # name[0] = "J"
    #~~~~^^^
# TypeError: 'str' object does not support item assignment

new_name = "J" + name[1:]
# print(new_name) => Jython

# Concatenation: +
first_name = "Jeshu"
last_name = "Denzil Deve"
full_name = (first_name + " " + last_name)
# print(full_name)

# Repetition: *
# print(full_name*3)

# String methods
# 1.Case conversion: upper(),lower(),capitalize(),title(),swapcase(),casefold()
# 2.Searching methods: find(),index(),count(),startswith(),endswith()
# 3.Removing space methods: strip().lstrip().rstrip()
# 4.Replace and split methods: replace(),split(),rsplit(),partition(),rpartition()
# 5.Joining methods: join()
# 6.Checking methods: isdigit(),isalpha(),isalnum(),isspace(),islower(),isupper(),istitle(),isdecimal(),isnumeric()

# 1.Case conversion: upper(),lower(),capitalize(),title(),swapcase(),casefold()
data = "Gen AI AAA"
"""
print(data.upper())
print(data.lower())
print(data.title())
print(data.capitalize())
print(data.swapcase())
print(data.casefold())
"""

# 2.Searching methods: find(),index(),count(),startswith(),endswith()
"""
print(data.find("gen"))
print(data.find("Gen"))
print(data.index("n"))
print(data.count("g"))
print(data.startswith("A"))
print(data.endswith("A"))
"""

# 3.Removing space methods: strip().lstrip().rstrip()
data = "   Gen AI    AAA    "
"""
print(data.strip())
print(data.lstrip())
print(data.rstrip())
"""

# 4.Replace and split methods: replace(),split(),rsplit(),partition(),rpartition()
data = "Gen AI AAA"
# print(data.replace("Gen AI","Python"))
# print(data.split())
var = "im-mutabli-ty"
# print(var.split("-"))
# print(var.rsplit("-"))
# print(var.partition("-"))
# print(var.rpartition("-"))

# 5.Joining methods: join()
var1 = ["common","example","exercise"]
res = "@".join(var1)
print(res)
# 6.Checking methods: isdigit(),isalpha(),isalnum(),isspace(),islower(),isupper(),istitle(),isdecimal(),isnumeric()
s1 = "Jeshu2003"
"""
print(s1.isalpha())
print(s1.isnumeric())
print(s1.isalnum())
print(s1.isdecimal())
print(s1.isspace())
"""