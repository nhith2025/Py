fi=open("chanle.inp","r")
fo=open("chanle.out","w")
a=fi.readline()
n=int(a)
if n%2==0:
    fo.write("CHAN")
else:
    fo.write("LE")
fi.close()
fo.close()
