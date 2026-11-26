#1 se n numbers ka sum calculate karo
n = int(input("Enter nth term : "))
total = 0
for i in range(1,n+1):
    total += i
print(f"Sum of n numbers : {total}")