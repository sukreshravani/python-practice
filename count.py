# Program to count number of digits using while loop

num = int(input("Enter a number: "))

count = 0

while num > 0:
    num = num // 10
    count = count + 1

print("Number of digits is:", count)