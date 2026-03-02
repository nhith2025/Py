fi=open("XAUCHUOI.INP","r")
fo=open("XAUCHUOI.OUT","w")
n=int(fi.readline())
line2=fi.readline().split()
ds=[]
for i in line2:
    ds.append(int(i))
dsmoi=[]
for i in ds:
    if i not in dsmoi:
        dsmoi.append(i)
fo.write(str(len(dsmoi))+"\n")
dsmoi=sorted(dsmoi)
for i in dsmoi:
    fo.write(str(i)+" ")
fi.close()
fo.close()
