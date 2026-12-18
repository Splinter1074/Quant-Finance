import math
class ZeroCouponBond:
    def __init__(self, principal, maturity, interest_rate):
        #amount paid at the end
        self.principal = principal
        #maturity of the Bond in years
        self.maturity = maturity
        #market interest rate for Discounting
        self.interest_rate = interest_rate / 100

    # Discounting function
    def present_value(self, x, n):
        return x / (1 + self.interest_rate)**n

    def continous_present_value(self, x, n):
        return x*math.exp(-self.interest_rate*n)

    # Price calculation function
    def calculate_price(self) -> tuple[float, float]:
        discrete = self.present_value(self.principal, self.maturity)
        continuous = self.continous_present_value(self.principal, self.maturity)
        return discrete, continuous


class CouponBond:
    def __init__(self, principal, coupon_rate, maturity, interest_rate):
        #amount paid at the end of period
        self.principal = principal
        #annual coupon interest rate
        self.coupon_rate = coupon_rate / 100
        #maturity years
        self.maturity = maturity
        #market interest rate
        self.interest_rate = interest_rate / 100

    def present_value(self, x, n):
        return x / (1 + self.interest_rate) ** n

    def continous_present_value(self, x, n):
        return x * math.exp(-self.interest_rate * n)

    def calculate_price(self) -> tuple[float, float]:
        discrete = 0
        continuous = 0
        coupon = self.principal * self.coupon_rate

        for t in range(1, self.maturity + 1):
            discrete += self.present_value(coupon, t)
            continuous += self.continous_present_value(coupon, t)

        discrete += self.present_value(self.principal, self.maturity)
        continuous += self.continous_present_value(self.principal, self.maturity)

        return discrete, continuous


def main():
    while True:
        print("\n------Bond Pricing Calculator------")
        print("1. Zero Coupon Bond")
        print("2. Coupon Bond")
        print("0. Exit")

        choice = input("Select: ").strip()

        if choice == "1":
            pv = int(input("Par Value: "))
            n = int(input("Maturity: "))
            r = int(input("Market interest rate(in %): "))


            Bond  = ZeroCouponBond(pv, n, r)
            disc_result , continous_result = Bond.calculate_price()
            print(f"\nThe Bond Discrete Price is: ${disc_result:.2f}")
            print(f"The Bond Continous Price is: ${continous_result:.2f}")
        elif choice == "2":
            pv = int(input("Par Value: "))
            r = int(input("Market interest rate(in %): "))
            n = int(input("Maturity: "))
            cr = int(input("Coupon Rate (in %): "))

            Bond = CouponBond(pv, cr, n, r)
            disc_result, continous_result = Bond.calculate_price()
            print(f"\nThe Bond Discrete Price is: ${disc_result:.2f}")
            print(f"The Bond Continous Price is: ${continous_result:.2f}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == '__main__':
    main()