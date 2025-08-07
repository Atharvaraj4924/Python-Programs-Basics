#Enter any number:
A=int(input("Enter any number: "))
count=0
for i in range(1,A+1):
    if A%i==0:
        count+=1 
if count>2 or A==1:
    print("Number is not prime")
else:
    print("Number is prime")