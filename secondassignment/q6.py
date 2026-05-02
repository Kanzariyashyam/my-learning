def divisibel(n):
    result=[]
    for i in range(1,n+1):
            if(i%3==0 and i%5==0):
                result.append(i)
           
    return result
n=100
    
    
    
print(divisibel(n))
