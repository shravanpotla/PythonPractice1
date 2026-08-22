def summ(num):
    if num==1:
        return 1
    return num + summ(num-1)
num=int(input())
print(summ(num))