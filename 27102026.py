import numpy as np
##justice for import math :((((
## Exercise 5.1a
def modulusz(z):
    return abs(z)

#print(modulusz(3 + 4j))  # Output: 5.0

## Exercise 5.1b
def argz(z):
    return np.arctan2(z.imag, z.real)

#print(argz(3 + 4j))  # Output: 0.9272952180016122

## Exercise 5.2
def numbers_greater_than(x, threshold):
    return [i for i in x if i > threshold]

#print(numbers_greater_than([1, 2, 3, 4, 5], 3))  # Output: [4, 5]

## Exercise 5.3a
def tribonacci_sequence(nmax):
    tribonacci = [1, 1, 2]
    while len(tribonacci) < (nmax+1):
        next_value = tribonacci[-1] + tribonacci[-2] + tribonacci[-3]
        tribonacci.append(next_value)
    return tribonacci[:nmax+1]

## Exercise 5.3b
#print(tribonacci_sequence(40)) #40th value is 23837527729

## Exercise 5.4a
def compute_sequence(nmax):
    sequence = [0, 1] 
    for n in range(2, nmax):
        if n % 2 == 0:
            sequence.append(sequence[n // 2])
        else: 
            sequence.append(sequence[(n - 1) // 2] + sequence[(n + 1) // 2])
    return sequence[:nmax]

print(compute_sequence(8))


## Exercise 5.4b
def compute_sequence(nmax):
    sequence = [0, 1] 
    for n in range(2, nmax):
        if n % 2 == 0:
            sequence.append(sequence[n // 2])
        else: 
            sequence.append(sequence[(n - 1) // 2] + sequence[(n + 1) // 2])
    return sequence[:nmax]

a = compute_sequence(500)


## Exercise 5.5
x = np.random.rand(100)
y = [i for i in x if i > 0.5]
#print(y)

## Exercise 5.6
def factorial(n):
    if n in [0, 1]:
        return 1
    else:
        return n * factorial(n - 1)

#print(factorial(5))  # Output: 120
## Exercise 5.7a
#factorial(-1) # This will raise a RecursionError due to infinite recursion

## Exercise 5.7b
def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif n in [0, 1]:
        return 1
    else:
        return n * factorial(n - 1)