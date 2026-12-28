
## QUESTION 1 TUPLE


students = ["Anu", "Rahul", "Arun", "Meera", "Riya"]


marks = (85, 92, 78, 95, 88)


print(students)

print(students[0])


print( students[-1])


print( max(marks))


print( min(marks))

print( len(students))

print( len(marks))




## Question 2 TUPLE
numbers = [10, 20, 30, 40, 50]
values = (10, 20, 30, 40, 50)

numbers[1] = 100
print( numbers)

values_list = list(values)

values= tuple(values_list)
print( values)

numbers.append(60)
print(numbers)


## Qustion 3 TUPLE

numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers_tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)


for i in numbers_list: ##1 
    if i % 2 == 0:
        print(i)


total = 0 ## 2
for i in numbers_list:
    total += i
print( total)


count = 0  ##3
for i in numbers_list:
    if i > 5:
        count += 1
print( count)




 ## Question 4 TUPLE

fruits = ["apple", "banana", "orange", "mango"]
colors = ("red", "green", "blue", "yellow")

#changingg  list into tuple
fruits_tuple = tuple(fruits)

# changng tuple into list
colors_list = list(colors)


colors_list.append("grapes")

print( fruits_tuple)

print( colors_list)




## QUESTION 5 TUPLE


list1 = [10, 20, 30, 40, 50]
tuple1 = (30, 40, 50, 60, 70)


common = []
for i in list1:
    if i in tuple1:
        common.append(i)
print("Common Elements:", common)



only_list = []
for i in list1:
    if i not in tuple1:
        only_list.append(i)
print( only_list)




only_tuple = []
for i in tuple1:
    if i not in list1:
        only_tuple.append(i)
print( only_tuple)


print("Total Common Elements:", len(common))