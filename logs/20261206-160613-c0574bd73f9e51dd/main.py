key=input().split()
d={}
for i in key:
  a,b=i.split(":")
  if a not in d:
    d[a]=[]
    d[a].append(b)
print(d)    