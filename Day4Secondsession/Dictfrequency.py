Str=input()
st=Str.split()
d={}
for i in st:
    d[i]=d.get(i,0)+1
print(d)