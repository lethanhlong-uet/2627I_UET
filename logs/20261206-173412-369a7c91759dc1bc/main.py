songuyen=list(map(int,input().split()))
for i in range(len(songuyen)):
  a=songuyen.count(songuyen[i])
  c=songuyen[i]
  for x in range(i+1,len(songuyen)):
    b=songuyen.count(songuyen[x]))
    if b>a:
      c=songuyen[x]
print(c)      
    