# Operators
a = 10
b = 3
sum_result = a + b         # Addition
mul_result = a * b         # Multiplication
div_result = a / b         # Division
mod_result = a % b         # Modulus

print("Sum:", sum_result)
print("Multiplication:", mul_result)
print("Division:", div_result)
print("Modulus:", mod_result)

# Lambda function
square = lambda x: x * x
print("Square of 5 using lambda:", square(5))

# Arrays (lists in Python) and array functions
arr = [1, 2, 3, 4, 5]
print("Original array:", arr)
arr.append(6)              # Add element at index end
print("After append:", arr)
arr.remove(2)              # Remove element at index 2
print("After remove:", arr)
print("Array length:", len(arr))
print("Array sum:", sum(arr))

# Scope demonstration
x = "global"

def scope_demo():
    x = "local"
    print("Inside function, x =", x)

scope_demo()
print("Outside function, x =", x)