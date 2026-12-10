import math
import random

def generator(n):
    counter = 0

    for i in range(n):
        a = random.random()
        b = random.random()
        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1

    print(4 * counter / n)

generator(10)
generator(1000)
generator(100000)
generator(10000000)
print("Answer -> pi : The probability of a random point landing inside a unit quarter-circle is equal to its area - Pi / 4")