def factorial(omg):
    if omg == 0 or omg == 1:
        return 1
    else:
        return omg * factorial(omg - 1)
num = int(input("Enter a number to calculate its factorial: "))
result = factorial(num)
print(f"The factorial of {num} is {result}")