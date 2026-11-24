# Q10:- Given the height, width and breadth of a milk tank, you have to find out how many glasses of milk can be obtained? 
# Assume all the inputs are provided by the user.
# Input:
# Dimensions of the milk tank
# H = 20cm, L = 20cm, B = 20cm
# Dimensions of the glass
# h = 3cm, r = 1cm

H = int(input("Enter height of tank : "))
L = int(input("Enter length of tank : "))
B = int(input("Enter breadth of tank : "))

h = int(input("Enter height of glass : "))
r = int(input("Enter radius of glass : "))
pi = 3.14

tank_volume = H * L * B
glass_volume = pi * r**2 * h

no_of_glass = tank_volume/glass_volume

print("No of glass : ",no_of_glass)