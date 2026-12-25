def CheckVowel(Ch):

    Ch = Ch.lower()

    if Ch in ("a", "e", "i", "o", "u"):
        print("Vowel")
    else:
        print("Consonant")

def main():

    Character = input("Enter character : ")

    if len(Character) == 1:
        CheckVowel(Character)
    else:
        print("Please enter one alphabet")

if __name__ == "__main__":
    main()