#Second-largest distinct number find karo
L = [20,34,23,54,37,97,177,223,234,2345]
largest = None
second_largest = None
for num in L:
    if largest is None or num > largest:
        second_largest = largest
        largest = num
    elif num != largest and (second_largest is None or num > second_largest):
        second_largest = num
print(f"The second largest distinct number in {L} : {second_largest}")