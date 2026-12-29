Maximum = lambda No1 , No2 : No1 > No2

def main():
    Value1 = int(input("Enter First  Number "))
    Value2 = int(input("Enter Second Number "))
    Ans = Maximum(Value1,Value2)

    if(Value1 > Value2):
        print("Maximum Value is :",Value1)
    else:
        print("Maximum Value is : ", Value2)

    

if __name__ == "__main__":
    main()