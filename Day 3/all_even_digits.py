# Write a program, which will find all such numbers between 1000 and 3000 (both included) 
# such that each digit of the number is an even number. 
# The numbers obtained should be printed in a space-separated sequence on a single line.
for i in range(1000,3001):
  num = str(i)
  if all(int(digit) % 2 == 0 for digit in num):
    print(i,end=" ")