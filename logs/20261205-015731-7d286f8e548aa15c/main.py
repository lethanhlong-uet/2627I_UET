def is_perfect_number(x:int) -> bool:
  tong=0  
  for i in range(1,x//2+1):
      if x%i==0:
        tong+=i
  if x==tong:
    return('True')
  else:
    return('False')
x= int(input())
print(is_perfect_number(x))