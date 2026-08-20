l=[[1,2,3],[4,5,6],[7,8,9]]
l1=[]
for i in l:
    if isinstance(i,list):
        l1.extend(i)
    else:
        l1.append(i)
summ=0
for i in l1:
    summ+=i
print(summ)