def CountDigit(No):
    iCount = 0

    while No != 0:
        No = No // 10
        iCount = iCount + 1

    return iCount

def main():

    Value = int(input("Enter number : "))

    Result = CountDigit(Value)

    print("Number of digits are :",Result)

if __name__ == "__main__":
    main()