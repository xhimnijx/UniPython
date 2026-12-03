f = []
x = 5552368
for i in range(1, x + 1):
    if x % i == 0:
        f.append(i)

def factors(n):
    factors_list = []
    for i in range(1, n + 1):
        if n % i == 0:
            factors_list.append(i)
    return factors_list

print(sum(factors(20)))
print(sum(factors(100)))
print(sum(factors(750)))

import matplotlib.pyplot as plt

#plot sum of factors for 0 < n <= 750
n_values = list(range(-750, 751))
sum_of_factors = [sum(factors(n)) for n in n_values]

plt.plot(n_values, sum_of_factors)
plt.xlabel('n')
plt.ylabel('Sum of Factors')
plt.title('Divisor Function')
#line for x+1
plt.plot(n_values, [n + 1 for n in n_values], color='red', linestyle='--')
plt.show()