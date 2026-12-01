#Ek list ke common elements doosri list ke saath find karo
L1 = [19,23,46,56,34,86,25]
L2 = [23,37,45,77,34,65,19]
common_list = []
for i in L1:
    for j in L2:
        if i == j:
            common_list.append(i)
print(f"The common list : {common_list}")