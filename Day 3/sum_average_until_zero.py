# Write a program that keeps on accepting a number from the user until the user enters Zero. 
# Display the sum and average of all the numbers.
num = int(input("Enter a number : "))
total = 0
count = 0

while num != 0:
  total = total + num
  count += 1
  
  num = int(input("Enter a number : "))

if count > 0:
  average = total/count

  print("Total :",total)
  print("Average : ",average)
else:
  
  print("No number is entered.")
