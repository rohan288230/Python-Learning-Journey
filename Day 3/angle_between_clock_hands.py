# Calculate the angle between the hour hand and minute hand.
# Note: There can be two angles between hands; we need to print a minimum of two. 
# Also, we need to print the floor of the final result angle. 
# For example, if the final angle is 10.61, we need to print 10.
# Input:
# H = 9 , M = 0
# Output:
# 90
# Explanation:
# The minimum angle between hour and minute hand when the time is 9 is 90 degress.

# Minute angle - minute hand har minute me 6 degree move karta hai 
# minute angle = minute * 6
# Hour angle - Hour hand har hour mein 30° aur har minute mein 0.5° move karti hai
# Hour angle = (H \times 30) + (M \times 0.5)
# Dono ke beech ka minimum angle: Angle = Hour angle - Minute angle
# Agar angle 180° se greater hai, toh:
# Angle = 360 - Angle
import math 

minute = int(input("Enter minutes : "))
hour = int(input("Enter hours : "))

minute_angle = minute * 6
hour_angle = (hour * 30) +  (minute * 0.5) 

angle = hour_angle - minute_angle

if angle > 180:
    angle = 360 - 180
print(math.floor(angle))