fi = open("hanhtrinh.inp", "r")
fo = open("hanhtrinh.out", "w")
n = int(fi.readline())
line2=fi.readline().split()
loinhuan = []
for i in line2:
    loinhuan.append(int(i))
maxtong = loinhuan[0]
tonglientiep = 0
for i in loinhuan:
    tonglientiep = tonglientiep + i
    if tonglientiep > maxtong:
        maxtong = tonglientiep
    if tonglientiep < 0:
        tonglientiep = 0
fo.write(str(maxtong))
fi.close()
fo.close()
