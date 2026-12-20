try:
  a=list(map(int,input().split()))
except:
  a=[]
try:
  b=list(map(int,input().split()))
except:
  b=[]
c=[]
for i in a:
  if i in b:
    if i not in c:
      c.append(i)
print(c)    