so_nguyen=tuple(map(int,input().split()))
sochan=[]
sole=[]
for i in so_nguyen:
  if i%2==0:
    sochan.append(i)
  else:
    sole.append(i)
sochan=tuple(sochan)
sole=tuple(sole)
print(sochan)
print(sole)