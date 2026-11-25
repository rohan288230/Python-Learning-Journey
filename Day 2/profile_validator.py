#Profile validator : name , age and email
name = input("Enter name : ").strip()
age = input("Enter age : ").strip()
email = input("Enter email : ").strip()
if not name:
    print("Please enter name. Name cannot be empty.")
elif not age.isdigit():
    print("Age must be whole number.")
elif not email or not "@" in email or not "." in email.split("@")[-1]:
    print("Enter right email.")
else:
    print("Profile is valid.")
    print(f"Name : {name}")
    print(f"Age : {age}")
    print(f"Email : {email}")