# Sequence = 1/1! + 2/2! + .... + n/n!
n = int(input("Enter nth term : "))

fact = 1
result = 0

for i in range(1,n+1):
    fact = fact * i
    result = result + i/fact
    
print(f"{result}")