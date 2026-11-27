# ### A robot moves in a plane starting from the original point (0,0). 
# The robot can move toward UP, DOWN, LEFT and RIGHT with a given steps.
# The trace of robot movement is shown as the following:
# UP 5
# DOWN 3
# LEFT 3
# RIGHT 2
# !
# > The numbers after the direction are steps.
# > ! means robot stop there.
# **Please write a program to compute the distance from current position after a sequence of movement and original point.**
# *If the distance is a float, then just print the nearest integer.*
# Example:
# Input:
# UP 5
# DOWN 3
# LEFT 3
# RIGHT 2
# !
# Output:
# 2
import math

x = 0
y = 0

while True:
    movement = input("Enter movement : ")
    
    if movement == "!":
        break
    
    direction , steps = movement.split()

    steps = int(steps)
    direction = direction.upper()

    if direction == "UP":
        y += steps
    elif direction == "DOWN":
        y -= steps
    elif direction == "LEFT":
        x -= steps
    elif direction == "RIGHT":
        x += steps

distance = math.sqrt((x**2)+(y**2))

print(round(distance))