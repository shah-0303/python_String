'''. Password Strength Checker

Rules:

Minimum 8 characters
At least one uppercase letter
At least one lowercase letter
At least one digit
At least one special character
'''

password=input("enter a password ::")
upper=False
lower=False
digit=False
specialCh=False
 
for ch in password:
    if ch.isupper():
        lower=True
    elif ch.isupper():
        upper=True
    elif ch.isupper():
        digit=True
    else:
        specialCh=True

if len(password) >=8 and upper and lower and digit and specialCh:
    print("strong password ")
else:
    print("weak password")