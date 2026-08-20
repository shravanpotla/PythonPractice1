strr=input()
strlist=strr.split()
d={}
for i in strlist:
    d[i]=d.get(i,0)+1
print(d["Python"])
