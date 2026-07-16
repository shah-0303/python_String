#Create a string and print it
name="shah faisal khan"
print(name)

#Print each character using indexing

firstName="shah"
for i in firstName:
    print(i)

'''
OR
for i in range(len(firstName)):
    print(firstName[i])

'''

#3. Print the first and last character
print("this is the first character", firstName[0])
print('this is the last character :', firstName[-1])

#4. Reverse a string using slicing
print("reverse the string :", firstName[::-1])