#Student pass/fail aur grade calculator
marks = int(input("Enter your marks : "))
if marks < 0 or marks > 100:
    print("Enter valid marks.")
elif marks > 30 :
    print("Pass")
    if marks > 90:
        print("A grade")
    elif marks > 75:
        print("B grade")
    elif marks > 60:
        print("C grade")
    elif marks > 46:
        print("D grade")
    else:
        print("E grade")
else:
    print("Fail")