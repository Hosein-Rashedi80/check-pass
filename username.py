#HosseinRashed
import getpass
username = ""
negativeـpoints = []
positiveـpoints = []
lowercase = {'a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z'}
uppercase = {'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'}
specialـletters = {'!','@','$'}
score = 7
while not username:
    username = input("Please enter your username:")
    if not username:
        print("Username cannot be empty. Please try again.")
password = ""
while True:
    password = getpass.getpass("Please enter your password:")
    if not password:
        print("Password cannot be empty. Please try again.")
    else :
        break
year_of_birth = ""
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
if len(set(password) & lowercase) > 1 or len(set(password) & uppercase) > 1:
    score += 1
    positiveـpoints.append("The password contains English letters.")
else :
    negativeـpoints.append("Password does not contain any English letters.")
if len(set(password) & uppercase) < 1 :
    score -= 1
    negativeـpoints.append('Password does not contain any uppercase letters.')
else :
    positiveـpoints.append("The password contain uppercase letters")
if len(set(password) & specialـletters) < 1 :
    score -= 1
    negativeـpoints.append('Password does not contain any special characters')
else :
    positiveـpoints.append("The password contain special characters.")
if username == password :
    score -= 1
    negativeـpoints.append('Password is identical to the username.')
else :
    positiveـpoints.append("Password is not identical to the username.")
if password == username.swapcase():
    score -= 1
    negativeـpoints.append('Password is the swapcase version of the username.')
else:
    positiveـpoints.append("Password is not the swapcase version of the username")
if len(password) <= 8 :
    score -= 1
    negativeـpoints.append('Password is shorter than 8 characters')
else:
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
    score -= 1
    negativeـpoints.append('Password is a special character version of the username.')
else :
    positiveـpoints.append("Password is not a special character version of the username.")

passList = ['123456','12345678','12345','111111','123456789','qwerty','asdfgh','zxcvbnm','password','admin','P@s$w0rd']
for p in passList:
    if p == password:
        score -=1
        negativeـpoints.append("Password is one of the most common passwords.")

if password.find(year_of_birth) == -1:
    positiveـpoints.append("you dont used your year of birth in your password. thats good!")
    score += 1
else:
    negativeـpoints.append("you used your year of birth in your password and its not safe!")
    score -= 1

print("Negative points")
for neg in negativeـpoints:
    print(neg)

print("-----------------------------")

print("Positive point")

for pos in positiveـpoints:
    print(pos)

print(f"Final Score: {score} out of 9")

if score <= 4 :
    print(f"Security Level: Very Weak")
    print("Tip: Your password is too simple and easy to guess. Use a mix of letters, numbers, and\nsymbols.")

if 4 < score <= 8 :
    print(f"Security Level: Medium")
    print("Tip: Your password is fairly securre, but try to avoid using patterns based on your\nusername.")

if score == 9 :
    print(f"Security Level: Strong")
    print("Congratulations! Your password is highly secure and passed all security checks.")