fi = open("trochoi.inp", "r")
fo = open("trochoi.out", "w")
line1 = fi.readline().split()
m = int(line1[0])
n = int(line1[1])
tongdiem = []
for i in range(n):
    tongdiem.append(0)
for i in range(m):
    diemcauhoi = fi.readline().split()
    for j in range(n):
        tongdiem[j] = tongdiem[j] + int(diemcauhoi[j])
max_diem = tongdiem[0]
doi_win = 1
for i in range(n):
    if tongdiem[i] > max_diem:
        max_diem = tongdiem[i]
        doi_win = i + 1
fo.write(str(doi_win) + " " + str(max_diem))
fi.close()
fo.close()
