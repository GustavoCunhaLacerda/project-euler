"""Problem 5"""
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
   

