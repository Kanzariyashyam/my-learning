def sum_digit(n):
    i=0
    sum_digit=0
    for i in range(n+1):
        
        digit=n%10
        sum_digit=sum_digit+digit
        n=n//10
    return sum_digit
    


n=int(input("Enter the number: "))
print(sum_digit(n))

