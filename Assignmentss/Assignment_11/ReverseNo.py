def ReverseNum(No):

    iRev = 0

    while No != 0:
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    return iRev

def main():

    Value = int(input("Enter number : "))

    Result = ReverseNum(Value)

    print("Reverse number is :",Result)

if __name__ == "__main__":
    main()