def factorial(n: int) -> int:
    if n==0:
      return 1
    else:
      a=1
      for i in range(1,n+1):
        a*=i
    return a    

n = int(input())
print(factorial(n))