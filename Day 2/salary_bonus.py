#Salary bonus eligibility
salary = int(input("Enter your salary : "))
experience = int(input("Enter your experience : "))
if salary <= 10_000 or experience <= 1:
    print("Not eligible for bonus.")
elif salary > 10_000 and salary < 30_000:
    print("5 % bonus")
else :
    print("10 % bonus")