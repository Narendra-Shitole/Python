def ChkGreater(No1 , No2):
    bflag = False

    if(No1 > No2):
        bflag = True

        return bflag

def main():
    Value1 = int(input("Enter First Number :"))
    Value2 = int(input("Enter Second Number :"))

    result = False

    result = ChkGreater(Value1 , Value2)

    if(result == True):
        print("Greater Number is :",Value1)

    else:
        print("Greater Number is :",Value2)




if __name__ == "__main__":
    main()