
data=True
line=1
word="goto"
with open("shyam1.txt","r") as f:
    while data:
        data=f.readline()
       
        if(word in data ):
            print(f"{word} found line {line}")
            break
        
        line+=1
    