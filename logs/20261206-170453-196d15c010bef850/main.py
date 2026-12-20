d1=eval(input())
d2=eval(input())
res=d1.copy()
for k,v in d2.items():
  res[k]=res.get(k,0)+v
sorted_res=dict(sorted(res.items()))
print(sorted_res)