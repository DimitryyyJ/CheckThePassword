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
                    while True:
                        try:
                            length = int(input("Enter password length: "))
                            if length < 8:
                                print("Minimum password length is 8 digits.")
                            else:
                                print(generatePass(length))
                                break

                        except ValueError:
                            print("Enter numbers, not letters")


                case 3:
                    break
                case _:
                    print("Incorrect choice")


def checkPass(p):
    if popularPass(p):
        print("Weak password")
        return
    strength = checkLength(p) + checkUpper(p) + checkDigits(p) + checkLower(p) + checkSpecial(p)
    printScore(strength, p)
    return strength


def generatePass(length):
    special_char = list("@#$%^&*()-+?_=,<>/")
    numbers = list("0123456789")
    lower_case = list(string.ascii_lowercase)
    upper_case = list(string.ascii_uppercase)
    password = ""
    dictionary = {
        "sp":special_char,
        "num":numbers,
        "lower":lower_case,
        "up":upper_case,
    }
    for i in dictionary:
        password += random.choice(dictionary[i])

    for i in range(length-4):
        password += random.choice(special_char+numbers+lower_case+upper_case)

    password = list(password)
    random.shuffle(password)
    real_password = ""
    for i in password:
        real_password +=i

    return real_password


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
