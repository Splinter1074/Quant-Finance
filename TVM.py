import math


## Functions
#### Future Value
def discrete_FV (pv:float , r:float , n:int)->float: # FV = pv*(1+r)**t
    return pv*(1+r)**n
def continuous_FV(pv:float, r:float, t:int)->float: # FV = pv*e**(r*t)
    return pv*math.exp(r*t)


#### Present Values
def discrete_PV(fv:float, r:float, n:int)->float:
    return fv/(1+r)**n
def continuous_PV(fv:float, r:float, t:int)->float:
    return fv*math.exp(-r*t)


## CLI
def main():
    while True:
        print("\n------TVM CLI Calculator------")
        print("1. Future Value calculation")
        print("2. Present Value calculation")
        print("0. Exit")

        choice = input("Select: ").strip()

        if choice == "1":
            pv = float(input("Current Value of Money: "))
            r = float(input("Return Rate on Investment(in %): "))/100
            n = int(input("Time Period in Years: "))

            print(f"\nFuture Value is ${discrete_FV(pv, r , n):.2f}")
            print(f"Continuous Future Value is ${continuous_FV(pv , r , n):.2f}\n")


        elif choice == "2":
            pv = float(input("Current Value of Money: "))
            r = float(input("Discount Rate(in %): ")) / 100
            n = int(input("Time Period in Years: "))

            print(f"\nPresent Value is ${discrete_PV(pv , r , n):.2f}")
            print(f"Continuous Present Value is ${continuous_PV(pv , r , n):.2f}")

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()




