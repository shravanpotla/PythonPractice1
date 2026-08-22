List=list(map(int,input().split()))
l=[]
for num in List:
    if num%2==0:
        l.append(num)
print(l)