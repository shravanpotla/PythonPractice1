Str=input()
strr=Str.split(" ")
print(strr)
longest=strr[0]
for i in range(len(strr)-1):
    if len(strr[i])<len(strr[i+1]):
        longest=strr[i+1]
print(longest)