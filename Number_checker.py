def check_even_odd(n):
    if n % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

def check_prime(n):
    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True

n = int(input("Enter a number: "))

check_even_odd(n)

if check_prime(n):
    print("Prime number")
else:
    print("Not a prime number")