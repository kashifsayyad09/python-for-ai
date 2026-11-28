# Typecasting is the process of converting a variable from one data type to another data type.
a = 31 # <class 'int'>
a = 35.2  # <class 'float'>
a = "Ali"  # <class 'str'>
a = True #  <class 'bool'>

# converting string to float

a = "40.5"
b = float(a) 
t = type(b) # <class 'float'>
print(t)

# converting int to float
a = 31 
b = float(a)
t = type(b) # <class 'float'>
print(t)
print(b)

# converting bool to string
x = True
z = str(x)
y = type(z) # <class 'str'> 
print(y)
print(z)
