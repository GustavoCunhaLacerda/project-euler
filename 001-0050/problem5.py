"""
Problem 5: Smallest Multiple

2520 is the smallest number that can be divided by each of the numbers from 1 to 10
without any remainder.

What is the smallest positive number that is evenly divisible by all of the numbers from 1 to 20?
"""
n_div = 20
divisors = range(2, n_div + 1 )


def isDivisible(n):
  for i in divisors:
    if  n  % i != 0:
      return False
  return True
  
number = n_div
while True:
  if isDivisible(number):
    print(number)
    break
  number += n_div
   

