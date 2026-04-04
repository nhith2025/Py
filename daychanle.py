fi=open("DAYCHANLE.INP","r")
fo=open("DAYCHANLE.OUT","w")
n=int(fi.readline())
a=fi.readline().split()
b=[]
c=[]
for i in range(0,n):
    if int(a[i])%2 != 0:
        b.append(a[i])
    else:
        c.append(a[i])
for i in range(0,len(b)):
    fo.write(b[i]+" ")
fo.write("\n")
for i in range(0,len(c)):
    fo.write(c[i]+" ")
fi.close()
fo.close()
