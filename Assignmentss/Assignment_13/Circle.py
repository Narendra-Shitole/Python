def CalculateArea(Radius):

    Area = 3.14 * Radius * Radius
    print("Area of circle :", Area)

def main():

    Radius = float (input ("Enter radius : "))

    CalculateArea(Radius)

if __name__ == "__main__":
    main()