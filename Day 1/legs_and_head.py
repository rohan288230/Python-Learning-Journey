# Write a program that will tell the number of dogs and chicken are there when the user will 
# provide the value of total heads and legs.
# For example: Input: heads -> 4 legs -> 12
# Output: dogs -> 2 chicken -> 2
h = int(input("Enter no of heads : ")) #heads
l = int(input("Enter no of legs : ")) #legs
d = (l - 2*h)//2 #dogs
c = h - d #chickens
print("No of chickens : ",c)
print("No of dogs : ",d)