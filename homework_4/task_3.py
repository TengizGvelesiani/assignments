from homework_4.task_2 import gcd

def lcm(a,b):
    n = gcd(a,b)
    if isinstance(n, str):
        return n
    return a*b//n

print("LCM of 1000 and 400 is " + str(lcm(1000,400)))
print("LCM of 500 and 50 is " + str(lcm(500,50)))
print("LCM of 50000 and 50 is " + str(lcm(50000,50)))