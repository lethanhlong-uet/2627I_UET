songuyen=list(map(int,input().split()))
k=int(input())
lst=[]
for i in songuyen:
  for h in songuyen:
    if i+h==k:
      b=(i,h)
      lst.append(b)
print(sorted(lst))      
      