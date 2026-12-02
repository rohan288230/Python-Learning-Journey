#List ko left ya right side se rotate karo
L = [10,20,30,40,50,60,70,80,90]
k = int(input("Enter no of rotation : "))
k = k % len(L)

left_rotation = L[k:] + L[:k]
right_rotation = L[-k:] + L[:-k]

print(f"Original List = {L}")
print(f"Right Rotation = {right_rotation}")
print(f"Left Rotation = {left_rotation}")