#List mein even aur odd numbers separate karo.
L = [1,2,3,4,5,6,7,8,9]
odd_list = []
even_list = []
for num in L:
    if num % 2 == 0:
        even_list.append(num)
    else:
        odd_list.append(num)
print(f"Even list : {even_list}")
print(f"Odd list : {odd_list}")