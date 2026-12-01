# List mein maximum aur minimum element find karo.
L = [1,2,2,3,435,234,45,23,234]
#Option 1
# print(f"The maximum element in {L} : {max(L)}")
# print(f"The minimum element in {L} : {min(L)}")

#Option 2
maximum = L[0]
minimum = L[0]
for i in L:
    if i > maximum:
        maximum = i
    if i < minimum:
        minimum = i
print(f"The maximum element in the {L} : {maximum}")
print(f"The minimum element in the {L} : {minimum}")