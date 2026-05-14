""" 	Largest Prime Factor """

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
  
  