# age = int(input("Enter your age: "))

# if age >= 18:
#     test = input("Have you completed the driving test ")

#     if test == "yes":
#         print("License Approved")
#     else:
#         print("Driving Test Pending")

# else:
#     print("Not Eligible")









age = int(input("Enter age: "))

if age < 18:
    print("Not Eligible")

elif age >= 18:
    test = input("Driving test completed?")

    if test == "yes":
        print("License Approved")
    else:
        print("Driving Test Pending")
