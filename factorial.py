# Factorial of n number 

def Facto_n(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    
    return fact

n=int(input())

print(Facto_n(n))