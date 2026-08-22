List=list(map(int,input().split()))
smallest=List[0]
largest=List[0]
for num in List:
    if num<smallest:
        smallest=num
    if num>largest:
        largest=num
print("Largest:",largest)
print("Smallest:",smallest)