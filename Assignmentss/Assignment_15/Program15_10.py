Even = lambda No : No % 2 == 0


def main():
    Number = []


    Size = int(input("Enetr the Number of Elements : "))

    for i in range(Size):
        No = int(input("Enter Number : "))
        Number.append(No)

    Ans = len(list(filter(Even,Number)))
    print("Count of Even Number is : ",Ans)

if __name__ == "__main__":
    main()