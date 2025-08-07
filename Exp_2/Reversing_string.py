#Enter any string:
# Program to reverse a string
A= input("Enter any string: ")  # Taking input from user
reversed_string= ""
# Reversing the string using a for while loop 
length = len(A)  # Finding the length of the string
while length > 0:
    length -= 1  # Decrementing the length
    reversed_string += A[length]  # Adding the character at the current index to the reversed string    
# Displaying the reversed string    
print("Reversed string is:", reversed_string)  # Printing the reversed string
# Note: The string can be reversed using slicing as well, but this method demonstrates the use