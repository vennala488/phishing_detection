#creating a variable
a=10
b=15
print(a+b)
print(a-b)
print(a*b)
print(a%b)
print(a/b)
a=3
b=2
print(a//b) #floor division
#comparision operators
a=45
b=78
print(a==b)
print(a!=b)
print(a>b)
print(a>b)
print(a>=b)
print(a<=b)
#assignment operator
a=5
b=6
a=a+b
print(a)

#membership operator
print("y" in "python")
print("Y" in "python")

#identity operator
print("y" in "python")
print("python" in "python")

#pemdas
###datatypes
#integr
print(1)

#float
print('Float')
#list
#indexing
name="kalpana"
print(name)
print(name[5])
print(name[-2])

#slicing
a=[1,2,3,4,5]
print(a[0:3])
print(a[2:4])
print(a[0:4])

name="kalpana.b.lathi"
print(name[0:7])
print(name[:7])
print(name[7:])

#TUPLE
t=("sathvik","bharath")
print(t[0:])  

# #dictonary
# dict={'contriver':'batch 1','vtu':'engineers','cs':'lab'}
# print(dict[vtu  ])

# #strings
# string1="python is a programming language used for ml"
# string2="python is a "programming lang",used for ml"

# #string formatting
# str="my name is-\"vennala"\ i stay in ballari"
# print(str)

str="Thanu"
print('t'+str[1:])
print(str[0:2]+'A'+str[3:])

#string updation
var1='hello world!'
var1
var1+'python'
print('Hello')
print("updated string:-",var1+'python')
print("updated string:-",var1[:6]+'python')

#string formatting
print('%.3f %s is $%d' %(6.4568,'python prasad',1))

print("my name is %s and weight is %d kgs!" % ('Divit',20.5))
print("my name is %s and weight is %f kgs!" % ('Divit',20.5))
print("my name is %s and weight is %.1f kgs!" % ('Divit',20.555))

weight=int(input("enter your weight:"))
