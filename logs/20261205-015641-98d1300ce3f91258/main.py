def is_prime_number(x:int):
  a=0
  for i in range(1,x+1):
    if x%i==0:
      a+=1
  if a==2:
    return('True')
  else:
    return('False')

    # Add your code here

x = int(input())
print(is_prime_number(x))