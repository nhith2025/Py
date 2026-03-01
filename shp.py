fi=open("SHP.INP","r")
fo=open("SHP.OUT","w")
n=int(fi.readline())
line2=fi.readline().split()
def snt(n):
    if n<2:
        return False
    for i in range(2, n):
        if n%i==0:
            return False
    return True
def tongchuso(n):
    tong=0
    while n>0:
        tong=tong+(n%10)
        n=n//10
    return tong
dsso=[]
for i in line2:
    dsso.append(int(i))
ketqua=[]
for i in dsso:
    if snt(i)==True:
        tongcs=tongchuso(i)
        if snt(tongcs)==True:
            ketqua.append(str(i))
if len(ketqua)==0:
    fo.write(str("-1"))
else:
    for i in ketqua:
        fo.write(str(i)+" ")
fi.close()
fo.close()
