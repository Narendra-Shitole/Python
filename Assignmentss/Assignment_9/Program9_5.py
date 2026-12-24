def DivisionChk(no1):
    return((no1 % 3 == 0) and (no1 % 5 == 0))

def main():
    value = int(input("Enter the number : "))

    result = DivisionChk(value)

    if(result == True):
        print("Is Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")        

if __name__ =="__main__":
    main()