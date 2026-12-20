chuchophep = input().strip().lower()
batbuoc = input().strip().lower()
sotu_n = int(input().strip())

tong_diem = 0

for i in range(sotu_n):
    tu = input().strip()
    tu_thuong = tu.lower()

    hop_le = True
    if len(tu_thuong) < 4:
        hop_le = False
    if batbuoc not in tu_thuong:
        hop_le = False
    for ky_tu in tu_thuong:
        if ky_tu not in chuchophep:
            hop_le = False

    if not hop_le:
        diem = 0
    else:
        if len(tu_thuong) == 4:
            diem = 1
        else:
            diem = len(tu_thuong)

        du_7_chu = True
        for ky_tu in chuchophep:
            if ky_tu not in tu_thuong:
                du_7_chu = False
        if du_7_chu:
            diem += 7

    print(tu, diem)
    tong_diem += diem

print("Total:", tong_diem)
  
