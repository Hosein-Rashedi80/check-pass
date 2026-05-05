import getpass
import os
os.system("clear")
username = ""
password = ""
year_of_birth = ""
negativeـpoints = []
positiveـpoints = []
specialـletters = {'!','@','$'}
score = 0
while not username:
    username = input("Please enter your username:")
    if not username:
        print("Username cannot be empty. Please try again.")

while True:
    password = getpass.getpass("Please enter your password:")
    if not password:
        print("Password cannot be empty. Please try again.")
    else :
        break

while True:
    year_of_birth = input("enter your year of birth:")
    if not year_of_birth:
        print("this field can not be empty.Pleas try again.")
    elif year_of_birth.isalpha():
        print("year should be number.")
    elif year_of_birth.isdigit():
        break
    else:
        continue
print(f"Username: {username}")
print(f"Password: {password}")

for i in password:
    if i.isalpha():
        score +=1
        positiveـpoints.append("The password contains English letters.")
        break
for i in password:
    if i.isupper():
        score +=1
        positiveـpoints.append("The password contain uppercase letters")
        break

if len(set(password) & specialـletters) >= 1 :
    score += 1
    positiveـpoints.append("The password contain special characters.")
if username != password :
    score += 1
    positiveـpoints.append("Password is not identical to the username.")
if password != username.swapcase():
    score += 1
    positiveـpoints.append("Password is not the swapcase version of the username")
if len(password) >= 8 :
    score += 1
    positiveـpoints.append("Password length is sufficient.")
if username.count("s") >= 1:
    username_t = username.replace('s','$')
else :
    username_t = ""
if username.count("S") >= 1:
    username_c = username.replace('S','$')
else :
    username_c = ""
if username.count("o") >= 1:
    username_a = username.replace('o','0')
else :
    username_a = ""
if username.count("O") >= 1:
    username_d = username.replace('O','0')
else :
    username_d = ""
if username.count("a") >= 1:
    username_b = username.replace('a','@')
else :
    username_b = ""



if password == username_b or password == username_a or password == username_t or password == username_c or password == username_d:
    ...
else:
    score += 1
    positiveـpoints.append("Password is not a special character version of the username.")

passList = ['123456','12345678','12345','111111','123456789','qwerty','asdfgh','zxcvbnm','password','admin','P@s$w0rd']
p_list =[]
for p in passList:
    if p == password:
        p_list.append(p)
if len(p_list) == 0 :
    score += 1

print("-----------------------------")

print("Positive point")

for pos in positiveـpoints:
    print(pos)

print(f"Final Score: {score} out of 8")

if score <= 4 :
    print("Security Level: Very Weak")
    print("Tip: Your password is too simple and easy to guess. Use a mix of letters, numbers, and\nsymbols.")

if 4 < score < 8 :
    print("Security Level: Medium")
    print("Tip: Your password is fairly securre, but try to avoid using patterns based on your\nusername.")

if score == 8 :
    print("Security Level: Strong")
    print("Congratulations! Your password is highly secure and passed all security checks.")