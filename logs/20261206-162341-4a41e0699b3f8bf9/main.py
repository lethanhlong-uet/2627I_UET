songuyen=list(map(int,input().split()))
a={'positives':0,'negatives':0,'zeros':0}
for i in songuyen:
  if i>0:
    a["positives"]+=1
  if i<0:
    a['negatives']+=1
  if i==0:
    a['zeros']+=1
print(a)    