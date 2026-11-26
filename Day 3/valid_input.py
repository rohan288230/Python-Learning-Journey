#User se valid posititve number milne tak input lete raho
num = int(input("Enter a positive number : "))
while num <= 0:
    print("Enter a valid positive number.")
    num = int(input("Enter a positive number : "))
print(f"Valid number : {num}")