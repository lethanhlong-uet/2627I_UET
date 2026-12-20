a=tuple(map(int,input().split()))
b=int(input())
if len(a)>0:
  b=b%len(a)
  t_moi=t[b:]+t[:b]
print(t_moi)
