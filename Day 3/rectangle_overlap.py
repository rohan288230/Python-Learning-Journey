# Given two rectangles, find if the given two rectangles overlap or not. 
# A rectangle is denoted by providing the x and y coordinates of two points: 
# the left top corner and the right bottom corner of the rectangle. 
# Two rectangles sharing a side are considered overlapping. 
# (L1 and R1 are the extreme points of the first rectangle and L2 and R2 are the extreme points of the second rectangle).
# Note: It may be assumed that the rectangles are parallel to the coordinate axis.

#Rectangle 1 
x1 = int(input("Enter L1 x : "))
y1 = int(input("Enter L1 y : "))
x2 = int(input("Enter R1 x : "))
y2 = int(input("Enter R1 y : "))

#Rectangle 2
x3 = int(input("Enter L2 x : "))
y3 = int(input("Enter L2 y : "))
x4 = int(input("Enter R2 x : "))
y4 = int(input("Enter R2 y : "))

if x2 < x3 or x4 < x1 or y3 < y2 or y1 < y4:
    print("Rectangle do not overlap.")
else:
    print("Rectangle overlap.")