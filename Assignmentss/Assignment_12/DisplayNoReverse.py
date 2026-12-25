def DisplayNumbersReverse(No):

    for i in range (No,0,-1):
        print(i, end=" ")

    print()

def main():

    Value = int (input ("Enter number : "))

    if Value > 0:
        DisplayNumbersReverse(Value)
    else:
        print("Please enter a positive number")

if __name__ == "__main__":
    main()