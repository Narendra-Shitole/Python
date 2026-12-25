def ChkPrime(No):
    for i in range(2,No,1):
        if No % i == 0:
            return False

    return True

def main():

    Value = int(input("Enter number : "))

    Result = ChkPrime(Value)

    if Result == True:
        print("Prime Number")
    else:
        print("Not a Prime Number")

if __name__ == "__main__":
    main()