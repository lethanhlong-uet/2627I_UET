a=tuple(map(int,input().split()))
b=int(input())
if len(a)>0:
  b=b%len(a)
  a_moi=a[b:]+a[:b]
print(a_moi)
