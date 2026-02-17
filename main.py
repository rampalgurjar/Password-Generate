import random
import string

length = int(input("Enter the password length:"))

digit = input("Include the digit (Y/N):")
uppercase =input("Include the upppercase digit (Y/N):")
puncation =input("Include the puncation (Y/N):")

character = ""

if (digit == 'y'):
    character += string.digits
if(uppercase =='y'):
    character += string.ascii_letters
    character += string.ascii_lowercase
    character += string.ascii_uppercase
if(puncation=='y'):
    character += string.punctuation

    password =""

    for i in range(length):
        password += random.choice(character)

print("Strong password is:", password)
     