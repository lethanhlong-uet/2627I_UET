a=input().split()
k=int(input())
b={}
c={}
for i in range(0,len(a),2):
  key=a[i]
  val=int(a[i+1])
  b[key]=val
  if b[key]>k:
    c[key]=b[key]
print(c)    
