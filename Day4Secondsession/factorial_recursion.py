def factorial(num):
    return num * factorial(num-1)
num=int(input())
print(factorial(num))