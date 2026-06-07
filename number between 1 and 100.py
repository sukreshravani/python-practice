# Program to check whether a number is between 1 and 100

num = int(input("Enter a number: "))

if num >= 1:
    if num <= 100:
        print("Number is within the range")
    else:
        print("Number is greater than 100")
else:
    print("Number is less than 1")