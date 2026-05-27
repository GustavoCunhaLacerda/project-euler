"""
Problem 10: Summation of Primes

The sum of the primes below $10$ is $2 + 3 + 5 + 7 = 17$.


Find the sum of all the primes below two million.
"""

def isPrime(n):
  if n == 1:
    return False
  if n == 2:
    return True
  
  if n % 2 == 0:
    return False
  
  i = 3
  while i < ( n / 2 ):
    if n%i == 0:
      return False
    i+=2
  return True

soma = 0
for i in range(2_000_000):
  if isPrime(i):
    soma += i