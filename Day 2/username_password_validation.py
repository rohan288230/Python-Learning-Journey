correct_username = "admin"
correct_password = "python123"
username = input("Enter username: ").strip()
password = input("Enter password: ").strip()
if not username or not password:
    print("Username and password cannot be empty.")
elif username == correct_username and password == correct_password:
    print("Login successful.")
else:
    print("Invalid username or password.")