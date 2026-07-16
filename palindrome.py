#8. Check if a string is a palindrome

txt=input("enter hte string ot check the palindrome :")

if txt==txt[::-1]:
    print("the string is palindrome ", txt)
else: 
    print("the string is not palindorme ", txt)