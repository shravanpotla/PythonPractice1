tupple=(10, 20, 10, 30, 10, 40, 20)
d={}
for i in tupple:
    d[i]=d.get(i,0)+1
print(d[10])
print(d[20])
