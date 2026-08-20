words=list(map(str,input().split()))
j=[]
for i in range(len(words)):
    if len(words[i])>5:
        j.append(words[i])
print(j)