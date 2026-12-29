CheckEven = lambda no : (no % 2 == 0)

def main():
    Value =int(input("Enter number : "))

    Ans = 0
    Ans = CheckEven(Value)

    if(Ans):
        print("Number is even :")
    else:
        print("Number is odd :")

if __name__ == "__main__":
    main()