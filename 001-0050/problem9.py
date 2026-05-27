"""
Problem 9: Special Pythagorean Triplet

A Pythagorean triplet is a set of three natural numbers, $ b  c$, for which,
$$a^2 + b^2 = c^2.$$


For example, $3^2 + 4^2 = 9 + 16 = 25 = 5^2$.


There exists exactly one Pythagorean triplet for which $a + b + c = 1000$.
Find the product $abc$.
"""

import math

def getABC(n):
  a = 1
  b = 1
  c = 1
  for a in range(n):
    for b in range(a, n):
      for c in range(b, n):
        if a+b+c == n and a != 0 and b != 0 and c != 0:
          mult = (a**2) + (b**2)
          if mult == (c**2):
            return a,b,c

print(getABC(1_000))
print(math.prod(getABC(1_000)))
        



