list1 = [1, 2, 3, 4, 5]
print(list1)
print(len(list1))
print(list1[0])
print(list1[-1])

list1.append(6)
print(list1)

list1.insert(0, 0)
print(list1)

list1.remove(3)
print(list1)

list1.pop()
print(list1)

list2 = [10, 20, 30]
list1.extend(list2)
print(list1)

if 2 in list1:
    print("2 is present")
else:
    print("2 is not present")

a = 10
if a > 5:
    print("Greater than 5")
else:
    print("Less or equal to 5")

b = -3
if b > 0:
    print("Positive")
else:
    print("Negative")

c = 75
if c >= 90:
    print("Grade A")
elif c >= 70:
    print("Grade B")
elif c >= 50:
    print("Grade C")
else:
    print("Fail")

d = 15
if d > 10:
    if d < 20:
        print("Between 10 and 20")
    else:
        print("Greater than or equal to 20")
else:
    print("10 or less")

for i in list1:
    print(i)

for i in range(5):
    print(i)

sum_value = 0
for i in list1:
    sum_value += i
print(sum_value)

even_list = []
for i in list1:
    if i % 2 == 0:
        even_list.append(i)
print(even_list)

odd_list = []
for i in list1:
    if i % 2 != 0:
        odd_list.append(i)
print(odd_list)

marks = [35, 55, 65, 85, 95]
for m in marks:
    if m >= 90:
        print("A")
    elif m >= 75:
        print("B")
    elif m >= 50:
        print("C")
    else:
        print("Fail")

numbers = []
for i in range(1, 11):
    numbers.append(i)
print(numbers)

for n in numbers:
    if n % 2 == 0:
        print("Even")
    else:
        print("Odd")

data = [5, 15, 25, 35, 45]
for x in data:
    if x < 10:
        print("Small")
    elif x < 30:
        print("Medium")
    else:
        print("Large")

matrix = [[1, 2], [3, 4], [5, 6]]
for row in matrix:
    for item in row:
        print(item)

ages = [5, 15, 25, 65]
for age in ages:
    if age < 13:
        print("Child")
    elif age < 20:
        print("Teen")
    elif age < 60:
        print("Adult")
    else:
        print("Senior")

listA = [1, 2, 3]
listB = [4, 5, 6]
listC = listA + listB
print(listC)

listC[0] = 100
print(listC)

print(listC.count(5))
print(listC.index(5))

listC.reverse()
print(listC)

listC.sort()
print(listC)

min_value = listC[0]
for i in listC:
    if i < min_value:
        min_value = i
print(min_value)

max_value = listC[0]
for i in listC:
    if i > max_value:
        max_value = i
print(max_value)

empty_list = []
if not empty_list:
    print("List is empty")

if listC:
    print("List is not empty")

for i in range(3):
    for j in range(2):
        print(i, j)

big_numbers = []
for i in range(1, 51):
    if i % 10 == 0:
        big_numbers.append(i)
print(big_numbers)

for num in big_numbers:
    if num > 30:
        print("Greater than 30")
    else:
        print("30 or less")

x = 8
if x > 0:
    if x % 2 == 0:
        print("Positive Even")
    else:
        print("Positive Odd")
else:
    print("Negative")

for i in range(1, 21):
    if i == 10:
        print("Ten")
    else:
        print(i)

numbers2 = [11, 22, 33, 44, 55]
total = 0
for n in numbers2:
    total += n
print(total)

average = total / len(numbers2)
print(average)

if average > 30:
    print("High Average")
else:
    print("Low Average")

list10 = [2, 4, 6, 8, 10]
print(list10)

for value in list10:
    if value > 5:
        print("Greater than 5")
    else:
        print("5 or less")

count = 0
for value in list10:
    count += 1
print(count)

sum10 = 0
for value in list10:
    sum10 += value
print(sum10)

avg10 = sum10 / len(list10)
print(avg10)

if avg10 > 5:
    print("Average greater than 5")
else:
    print("Average small")

list11 = []
for i in range(1, 16):
    list11.append(i)
print(list11)

for num in list11:
    if num % 3 == 0:
        print("Multiple of 3")
    elif num % 2 == 0:
        print("Even")
    else:
        print("Other")

list12 = [5, 10, 15, 20, 25]
print(list12)

for item in list12:
    if item >= 20:
        print("High")
    else:
        print("Low")

nested_list = [[1, 2, 3], [4, 5, 6]]
for row in nested_list:
    for element in row:
        if element % 2 == 0:
            print("Even element")
        else:
            print("Odd element")

numbers3 = [3, 6, 9, 12, 15]
print(numbers3)

for n in numbers3:
    if n % 3 == 0:
        print("Divisible by 3")

list13 = [7, 14, 21, 28]
print(list13)

for num in list13:
    if num > 20:
        print("Above 20")
    else:
        print("Below or equal 20")

value_check = 18
if value_check > 10:
    if value_check < 20:
        print("Between 10 and 20")
    else:
        print("Above 20")
else:
    print("10 or less")

list14 = [1, 3, 5, 7, 9]
print(list14)

for num in list14:
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

list15 = []
for i in range(5):
    list15.append(i * 2)
print(list15)

for num in list15:
    if num == 4:
        print("Four found")
    else:
        print(num)

list16 = [12, 24, 36, 48]
print(list16)

minimum = list16[0]
for num in list16:
    if num < minimum:
        minimum = num
print(minimum)

maximum = list16[0]
for num in list16:
    if num > maximum:
        maximum = num
print(maximum)

list17 = [2, 3, 5, 7, 11]
print(list17)

for num in list17:
    if num > 10:
        print("Greater than 10")
    else:
        print("10 or less")

list18 = [4, 8, 12, 16]
print(list18)

for num in list18:
    if num % 4 == 0:
        print("Multiple of 4")

list19 = []
for i in range(1, 11):
    if i % 2 == 0:
        list19.append(i)
print(list19)

list20 = [100, 200, 300]
print(list20)

total20 = 0
for num in list20:
    total20 += num
print(total20)

if total20 > 500:
    print("Large total")
else:
    print("Small total")

for i in range(3):
    for j in range(3):
        print(i, j)

list21 = [9, 18, 27, 36]
print(list21)

for num in list21:
    if num % 9 == 0:
        print("Divisible by 9")

list22 = ["a", "b", "c"]
print(list22)

for char in list22:
    print(char)

if "a" in list22:
    print("a found")
else:
    print("a not found")

list23 = [1, 4, 9, 16]
print(list23)

for num in list23:
    if num > 10:
        print("Greater than 10")
    else:
        print("10 or less")

list24 = []
for i in range(1, 6):
    list24.append(i * i)
print(list24)

for num in list24:
    if num % 2 == 0:
        print("Even square")
    else:
        print("Odd square")

list25 = [30, 60, 90]
print(list25)

for num in list25:
    if num >= 60:
        print("High value")
    else:
        print("Low value")

list26 = [5, 10, 15, 20]
print(list26)

for num in list26:
    if num % 5 == 0:
        print("Multiple of 5")
    else:
        print("Not multiple of 5")

list27 = []
for i in range(1, 6):
    list27.append(i + 10)
print(list27)

for value in list27:
    if value > 12:
        print("Greater than 12")
    else:
        print("12 or less")

list28 = [2, 3, 4, 5]
print(list28)

product = 1
for num in list28:
    product *= num
print(product)

if product > 50:
    print("Large product")
else:
    print("Small product")

list29 = [8, 16, 24, 32]
print(list29)

for num in list29:
    if num >= 20:
        print("Above or equal 20")
    else:
        print("Below 20")

list30 = []
for i in range(1, 11):
    if i % 3 == 0:
        list30.append(i)
print(list30)

for num in list30:
    if num == 9:
        print("Nine found")
    else:
        print(num)

list31 = [11, 22, 33, 44]
print(list31)

total31 = 0
for num in list31:
    total31 += num
print(total31)

average31 = total31 / len(list31)
print(average31)

if average31 > 25:
    print("Average greater than 25")
else:
    print("Average 25 or less")

list32 = [1, 1, 2, 2, 3, 3]
print(list32)

print(list32.count(1))
print(list32.count(2))

list32.reverse()
print(list32)

list32.sort()
print(list32)

list33 = []
for i in range(5):
    for j in range(2):
        list33.append(i + j)
print(list33)

list34 = [50, 40, 30, 20, 10]
print(list34)

list34.sort()
print(list34)

for num in list34:
    if num < 25:
        print("Less than 25")
    else:
        print("25 or more")

list35 = ["apple", "banana", "cherry"]
print(list35)

for fruit in list35:
    if fruit == "banana":
        print("Banana found")
    else:
        print(fruit)

list36 = []
for i in range(1, 6):
    list36.append(i * 5)
print(list36)

for value in list36:
    if value >= 15:
        print("Greater or equal 15")
    else:
        print("Less than 15")

list37 = [100, 200, 300, 400]
print(list37)

max37 = list37[0]
for num in list37:
    if num > max37:
        max37 = num
print(max37)

min37 = list37[0]
for num in list37:
    if num < min37:
        min37 = num
print(min37)

list38 = []
for i in range(1, 8):
    if i % 2 != 0:
        list38.append(i)
print(list38)

for num in list38:
    if num > 3:
        print("Greater than 3")
    else:
        print("3 or less")

list39 = [9, 19, 29, 39]
print(list39)

list41 = [1, 3, 5, 7, 9]
print(list41)

for num in list41:
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")

list42 = []
for i in range(1, 6):
    list42.append(i * 4)
print(list42)

for value in list42:
    if value > 10:
        print("Greater than 10")
    else:
        print("10 or less")

list43 = [12, 18, 24, 30]
print(list43)

for num in list43:
    if num % 6 == 0:
        print("Divisible by 6")
    else:
        print("Not divisible by 6")

total43 = 0
for num in list43:
    total43 += num
print(total43)

list44 = []
for i in range(1, 11):
    if i % 2 == 0:
        list44.append(i)
print(list44)

for num in list44:
    if num == 8:
        print("Eight found")
    else:
        print(num)

list45 = [5, 15, 25, 35]
print(list45)

for value in list45:
    if value < 20:
        print("Less than 20")
    elif value == 25:
        print("Equal to 25")
    else:
        print("Greater value")

list46 = []
for i in range(3):
    for j in range(3):
        list46.append(i + j)
print(list46)

list47 = [100, 50, 150, 200]
print(list47)

largest = list47[0]
for num in list47:
    if num > largest:
        largest = num
print(largest)

smallest = list47[0]
for num in list47:
    if num < smallest:
        smallest = num
print(smallest)

list48 = ["red", "green", "blue"]
print(list48)

for color in list48:
    if color == "green":
        print("Green found")
    else:
        print(color)

list49 = []
for i in range(1, 6):
    list49.append(i ** 2)
print(list49)

for num in list49:
    if num > 10:
        print("Square greater than 10")
    else:
        print("Square 10 or less")

list50 = [2, 4, 8, 16]
print(list50)

product50 = 1
for num in list50:
    product50 *= num
print(product50)

if product50 > 100:
    print("Large product")
else:
    print("Small product")

list51 = []
for i in range(1, 11):
    if i % 5 == 0:
        list51.append(i)
print(list51)

for num in list51:
    if num == 10:
        print("Ten found")
    else:
        print(num)








# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print("*",end=" ")
#     print()

lisr = ['apple', 'gadag', 'madam', 'hello', 101, 1001, 123, 'america']

result = [
    f"{item} is a palindrome" if str(item) == str(item)[::-1]
    else f"{item} is not a palindrome"
    for item in lisr
]

for r in result:
    print(r)


lisr = ['apple', 'gadag', 'madam', 'hello', 101, 1001, 123, 'america']

res = [item for item in lisr if str(item) == str(item)[::-1]]

print(res)
