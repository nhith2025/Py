import math
fi=open("CHPHUONG.INP","r")
fo=open("CHPHUONG.OUT","w")
s = fi.readline().strip()
s = s + "a"
def scp(n):
    if math.sqrt(n)==int(math.sqrt(n)):
        return True
    else:
        return False
chuoitam = ""
dsscp=[]
for i in s:
    if "0" <= i <= "9":
        chuoitam = chuoitam + i
    else:
        if chuoitam != "":
            songuyen=int(chuoitam)
            if scp(songuyen) == True:
                dsscp.append(songuyen)
            chuoitam = ""
if len(dsscp) == 0:
    fo.write("-1")
else:
    maxcp = dsscp[0]
    for i in dsscp:
        if i > maxcp:
            maxcp = i
    fo.write(str(maxcp))
fi.close()
fo.close()
