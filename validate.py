#16. Validate an email format
email=input("enter the email: ")
if '@' in email and '.' in email:
    print("valid email")
else: 
    print("eamil is not valid")
