#List ke saare zeros ko end mein shift karo
L = [0,10,20,30,0,44,56,0,85,0,78,6,9,3]
result = []
zero_count = 0

for num in L:
    if num == 0:
        zero_count += 1
    else:
        result.append(num)
for i in range(zero_count):
    result.append(0)
print(f"Original List : {L}")
print(f"Updated List : {result}")