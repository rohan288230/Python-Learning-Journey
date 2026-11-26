#Multiplication table print karo
num = int(input("Enter a number : "))
for i in range(1,11):
    product = i * num
    print(f"{num}*{i}={product}")