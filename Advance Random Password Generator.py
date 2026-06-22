import random

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j',
    'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't',
    'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J',
    'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T',
    'U', 'V', 'W', 'X', 'Y', 'Z'
]
symbols = ['!', '@', '#', '$', '%', '*']

ur_letters = int(input("How many letters do you want in your password?"))
ur_numbers = int(input("How many numbers do you want in your password?"))
ur_symbols = int(input("How many symbols do you want in your password?"))

password_list = []

for i in range(0,ur_letters):
    password_list.append(random.choice(letters))
for i in range(0,ur_numbers):
    password_list.append(random.choice(numbers))
for i in range(0,ur_symbols):
    password_list.append((random.choice(symbols)))

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""

for i in password_list:
    password = password + i

print(password)