# Print all the Armstrong numbers in a given range.
# Range will be provided by the user
# Armstrong number is a number that is equal to the sum of cubes of its digits. 
# For example 0, 1, 153, 370, 371 and 407 are the Armstrong numbers.
start = int(input("Enter starting number : "))
end = int(input("Enter ending number : "))

for num in range(start,end+1):
    temp = num
    total = 0

    while temp > 0:
        digit = temp % 10
        total = total + digit**3
        temp = temp//10

    if total == num:
        print(num, end=" ")