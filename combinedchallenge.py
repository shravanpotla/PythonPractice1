numbers=list(map(int,input().split()))
output=[]
for i in numbers:
    if (i>30 and i%5==0) and i!=75:
        output.append(i)
print(output)