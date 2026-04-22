# here we declared a function named hypotenuse that takes two parameters a and b
# and returns the value of the hypotenuse utilizing the Pythogorean theorem.

def hypotenuse(a,b):
  
    return (a**2 + b**2) ** 0.5

# in this statement I have used the power 0.5 instead of math function sqrt to minimize 
# the use of the import statements etc. 

#usage and test inputs
#here we are calling the function with different values of a and b

print(hypotenuse(2,6))
print(hypotenuse(3,4))
print(hypotenuse(5,12))

# PART 2

#here we have declared a function "my_function_incremental" that takes a number as a parameter
# and increments it value by 1 15 times using a for loop and returns the final value. 

def my_function_incremental(number):
    if number < 15:
        print("Input is less than 15")
    elif number == 15:
        print("Input is 15")
    else:
     for i in range(15):
        number += 1
    return number

#usage and test inputs
print(my_function_incremental(4))
print(my_function_incremental(15))
print(my_function_incremental(16))

# here we have tested our function with different values 