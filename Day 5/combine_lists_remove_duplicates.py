#Do list ko combine karke duplicate free list banao
L1 = [10,20,30,40,50]
L2 = [10,30,50,70,90]
L = L1 + L2
duplicate_free = []
for num in L:
    if num not in duplicate_free:
        duplicate_free.append(num)
print(f"Duplicate free list : {duplicate_free}") 