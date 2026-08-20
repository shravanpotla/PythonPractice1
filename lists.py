l=list(map(int,input().split()))
l.sort()
print(l[-1])
print(l[0])
summ=0
for i in range(len(l)):
    summ+=l[i]
print(summ)