#Nested lists se saare elements ko ek flat list mein convert karo
L = [[1,2,3],[4,5],[6,7]]
flat_list = []
for sublist in L:
    for num in sublist:
        flat_list.append(num)
print(f"Original list : {L}")
print(f"Flat list : {flat_list}")