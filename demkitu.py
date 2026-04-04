fi = open("demkitu.inp", "r")
fo = open("demkitu.out", "w")
s = fi.readline().strip()
chucai = "abcdefghijklmnopqrstuvwxyz"
for c in chucai:
    dem = 0
    for i in s:
        if i == c:
            dem = dem + 1
    if dem > 0:
        fo.write(c + " " + str(dem) + "\n")
fi.close()
fo.close()
