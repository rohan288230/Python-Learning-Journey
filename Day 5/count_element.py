#List ke positive, negative aur zero elemetnts count karo
L = [0,1,2,3,4,-1,-2,-3,-4,5,6,0]
positive = 0
negative = 0
zero = 0
for num in L:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1
print(f"The count of positive element in {L} : {positive}")
print(f"The count of negative element in {L} : {negative}")
print(f"The count of zero elements in {L} : {zero}")