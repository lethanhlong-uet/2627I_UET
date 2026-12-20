so_nguyen=list(map(int,input().split()))
kh_trung=[]
for i in so_nguyen:
  if i not in kh_trung:
    kh_trung.append(i)
print(kh_trung)    