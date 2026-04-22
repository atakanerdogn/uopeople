number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))

def division(num1, num2):
    if num2 == 0:
        return "NO division by zero is allowed."
    else:
        return num1 / num2

print(division(number1, number2))

def division2(num1,num2):
    try:
        result = num1/num2
    except ZeroDivisionError:
        return "NO division by zero is allowed."
    else:
        return result
    
print(division2(number1, number2))

def division3(num1,num2):
    if number2 == 0:
        raise ValueError("NO division by zero is allowed.")
    return num1/num2

print(int(division3(number1, number2)))