songuyen=list(map(int,input().split()))
k=int(input())
lst=[]
for i in range(len(songuyen)):
  for h in range(i+1,len(songuyen)):
    if songuyen[i]+songuyen[h]==k:
      b=(songuyen[i],songuyen[h])
      if b not in lst:
        lst.append(b)
print(sorted(lst))      
      