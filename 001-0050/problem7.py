"""
Problem 7: 10 001st Prime

By listing the first six prime numbers: $2, 3, 5, 7, 11$, and $13$, we can see that the $6$th prime is $13$.


What is the $10,001$st prime number?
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

prime_count = 0
prime_target = 10001
number = 0

while prime_count < prime_target:
  number += 1
  if isPrime(number):
    prime_count += 1
  
print(number)
  
  