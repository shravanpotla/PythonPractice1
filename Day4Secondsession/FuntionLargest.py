def largest_number(List):
    largest=0
    for i in List:
        if i>largest:
            largest=i
    return largest
List=list(map(int,input().split()))
print(largest_number(List))