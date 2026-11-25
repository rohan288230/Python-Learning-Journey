# Write a program that will give you in hand monthly salary after deduction on CTC - HRA(10%), DA(5%), PF(3%) and taxes deduction as below:
# Salary(Lakhs) : Tax(%)
# Below 5 : 0%
# 5-10 : 10%
# 10-20 : 20%
# aboove 20 : 30%
salary = int(input("Enter your annual CTC : "))
hra = (salary * 10)/100
da = (salary * 5)/100
pf = (salary * 3)/100

if salary < 5_00_000:
    tax = 0
elif salary >= 5_00_000 and salary < 10_00_000 :
    tax = 10
elif salary >= 10_00_000 and salary < 20_00_000 :
    tax = 20
else :
    tax = 30
tax_amount = (salary*tax)/100
salary_after_tax_deduction = salary - tax_amount
annual_ctc = salary - tax_amount - hra - da - pf
monthly_inhand_salary = annual_ctc / 12
print("Salary : ",salary)
print("Annual CTC : ", annual_ctc)
print("HRA : ", hra)
print("DA : ", da)
print("PF : " , pf)
print("Tax amount : ", tax_amount)
print("In hand monthly salary : ",monthly_inhand_salary)