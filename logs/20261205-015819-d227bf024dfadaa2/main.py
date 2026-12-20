def is_isomorphic(a: str, b: str) -> bool:
  chuoi_a=''
  chuoi_b=''
  for i in range(len(a)):
    ca=a[i]
    cb=b[i]
    if ca in chuoi_a:
      pos=chuoi_a.find(ca)
      if chuoi_b[pos]!=cb:
        return False
    if cb in chuoi_b:
      pos=chuoi_b.find(cb)
      if chuoi_a[pos]!=ca:
        return False
    if ca not in chuoi_a  and cb not in chuoi_b:
      chuoi_a+=ca
      chuoi_b+=cb
  return True    
  
a, b = input().split()
print(is_isomorphic(a, b))