a=list(map(int,input().split()))
if len(a)==len(set(a)) and a==sorted(a):
  print('Tang')
elif len(a)==len(set(a)) and a==sorted(a,reverse=True):
  print('Giam')
else:
  print('Vo danh')
  