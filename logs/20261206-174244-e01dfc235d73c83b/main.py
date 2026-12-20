songuyen=list(map(int,input().split()))
max_count=0
ans=songuyen[0]
for x in songuyen:
  c=songuyen.count(x)
  if c>max_count or (c==max_count and x< ans):
    max_count=c
    ans=x
print(ans)    
    