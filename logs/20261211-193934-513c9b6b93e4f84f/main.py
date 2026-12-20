name=input()
sinh_nhat=input()
current_year=int(input())
a=int(sinh_nhat[6:10])
b={}
if current_year - a>0:
  b['name']=name
  b['age']=current_year-a
  print(b)
else:
  print('Calculated age is negative ('+str(current_year-a)+')!')