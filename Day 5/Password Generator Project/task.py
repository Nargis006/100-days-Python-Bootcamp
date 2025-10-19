import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = 4
nr_symbols = 3
nr_numbers = 4

password = ""
passwordLength = nr_letters + nr_symbols + nr_numbers

for number in range(0, nr_letters):
    password+= random.choice(letters)
for number in range(0, nr_numbers):
    password+= random.choice(numbers)
for number in range(0, nr_symbols):
    password+= random.choice(symbols)
if len(password) == passwordLength:
    passwordList = list(password)
    print("".join(passwordList))



#print(password)










