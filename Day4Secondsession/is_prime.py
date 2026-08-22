def is_prime(n):
    is_prim=True
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            is_prim=False
            break
    return is_prim
n=int(input())
print(is_prime(n))