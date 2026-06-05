# Program to find LCM

# Enter 2 numbers
number1 = int(input("Enter first number : "))
number2 = int(input("Enter second number : "))

# Store original values
first = number1
second = number2

# Find HCF using  Algorithm
while(second):
    store = second
    second = first % second
    first = store

hcf = first

# Find LCM
lcm = (number1 * number2) // hcf

print("LCM is :", lcm)


