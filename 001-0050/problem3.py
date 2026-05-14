"""
Problem 3: Largest Prime Factor

The prime factors of 13195 are 5, 7, 13 and 29.

What is the largest prime factor of the number 600851475143?
"""

def isPrime(n):
  if n == 1 or n == 2:
    return True
  
  if n % 2 == 0:
    return False
  
  i = 3
  while i < ( n / 2 ):
    if i%n ==0:
      return False
    i+=2
  return True

fator = 600851475143
div = 2
factor_prime_list = []

while fator != 1:
  if isPrime(div) and fator % div == 0:
    fator = fator / div
    factor_prime_list.append(div)
  else:
    div += 1
  

print(factor_prime_list)
  
  