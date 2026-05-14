"""
Problem 4: Largest Palindrome Product

A palindromic number reads the same both ways. The largest palindrome made from the product
of two 2-digit numbers is 9009 = 91 x 99.

Find the largest palindrome made from the product of two 3-digit numbers.
"""

# calculate all 3 digits multiplicarions
min_number = 100
max_number = 999

max_palindrome = 0

for a in range(min_number, max_number + 1):
  for b in range(a, max_number + 1):
    mult = a*b;
    mult_number_str = str(mult)
    mult_number_str_reverse = ''.join(list(mult_number_str)[::-1])
    
    if mult_number_str == mult_number_str_reverse:
      max_palindrome = max(max_palindrome, mult)
print(max_palindrome)
    
    
    