#string methods
#type(statements)
# b=23
# print(type(b))
# name="ven"
# print(type(name))


# #adding spaces - to string at center in given spaces
# Name='aditya'
# Name.center(30)
# len(Name.center(50))
# print(Name.center(32))

# #count
# string="yashvi is  trainer"
# substring="i"
# count=string.count(substring)
# print("the count is:",count)

# str="kalpana"
# print(str.count('a'))

# count=string.count(substring,7,19)
# print("the count is:",count)

# #isalnum
# num="thisisstringexample1234566jahvkgbdk"
# print(num.isalnum())

# n="sknbfqhfonvdj"
# print(n.isalpha())

# n="9$$$q284773teiufgkjdabc"
# print(n.isalpha())

# num="123436754890"
# print(num.isdigit())

# num="23gew5"
# print(num.isdigit())

#string manipulation
# Name="vennALa"
# print(Name.upper())
# print(Name.lower())
# print(Name.swapcase())
# print(Name.capitalize())
# reply="this is a string example!!!!"
# print(reply.replace("!","@"))
# print(":".join(reply))
# split="nikki \n is gay \n hhgkugy\n"
# print(split)
# print(split.split())
# print(split.split(' ',2))


# ###lists

# list1=['ssss',5,5.5,40+50]
# print(list1)
# print(list1[0])
# print(list1[3])

# name = "John"
# print("My name is {}".format(name))



# ### conditional statements
# a=23
# b=int(input("enter the input"))
# if a==b:
#     print("both are equal")
# else:
#     print("both are not equal")


##
score=int(input("enter the input"))
age=int(input("enetr the age"))
money=int(input("enter the money"))
if score<=100:
    print("good score")
    if age<=21:
        print("you will win at young age")
        if money>=500:
            print("you are rich")
        else:
            print("you are poor")
    else:
        print("you are older and you will loose")
else:
    print("bad score")



###
# d=str(input("enter the input"))
# c=int(input("enter the input"))
# if c>=18:
#     print(d)
# elif c<75:
#     print(c)
# else:
#     print(c,d)

### Looping statements
# list=[1,2,3,4,5,6,7,8,9,10]
# for i in list:
#     print(i)
#     if i%2==0:
#         print(i)
#     else:
#         print("*")


# ####
# for i in range(1,101):
#     if num==1:
#         print(num)
#     else:
#         count=0
#         for i in range(num,num+1):
#             if num%1==0


for num in range(1, 101):
    if num == 1:
        print(num)
    else:
        count = 0
        for i in range(1, num + 1):
            if num % i == 0:
                count = count + 1
        if count == 2:
            print(num)     
        else:
            print("#")    
        
     
###
# for i in range(1,101):
#     count=0
#     for j in range(1,i+1):
#         if i%j==0:
#             count+=1
#         if count==2:
#             print("#",end=" ")
#         else:
#             print("*",end=" ")


##square pattern
# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print()


###right angle triangle
# for i in range(1,6):   #for i in range(6,0,-1):## for inverted right angle ttriangle
#     for j in range(i):
#          print("*",end=" ")
#     print()


# for i in range(6,0,-1):
#     for j in range(i):
#          print("*",end=" ")
#     print()


###patttern for rhombus
# n = 5
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end=" ")
#     for k in range(2 * i - 1):
#         print("*", end=" ")
#     print()

# for i in range(n - 1, 0, -1):
#     for j in range(n - i):
#         print(" ", end=" ")
#     for k in range(2 * i - 1):
#         print("*", end=" ")
#     print()

# ### hour glass
# rows = int(input("Enter number of rows: "))
# for i in range(rows, 0, -1):
#     print(" " * (rows - i) + "*" * (2 * i - 1))

# for i in range(2, rows + 1):
#     print(" " * (rows - i) + "*" * (2 * i - 1))



# ###left angle pyramid pattern
# # rows = 5

# # # Upper part
# for i in range(rows):
#     for j in range(rows - i - 1):
#         print(" ", end=" ")
#     for k in range(i + 1):
#         print("*", end=" ")
#     print()

# # Lower part
# for i in range(rows - 2, -1, -1):
#     for j in range(rows - i - 1):
#         print(" ", end=" ")
#     for k in range(i + 1):
#         print("*", end=" ")
#     print()

# #### inverted triangle
# rows = 5

# for i in range(rows):
#     for j in range(i):
#         print(" ", end=" ")
#     for k in range(2 * (rows - i) - 1):
#         print("*", end=" ")
#     print()


# ###two inverted triangles

# rows = 5

# for i in range(rows):
#     # Left inverted triangle
#     for j in range(i):
#         print(" ", end=" ")
#     for k in range(2 * (rows - i) - 1):
#         print("*", end=" ")

#     # Middle spacing to prevent merging
#     for s in range(2 * i + 1):
#         print(" ", end=" ")

#     # Right inverted triangle
#     for k in range(2 * (rows - i) - 1):
#         print("*", end=" ")

#     print()


###Enumerate
# a=['apple','banana','mango','cherry','peach']
# for index,value in enumerate(a):
#     print(index,value)

###List comprehention
##printing square of each numbers present in list

# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# square = [] 
# for n in nums:
#     square.append(n * n)
# print(square)

###using list comp
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# square=[n*n for n in nums]
# print(square)

###printing even or odd
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for i in nums:
#     if i%2==0:
#         print("even")
#     else:
#         print("odd")

###using list comp

# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# res=["even" if i%2==0 else"odd"
#      for i in nums]
# print(res)


# ##to print only even without else
# nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# res=[i for i in nums if i%2==0]
# print(res)



##palindrome
list=['apple','gadag','madam','hello',101,1001,123,'america']
for x in list:
    s = str(x)         
    if s == s[::-1]:
        print(x, "is a palindrome")
    else:
        print(x, "is not a palindrome")

##for list comprehension
       
list=['apple','gadag','madam','hello',101,1001,123,'america']
res=[x for x in list if str(x) == str(x)[::-1]]
print(res)
