#List ke har element ki frequency count karo
L = [10,20,30,40,50,10,20,50,60,70,60]
checked = []
for num in L:
    if num not in checked:
        count = 0
        checked.append(num)
        for i in L:
            if num == i:
                count += 1
        print(f"{num} : {count}")