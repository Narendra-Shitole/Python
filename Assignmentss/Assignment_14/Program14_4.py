Minimum = lambda No1, No2 : No1 < No2

def main():
    Value1 = int(input("Enter First Number : "))
    Value2 = int(input("Enter Second Number : "))

    Ans = Minimum(Value1, Value2)

    if( Ans):
        print("Minimum number is : ",Value1)
    else:
        print("Minimum number is : ",Value2)

if __name__ == "__main__":
    main()
