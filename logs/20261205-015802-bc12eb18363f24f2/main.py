def fib(n: int) -> int:
  fibo=[]
  a=0
  b=1
  thutu=0
  for i in range(n):
    a,b=b,a+b
    thutu+=1
  return a  

n = int(input())
print(fib(n))