# 4. Create a Python function to calculate factorial of a number using recursion

def factorial(num):
    if num == 0 or num == 1:   
        return 1
    else:
        return num * factorial(num - 1)  


num = int(input("Enter a number: "))
print(f"Factorial is: {factorial(num)}")