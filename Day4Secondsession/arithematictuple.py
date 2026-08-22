tupple=tuple(map(int,input().split()))
lst=list(tupple)
lst.sort()
summ=0
for i in lst:
    summ+=i
print(summ)
print(lst[0])
print(lst[-1])