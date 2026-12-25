def ChkPalindrome(No):

    iRev = 0
    iTemp = No

    while No != 0:
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    if iTemp == iRev:
        return True
    else:
        return False

def main():

    Value = int(input("Enter number : "))

    Result = ChkPalindrome(Value)

    if Result == True:
        print("Palindrome")
    else:
        print("Not a Palindrome")

if __name__ == "__main__":
    main()