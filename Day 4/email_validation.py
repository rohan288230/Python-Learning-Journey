#Email input ka basic validation karo
email = input("Enter email : ").strip().lower()
if email and "@" in email and "." in email.split("@")[-1]:
    print("Valid email.")
else:
    print("Please enter vaild email.")