# Given the first 2 terms of an Arithmetic Series.Find the Nth term of the series. Assume all inputs are provided by the user.
a = int(input("Enter first no of series : "))
b = int(input("Enter second no of series : "))
n = int(input("Enter no of Nth terms : "))
d = b - a
an = a + (n-1)*d
print("The Nth term of the series : ",an)