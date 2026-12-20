n=int(input())
a={}
for i in range(n):
  key,val=input().split()
  key=key.strip()
  val=int(val)
  a[key]=val
k=int(input())
R={}
for i in a:
  if a[i]>k:
    R[i]=a[i]
if not R:
  print('EMPTY')
else:
  for key in sorted(R):
    print(key, R[key])
  