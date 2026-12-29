CheckEven = lambda no : (no % 2 == 0)

def main():
    Value =int(input("Enter number : "))

    Ans = 0
    Ans = CheckEven(Value)

    if(Ans):
        print("Number is odd :")
    else:
        print("Number is even :")

if __name__ == "__main__":
    main()