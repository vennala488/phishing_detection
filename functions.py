# ###functions
# def sum(a,b):
#     return a+b
# res=sum(23,12)
# print(res)

# def hello():
#     print("jai balayya")
# hello()

##types of parameter
#positional argument/parameter
# def greet(name,age):
#     print("my name is",name,"and my age is",age)
# greet("vennala",21)

# ##default parameter
# def name(name="vennala",age=21):
#     print(f"my name is{name} and my age is {age}")
# name()

# # ##arbitary positional parameter(*ARGS)
# def total(*numbers):
#     print(sum(numbers))
# total(1,2,3,4,5,6,7,8,9,10)

# ##arbitary keyword parameters(**KWARGS)(to print a dictionary using functions)
# def sum(**KWARGS):
#     print(KWARGS)
# sum(name="vennala",age=21)


#combination of all types
# def student(name="vennu", age=21, *numbers, **kwargs):
#     print(f"{name} is {age} years old")
#     print(sum(numbers))
#     print(kwargs)
# student("vennu",21, 1,2,3,4,5,6,7,8,9,10,names="vaish")


# ###prime number using functions
# def prime(num):
#     count = 0
#     for i in range(1, num + 1):
#         if num % i == 0:
#             count += 1
#     if count == 2:
#         print("Prime number")
#     else:
#         print("Not a prime number")
# num = int(input("Enter a number: "))
# prime(num)

# (Factorial Series")
for n in range(1, 8):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print("Factorial of", n, "=", fact)


# (Fibonacci")
a = 0
b = 1
for i in range(10):
    print(a)
    c = a + b
    a = b
    b = c