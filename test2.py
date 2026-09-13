# Sang bai so chinh phuong nha ca nha
import math
fi=open("test.inp","r")
fo=open("test.out","w")
#Doc so tu file
n=int(fi.readline())
#Lay can bac hai, 1 cai khong lay phan nguyen, 1 cai lay phan nguyen, neu bang nhau la so chinh phuong
if math.sqrt(n)==int(math.sqrt(n)):
    fo.write(n,"TRUE")
else:
    fo.write(n,"FALSE")
fi.close()
fo.close()
