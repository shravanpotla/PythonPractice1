Num=int(input())
summ=0
while Num>0:
    num=Num%10
    summ+=num
    Num=Num//10
print(summ)