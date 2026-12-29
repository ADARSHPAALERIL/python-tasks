

## QUSTION DICTIONARY 1

student = {
    "name": "Anu",
    "age": 20,
    "course": "Python"
}
for i, j in student.items():
    print(i, "::",j)



## QUSTION DICTINRY 2

students = {
    "Anu": 85,
    "Rahul": 90,
    "Arun": 78
}
for name in students:
    print(name)


## QUESTION DICTIONARY 3 


marks = {
    "Python": 80,
    "Java": 75,
    "HTML": 90
}
total = 0
for i in marks.values():
    total += i
print( total)




## QUESTION DICTIONARY 4

numbers = {
    "a": 10,
    "b": 15,
    "c": 20,
    "d": 7,
    "e": 8
}

for i, j in numbers.items():
    if j % 2 == 0:
        print(i,"::", j, "is Even")
    else:
        print(i, ":", j, "is Odd")




## QUSTION DICTIONARY 5

students = {
    "Anu": 20,
    "RAM": 21,
    "AKHIL": 22,
    "KUMAR": 19,
    "RIYAS": 24
}

print("Students with Even value :")
for i,j in students.items():
    if j % 2 == 0:
        print(i, "::",j)

print("Students with Odd value:")
for i,j in students.items():
    if j % 2 != 0:
        print(i, "::",j)
