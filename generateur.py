import random
import string
from string import digits


def generer_mot_de_passe(min_length, numbers=True, special_characters=True ):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters
    if numbers:
        characters += digits
    if special_characters:
        characters += special

    pwd=""
    meets_criteria = False
    has_number = False
    has_special=False

    while not meets_criteria or len(pwd)<min_length:
        new_char=random.choice(characters)
        pwd+=new_char

        if new_char in digits:
            has_number=True
        elif new_char in special:
            has_special=True
        meets_criteria=True
        if numbers:
            meets_criteria= has_number
        if special_characters:
            meets_criteria= meets_criteria and has_special

    return pwd
min_length= int(input("Entrer la longueur minimale: "))
has_number= input("Voulez avoir des chiffres? (y/n) ").lower()=="y"
has_special= input("voulez vous avoir des caractères speciaux? (y/n) ").lower()=="y"
pwd=generer_mot_de_passe(min_length, has_number, has_special)
print("le mots de passe generé est: ",pwd)
generer_mot_de_passe(10)