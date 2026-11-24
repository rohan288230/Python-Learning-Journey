# Write a program to find the euclidean distance between two coordinates.Take both the coordinates from the user as input.
import math
# Point A coordinates
x1 = int(input("Enter x1 : "))
y1 = int(input("Enter y1 : "))

# Point B coordinates 
x2 = int(input("Enter x2 : "))
y2 = int(input("Enter y2 : "))

distance = math.sqrt((x2-x1)**2+(y2-y1)**2)
print("Euclidean distance = ",distance)