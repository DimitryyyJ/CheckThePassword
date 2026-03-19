import string
import random

def main():
    while True:
        try:
            number = int(input("1 - Check password" "\n" "2 - Generate password" "\n" "3 - Exit" "\n"))
        except ValueError:
            print("We need a number 1, 2 or 3")
        else:
            match number:
                case 1:
                    p = input("What is your password? ")
                    checkPass(p)
                case 2:
                    print(generatePass())
                case 3:
                    break






def checkPass(p):
    if popularPass(p):
        return
    strength = checkLength(p) + checkUpper(p) + checkDigits(p) + checkLower(p) + checkSpecial(p)
    printScore(strength, p)
    return strength

def checking(p):
    strength = checkLength(p) + checkUpper(p) + checkDigits(p) + checkLower(p) + checkSpecial(p)
    return strength

def generatePass():
    special_char = list("@#$%^&*()-+?_=,<>/")
    numbers = list("0123456789")
    a = list(string.ascii_lowercase)+list(string.ascii_uppercase)+special_char+numbers
    password = ""
    while True:
        password  += random.choice(a)
        if len(password)>=8:
            if checking(password) == 100:
                break

    return password



def popularPass(p):
    popular_passwords = ["12345678", "qwerty", "password", "admin", "monkey"]
    if p in popular_passwords:
        print("This is a very common password")
        return True

def printScore(strength, p):
    if strength == 100:
        print(f"Password score: {strength}/100")
        print("Password strength: Strong")
    elif 60 <= strength <= 80:
        print(f"Password score: {strength}/100")
        print("Password strength: Medium")
        reasons(p)
    else:
        print(f"Password score: {strength}/100")
        print("Password strength: Weak")
        print("Reasons: ")
        reasons(p)

def reasons(p):
    if checkLength(p) == 0:
        print("- less than 8 characters")
    if checkDigits(p) == 0:
        print("- no digits")
    if checkSpecial(p) == 0:
        print("- no special symbols")
    if checkUpper(p) == 0:
        print("- no uppercase letters")
    if checkLower(p) == 0:
        print("- no lowercase letters")

def checkLength(p):
    if len(p) >= 8:
        return 20
    return 0


def checkDigits(p):
    isDigit = False
    for num in p:
        if num.isdigit():
            isDigit = True
    if isDigit:
        return 20
    return 0


def checkUpper(p):
    isUpper = False
    for upper in p:
        if upper.isupper():
            isUpper = True
    if isUpper:
        return 20
    return 0


def checkLower(p):
    isLower = False
    for lower in p:
        if lower.islower():
            isLower = True
    if isLower:
        return 20
    return 0


def checkSpecial(p):
    special_char = "!@#$%^&*()-+?_=,<>/"
    isSpecial = False
    if any(x in special_char for x in p):
        isSpecial = True
    if isSpecial:
        return 20
    return 0


main()
