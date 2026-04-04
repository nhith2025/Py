fi = open("MATRAN.INP", "r")
fo = open("MATRAN.OUT", "w")

line1 = fi.readline()
m = int(line1.split()[0])
n = int(line1.split()[1])

# Đọc ma trận
a = []
for i in range(m):
    cac_so = fi.readline().split()
    hang = []
    for j in range(n):
        hang.append(int(cac_so[j]))
    a.append(hang)

# In ma trận
for i in range(m):
    for j in range(n):
        fo.write(str(a[i][j])+" ")
    fo.write("\n")

fi.close()
fo.close()
