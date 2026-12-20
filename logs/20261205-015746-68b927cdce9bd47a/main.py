def sum_of_digits(n: int) -> int:
  tong=0
  while n>0:
    a=n%10
    tong+=a
    n//=10
  return tong  
    

n = int(input())
print(sum_of_digits(n))