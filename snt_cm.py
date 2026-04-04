fi = open("snt.inp", "r")
fo = open("snt.out", "w")
def snt(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
line1 = fi.readline().split()
n = int(line1[0])
for i in range(n):
    line = fi.readline().split()
    if len(line) >= 2:
        L = int(line[0])
        R = int(line[1])
        dem = 0
        for j in range(L, R + 1):
            if snt(j) == True:
                dem = dem + 1
        fo.write(str(dem) + "\n")
fi.close()
fo.close()
