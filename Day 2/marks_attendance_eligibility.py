#Marks and attendance ke basis par eligibility
marks = int(input("Enter marks : "))
attendance = int(input("Enter your attendance : "))
if marks < 50 or attendance < 75 :
    print("Not eligible")
else:
    print("Eligible")