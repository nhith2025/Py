fi=open("DELS.INP","r")
fo=open("DELS.OUT","w")
s=fi.readline()
line2=fi.readline().split()
k=int(line2[0])
n=int(line2[1])

# Xoa n ki tu cua xau s tu vi tri thu k
tam=[]
for i in range(0,len(s)-1):
    if (i<k-1) or (i>=k+n-1):
        tam.append(s[i])
for i in range(0,len(tam)):
    fo.write(tam[i])
fo.write("\n")

# Xoa k vi tri dau tien
tam=[]
for i in range(k,len(s)-1):
    tam.append(s[i])
for i in range(0,len(tam)):
    fo.write(tam[i])
fo.write("\n")

# Xoa n ky tu cuoi cung cua xau s
tam=[]
for i in range(0,len(s)-n-1):
    tam.append(s[i])
for i in range(0,len(tam)):
    fo.write(tam[i])
fi.close()
fo.close()
