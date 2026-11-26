#Factorial calculate karo
# Write code here
n = int(input("Enter nth number : "))
fact = 1
for i in range(1,n+1):
  fact = fact * i
print("Factorial :",fact)