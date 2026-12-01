#List se duplicate elements remove karo, order preserve karte hue.
L = [10,20,30,40,10,20,50,60]
unique_list = []
for num in L:
    if num not in unique_list:
        unique_list.append(num)
print(unique_list)