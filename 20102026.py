a = 1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
def is_prime(x):
    if x < 2:
        return False
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            return False
    return True

while True:
    if is_prime(a):
        print(a)
    a += 1