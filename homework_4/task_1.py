def prime(n):
    if n==2:
        return True
    if n<=1 or n%2==0:
        return False
    for i in range(3,int(n**0.5)+1,2):
        if n%i==0:
            return False
    return True

numbers = [7, 2, -10, 1, 0, 12, 100, 17, 23]
for number in numbers:
    if prime(number):
        print(str(number) + " is prime")
    else:
        print(str(number) + " is not prime")

