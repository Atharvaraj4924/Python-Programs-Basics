#Taking input from user:
A=input("Enter any string: ")
length_A=len(A)
for i in range(length_A):
    if A[i] in 'aeiouAEIOU':
        print(A[i], end=' ')