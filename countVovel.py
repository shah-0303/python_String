#6. Count vowels in a string


name=input("enter the string to count vovels ;:")
count=0

for ch in name:
    if ch  in "aeiou":
        count+=1
print("Vovels count number :", count)

