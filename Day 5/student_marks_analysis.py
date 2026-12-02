# #Student marks ki list se highest scorer, average marks aur passing student calculate karo.
L = [["Rohan",50],["Aman",45],["Abhishek",55],["Vinit",25],["Sachin",60]]
highest_scorer = L[0][0]
highest_marks = L[0][1]
total = 0
passing_student = 0
passing_marks = 30

for student in L:
    name = student[0]
    marks = student[1]

    total += marks
    if marks > highest_marks:
        highest_marks = marks
        highest_scorer = name
    if marks > passing_marks:
        passing_student +=1
print(f"Highest scorer : {highest_scorer}")
print(f"Average marks : {total/len(L)}")
print(f"No of passing students : {passing_student}")