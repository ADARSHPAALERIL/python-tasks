numbers = [10, 20, 10, 30, 10, 40]

count = 0

for i in numbers:
    if i == 10:
        count = count + 1

print(count)



## print even position elements

numbers = [1, 2, 3, 4, 5, 6]

count = 0

for i in numbers:
    count = count + 1

    if count % 2 == 0:
        print(i)

## elemrnts greater than average

numbers = [5, 10, 15, 20, 25]

total = 0

for i in numbers:
    total = total + i

average = total / len(numbers)

for i in numbers:
    if i > average:
        print(i)


##create a sqaure list
numbers = [1, 2, 3, 4, 5]

square = []

for i in numbers:
    square.append(i * i)

print(square)


## second largest

numbers = [10, 20, 30, 40, 50]

largest = numbers[0]
second = numbers[0]

for i in numbers:
    if i > largest:
        second = largest
        largest = i

    elif i > second and i != largest:
        second = i

print(second)


## remove duplicate

numbers = [1, 2, 2, 3, 3, 3, 4]

new_list = []

for i in numbers:
    if i not in new_list:
        new_list.append(i)

print(new_list)



## sum of odd
numbers = [10, 15, 20, 25, 30]

total = 0

for i in numbers:
    if i % 2 != 0:
        total = total + i

print(total)


## positive and negative
numbers = [5, -2, 8, -4, 10, -1]

positive = []
negative = []

for i in numbers:
    if i > 0:
        positive.append(i)

    elif i < 0:
        negative.append(i)

print(positive)
print(negative)




## print elemnts in reverse



