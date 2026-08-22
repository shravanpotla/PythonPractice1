List=list(map(int,input().split()))
seen=set()
duplicate=set()
for i in List:
    if i not in seen:
        seen.add(i)
    else:
        duplicate.add(i)
print(duplicate)