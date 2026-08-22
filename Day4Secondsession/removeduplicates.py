List=[10, 20, 10, 30, 20, 40, 30]
l=[]
for i in List:
    if i not in l:
        l.append(i)
print(l)