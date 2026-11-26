#Fibonacci Series print karo
n = int(input("Enter n numbers : "))
a = 0
b = 1
for i in range(n):
  print(a,end = " ")
  c = a + b
  a = b
  b = c