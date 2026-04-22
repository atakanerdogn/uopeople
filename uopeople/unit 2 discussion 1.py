#1 
def function(x):
    return x

print(function(5))
# Output: 5

# Here we can see the function is called with an argument
# whose parameter is x

#2

x = "Alice"
def function(x):
    return x
print(function(x))
#output: Alice

x = 14
def function(x):
    return x
print(function(x))
#output: 14

x = 15 + 5
def function(x):
    return x
print(function(x))
#output: 20

# Here I called the function three times: first one with a variable, then a value and lastly with an expression

#3 
#def hello():
    name = "Atakan"
    return "Greetings " + name

#hello(name)

# Here we get a name error because the 
# variable is not defined outside the function scope

#4 
def hello(name):
    return "Greetings " + name
print(hello("Atakan"))

# Here the previous error is fixed by passing the variable as an argument

#5 
name = "Bob"
def hello(name):
  name = "Atakan"
  return "Greetings " + name
print(hello(name))
