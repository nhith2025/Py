fi = open("MATRAN.INP", "r")
fo = open("MATRAN.OUT", "w")

line1 = fi.readline().split()
m = int(line1[0])
n = int(line1[1])

matran = []
for i in range(m):
    so = fi.readline().split()
    hang = []
    for j in range(n):
        hang.append(int(so[j]))
    matran.append(hang)

for j in range(n):
    lonnhat = matran[0][j]
    for i in range(1, m):
        if matran[i][j] > lonnhat:
            lonnhat = matran[i][j]
    fo.write(str(lonnhat) + " ")

fi.close()
fo.close()
