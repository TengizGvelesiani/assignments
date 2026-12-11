def gcd(a, b):
    if a <= 0 or b <= 0 or a > 10000 or b > 10000:
        return "[out of range]"

    while b != 0:
        a_old = a
        a = b
        b = a_old%b

    return a


if __name__ == "__main__":
    print("GCD for 100 and 20 is " + str(gcd(100,20)))
    print("GCD for 1 and 20 is " + str(gcd(1,20)))
    print("GCD for 37 and 20 is " + str(gcd(37,20)))
    print("GCD for 248 and 1124 is " + str(gcd(248,1124)))