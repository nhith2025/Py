# Liet ke cac so nguyen duong nho hon hoac bang n
fi=open("test.inp","r")
fo=open("test.out","w")
n=int(fi.readline())
for i in range(n):
    fo.write(str(i))
fi.close()
fo.close()
