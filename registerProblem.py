def isOdd(n):
    return n % 2 != 0
  
def calculateNOddPerfectSquares(n):
  oddSquareList =  []
  
  i = 1
  while i <= n:
    if isOdd(i):
      oddSquareList.append(i*i)
    i+=1
  return oddSquareList


print(sum(calculateNOddPerfectSquares(988000)))