so_nguyen=list(map(int,input().split()))
tong=0
lst_tong=[]
for i in range(len(so_nguyen)):
  tong+=so_nguyen[i]
  lst_tong.append(tong)
print(lst_tong)  