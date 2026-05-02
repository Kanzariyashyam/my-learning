def calculator(a,b,operation):
    if(operation=="-"):
        return (a-b)
    elif(operation=="+"):
        return (a+b)
    elif(operation=="*"):
        return (a*b)
    elif(operation=="/"):
        return (a/b)
    elif(operation=="%"):
        return (a%b)
    else:
        return "invalid operation"
    


print(calculator(2,3,"-"))